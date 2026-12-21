#!/usr/bin/env python3
"""Compare a pinned Rix package's explicit public declarations with the inventory.

Requires Python clang.cindex and a matching libclang installation. This is an
unpublished engineering check, not a site build dependency.
"""

import argparse
import collections
import json
import sys
import tempfile
from pathlib import Path

from clang import cindex


KINDS = {
    cindex.CursorKind.NAMESPACE: "namespace",
    cindex.CursorKind.CLASS_DECL: "class",
    cindex.CursorKind.STRUCT_DECL: "struct",
    cindex.CursorKind.CLASS_TEMPLATE: "class_template",
    cindex.CursorKind.ENUM_DECL: "enum",
    cindex.CursorKind.ENUM_CONSTANT_DECL: "enumerator",
    cindex.CursorKind.CONSTRUCTOR: "constructor",
    cindex.CursorKind.DESTRUCTOR: "destructor",
    cindex.CursorKind.CXX_METHOD: "method",
    cindex.CursorKind.CONVERSION_FUNCTION: "conversion",
    cindex.CursorKind.FUNCTION_DECL: "function",
    cindex.CursorKind.FUNCTION_TEMPLATE: "function_template",
    cindex.CursorKind.TYPE_ALIAS_DECL: "alias",
    cindex.CursorKind.TYPEDEF_DECL: "alias",
    cindex.CursorKind.USING_DECLARATION: "using_declaration",
    cindex.CursorKind.FIELD_DECL: "field",
    cindex.CursorKind.VAR_DECL: "constant",
}
CONTAINERS = {"namespace", "class", "struct", "class_template", "enum"}
CALLABLES = {"constructor", "destructor", "method", "conversion", "function", "function_template"}


def declaration(cursor, path):
    lines = path.read_text().splitlines(keepends=True)
    source = "".join(lines)
    start = sum(map(len, lines[: cursor.extent.start.line - 1])) + cursor.extent.start.column - 1
    end = sum(map(len, lines[: cursor.extent.end.line - 1])) + cursor.extent.end.column - 1
    for child in cursor.get_children():
        if child.kind == cindex.CursorKind.COMPOUND_STMT and child.extent.start.file:
            if child.extent.start.file.name == str(path):
                body = sum(map(len, lines[: child.extent.start.line - 1])) + child.extent.start.column - 1
                end = min(end, body)
    if cursor.kind in (
        cindex.CursorKind.NAMESPACE,
        cindex.CursorKind.CLASS_DECL,
        cindex.CursorKind.STRUCT_DECL,
        cindex.CursorKind.CLASS_TEMPLATE,
        cindex.CursorKind.ENUM_DECL,
    ):
        brace = source.find("{", start, end)
        if brace >= 0:
            end = brace
    result = source[start:end].strip()
    if cursor.kind == cindex.CursorKind.CONSTRUCTOR and "\n        :" in result:
        result = result.split("\n        :", 1)[0]
    if cursor.kind in (
        cindex.CursorKind.CONSTRUCTOR,
        cindex.CursorKind.DESTRUCTOR,
        cindex.CursorKind.CXX_METHOD,
        cindex.CursorKind.CONVERSION_FUNCTION,
        cindex.CursorKind.FUNCTION_DECL,
        cindex.CursorKind.FUNCTION_TEMPLATE,
        cindex.CursorKind.TYPE_ALIAS_DECL,
        cindex.CursorKind.TYPEDEF_DECL,
        cindex.CursorKind.USING_DECLARATION,
        cindex.CursorKind.FIELD_DECL,
        cindex.CursorKind.VAR_DECL,
    ):
        # Clang's extent can stop at the final token rather than the semicolon.
        if result.endswith("= defaul"):
            result += "t"
        if not result.endswith(";"):
            result += ";"
    return result


def extract(package_root, vix_include, resource_dir):
    header_root = package_root / "include" / "rix"
    headers = sorted(header_root.glob("*.hpp"))
    if not headers:
        raise ValueError("No Rix public headers found")

    with tempfile.TemporaryDirectory(prefix="rix-api-check-") as temporary:
        translation_unit = Path(temporary) / "all.cpp"
        translation_unit.write_text(
            "".join(f"#include <rix/{header.name}>\n" for header in headers)
        )
        arguments = [
            "-std=c++20",
            f"-I{package_root / 'include'}",
            f"-I{vix_include}",
        ]
        if resource_dir:
            arguments.append(f"-resource-dir={resource_dir}")
        parsed = cindex.Index.create().parse(str(translation_unit), args=arguments)
        errors = [
            str(diagnostic)
            for diagnostic in parsed.diagnostics
            if diagnostic.severity >= cindex.Diagnostic.Error
        ]
        if errors:
            raise ValueError("Parser diagnostics:\n" + "\n".join(errors))

        found = []

        def visit(cursor, parents):
            if not cursor.location.file:
                return
            path = Path(cursor.location.file.name)
            if path.parent != header_root:
                return
            kind = KINDS.get(cursor.kind)
            if not kind or not cursor.spelling:
                return
            if kind in {"class", "struct", "class_template", "enum"} and not cursor.is_definition():
                return
            if cursor.access_specifier in (
                cindex.AccessSpecifier.PRIVATE,
                cindex.AccessSpecifier.PROTECTED,
            ):
                return

            name = "::".join(parents + [cursor.spelling])
            signature = cursor.type.spelling if kind in CALLABLES else None
            found.append(
                ((f"include/rix/{path.name}", name, kind, signature), declaration(cursor, path))
            )
            if kind in CONTAINERS:
                for child in cursor.get_children():
                    visit(child, parents + [cursor.spelling])

        for cursor in parsed.cursor.get_children():
            if cursor.kind == cindex.CursorKind.NAMESPACE and cursor.spelling == "rix":
                visit(cursor, [])

    # A namespace can be reopened in multiple headers; it is one identity.
    seen_namespace = set()
    identities = []
    for item, text in found:
        if item[2] == "namespace":
            if item[1] in seen_namespace:
                continue
            seen_namespace.add(item[1])
        identities.append((item, text))
    return {f"include/rix/{header.name}" for header in headers}, identities


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package-root", required=True, type=Path)
    parser.add_argument("--vix-include", required=True, type=Path)
    parser.add_argument("--resource-dir", type=Path)
    parser.add_argument(
        "--inventory",
        type=Path,
        default=Path(__file__).with_name("rix-public-api.json"),
    )
    args = parser.parse_args()
    inventory = json.loads(args.inventory.read_text())
    headers, identities = extract(
        args.package_root.resolve(), args.vix_include.resolve(), args.resource_dir
    )
    expected_headers = set(inventory["headers"])
    expected = {
        (item["header"], item["name"], item["kind"], item["signature"]): item["declaration"]
        for item in inventory["entities"]
    }
    actual = dict(identities)
    actual_set = set(actual)
    expected_set = set(expected)
    routes = [
        (item["reference_route"], item["member_anchor"])
        for item in inventory["entities"]
        if item["reference_route"]
    ]

    problems = []
    if headers != expected_headers:
        problems.append(f"Header mismatch: {sorted(headers ^ expected_headers)}")
    if len(actual_set) != len(identities):
        problems.append("Duplicate extracted identity")
    if len(expected_set) != len(inventory["entities"]):
        problems.append("Duplicate inventory identity")
    if actual_set != expected_set:
        problems.append(f"Missing inventory identities: {sorted(actual_set - expected_set)}")
        problems.append(f"Stale inventory identities: {sorted(expected_set - actual_set)}")
    stale_declarations = [key for key in actual_set & expected_set if actual[key] != expected[key]]
    if stale_declarations:
        problems.append(f"Stale declarations: {sorted(stale_declarations)}")
    if len(set(routes)) != len(routes):
        problems.append("Duplicate reference route and anchor")
    for item in inventory["entities"]:
        if (
            item["kind"] != "namespace"
            and not item["reference_route"]
            and not (
                item.get("support_classification") == "publicly_reachable_internal"
                and item.get("internal_destination")
            )
        ):
            problems.append(f"Missing reference destination: {item['name']}")
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    counts = collections.Counter(item["kind"] for item in inventory["entities"])
    print(f"Verified {len(headers)} headers and {len(expected)} identities; kinds: {dict(counts)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
