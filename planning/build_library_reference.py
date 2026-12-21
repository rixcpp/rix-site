"""Build version-specific reference pages from reviewed published headers."""
from pathlib import Path
from collections import Counter, defaultdict
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
NOTES = {
 "pdf": {
  "PdfModule": "Independent facade for document creation, serialization, file output, JPEG loading and error inspection.",
  "PdfErrorModule": "Creates and inspects PDF library error values through module().error.",
  "Document": "Owns pages and metadata. Adding a page can invalidate references to earlier pages because pages are held in a vector.",
  "Page": "Records page drawing commands. Image placements borrow Image objects, which must stay alive at stable addresses through serialization.",
  "Image": "Owns encoded JPEG bytes and dimensions. Page::image and image_fit retain a pointer to it.",
  "Table": "Owns table rows, column widths and style. Drawing a table does not establish automatic page breaks.",
  "PdfResult": "Library-specific value-or-error result. Test success before accessing its value.",
  "PdfStatus": "Library-specific status for operations without a returned value.",
  "PdfError": "Carries a PDF library error code and message.",
  "PdfErrorCode": "Identifies expected PDF library failures. It does not cover every C++ exception.",
  "Point": "A float representing PDF points. One point is 1/72 inch.",
  "PageSize": "Stores page width and height in PDF points; provides named and custom sizes.",
  "Margins": "Stores top, bottom, left and right margins in PDF points.",
  "TextStyle": "Selects a built-in font, size, color and line height.",
  "TableCell": "Stores cell text, alignment, background and span.",
  "TableRow": "Owns cells and row appearance.",
  "TableStyle": "Controls fonts, padding, borders and alternating row appearance.",
  "Metadata": "Stores title, author, subject, creator and keywords.",
  "Font": "Selects a built-in PDF base font. Arbitrary font embedding is not provided by this API.",
  "Color": "Stores red, green and blue components for drawing and text.",
  "Align": "Selects alignment for positioned text and table cells.",
  "PdfImageModule": "Loads encoded JPEG bytes or a JPEG file into an owning Image result.",
  "PdfWriterModule": "Writes complete PDF bytes or saves them to a path. The output is materialized before file writing.",
 },
 "csv": {
  "Row": "Owning vector of string fields. Empty fields are empty strings.",
  "Table": "Owning vector of rows. Row widths need not match.",
  "Options": "Parsing options. Zero size limits mean unlimited at the library level.",
  "WriteOptions": "Writing options. The default line ending is LF.",
  "ParseError": "Malformed-input exception derived from std::invalid_argument. Positions are one-based; zero means unknown.",
  "RowView": "Borrows header and data rows. Keep both alive and avoid modifications that invalidate their storage.",
  "DictReader": "Reads named fields from a table. Its const Table constructor borrows; its Table rvalue constructor owns. Do not copy or move an owning reader in this version because its internal table pointer is not rebound.",
  "rix::csv::DictReader::iterator": "Forward iterator over borrowed RowView values from a DictReader. The reader and its source table must outlive iteration.",
  "rix::csv::RowView::iterator": "Forward iterator over name and field pairs borrowed from a RowView. The header and data rows must remain valid.",
  "DictWriter": "Writes named fields in the configured field-name order. flush_to clears its buffer even if an output stream records a failure without throwing.",
  "StreamingParser": "Invokes a callback when a row commits. It retains the current field and row, not a complete table.",
  "Dialect": "A heuristic guess returned by sniff(), not a verified format declaration.",
  "Csv": "Facade around the free parse, write and file operations.",
  "rix::csv::parse": "Parses a string or input stream into a complete owning Table. The stream overload reads in chunks but still retains the full table.",
  "rix::csv::write": "Serializes a complete Table to a string, appending the configured line ending after each row.",
  "rix::csv::write_row": "Serializes one Row without a trailing line ending.",
  "rix::csv::write_to": "Writes an existing Table to an output stream one row at a time.",
  "rix::csv::load": "Opens a path and parses the file into a complete Table.",
  "rix::csv::save": "Creates or truncates a file and writes an existing Table to it.",
  "rix::csv::rows": "Returns a borrowed range over data rows, using the first row as header.",
  "rix::csv::sniff": "Guesses delimiter, quote byte and line ending from a sample. The result is heuristic.",
  "rix::csv::version": "Returns the header-reported version 2.0.0. The published Registry package is labeled 0.1.0; use the package version and lockfile to identify the installed artifact.",
  "RIXCPP_CSV_VERSION_MAJOR": "Header version major component. This reports 2, while the published Registry package is 0.1.0.",
  "RIXCPP_CSV_VERSION_MINOR": "Header version minor component. The header version and published package version differ.",
  "RIXCPP_CSV_VERSION_PATCH": "Header version patch component. The header version and published package version differ.",
  "RIXCPP_CSV_VERSION": "Encoded header version. Use the Registry package identity and lockfile to identify the installed artifact.",
  "rix::csv::load_csv": "Deprecated compatibility alias for load().",
  "rix::csv::save_csv": "Deprecated compatibility alias for save().",
 },
}
EXAMPLES = {
 "pdf": {
  "Document": 'rix::pdf::Document document;\nauto &page = document.add_page();\npage.text(page.x_left(), page.y_top(), "Report");',
  "Page": 'auto &page = document.add_page();\npage.text(page.x_left(), page.y_top(), "Hello");',
  "Table": 'rix::pdf::Table table;\ntable.set_column_widths({120.0F, 120.0F});\ntable.add_header({"Name", "Value"});',
  "PageSize": 'auto size = rix::pdf::PageSize::A4();\nrix::pdf::Document document(size);',
  "PdfModule": 'auto pdf = rix::pdf::module();\nauto document = pdf.document();\nauto result = pdf.write(document);\nif (result.failed())\n{\n    // Inspect result.error().\n}',
  "Image": 'auto loaded = rix::pdf::Image::load_jpeg("photo.jpg");\nif (loaded.failed())\n{\n    // Handle loaded.error().\n}\n// Keep the Image alive at a stable address until serialization.',
  "Color": 'auto blue = rix::pdf::Color::from_hex(0x215A93);\npage.fill_rect(72.0F, 72.0F, 80.0F, 30.0F, blue);',
  "TextStyle": 'auto style = rix::pdf::TextStyle::heading();\npage.text(page.x_left(), page.y_top(), "Heading", style);',
  "Metadata": 'document.set_title("Report");\ndocument.set_author("Example application");',
  "PdfStatus": 'auto saved = rix::pdf::module().save(document, "out.pdf");\nif (saved.failed())\n{\n    // Inspect saved.error().\n}',
  "PdfResult": 'auto bytes = rix::pdf::module().write(document);\nif (bytes.ok())\n{\n    // bytes.value() contains PDF bytes.\n}',
  "rix::pdf::module": 'auto pdf = rix::pdf::module();\nauto document = pdf.document();',
  "rix::pdf::inches": 'rix::pdf::Point width = rix::pdf::inches(2.0F);',
  "rix::pdf::millimeters": 'rix::pdf::Point width = rix::pdf::millimeters(25.0F);',
  "rix::pdf::make_font": 'auto font = rix::pdf::make_font(rix::pdf::FontFamily::Helvetica, rix::pdf::FontStyle::Bold);',
  "PdfErrorModule": 'auto error = rix::pdf::module().error.make(rix::pdf::PdfErrorCode::InvalidInput, "Invalid value");\nif (rix::pdf::module().error.failed(error))\n{\n    // Report the error.\n}',
  "PdfImageModule": 'auto loaded = rix::pdf::module().image.load_jpeg("photo.jpg");\nif (loaded.failed())\n{\n    // Inspect loaded.error().\n}',
  "PdfWriterModule": 'auto bytes = rix::pdf::module().writer.write(document);\nif (bytes.failed())\n{\n    // Inspect bytes.error().\n}',
  "Align": 'auto alignment = rix::pdf::Align::Center;\npage.text_aligned(72.0F, 700.0F, 200.0F, "Centered", alignment);',
  "LineStyle": 'page.line(72.0F, 700.0F, 240.0F, 700.0F, 1.0F,\n          rix::pdf::Color::black(), rix::pdf::LineStyle::Dashed);',
  "PdfErrorCode": 'if (result.failed() && result.error().is(rix::pdf::PdfErrorCode::InvalidImage))\n{\n    // Handle invalid image input.\n}',
  "PdfError": 'auto error = rix::pdf::make_pdf_error(rix::pdf::PdfErrorCode::InvalidInput, "Invalid value");\nif (error.has_error())\n{\n    // Inspect error.code() and error.message().\n}',
  "FontFamily": 'auto font = rix::pdf::make_font(rix::pdf::FontFamily::Times, rix::pdf::FontStyle::Bold);',
  "FontStyle": 'auto font = rix::pdf::make_font(rix::pdf::FontFamily::Courier, rix::pdf::FontStyle::Italic);',
  "Font": 'auto font = rix::pdf::Font::HelveticaBold;\nauto name = rix::pdf::base_font_name(font);',
  "Margins": 'auto margins = rix::pdf::Margins::one_inch();\nrix::pdf::Document document(rix::pdf::PageSize::A4(), margins);',
  "Point": 'rix::pdf::Point width = rix::pdf::inches(2.0F);',
  "BorderStyle": 'auto border = rix::pdf::BorderStyle::thin();\ntable.style().set_border(border);',
  "ImageFormat": 'if (image.format() == rix::pdf::ImageFormat::Jpeg)\n{\n    // Image contains JPEG data.\n}',
  "ImageColorSpace": 'auto space = image.color_space();\nif (space == rix::pdf::ImageColorSpace::DeviceRGB)\n{\n    // RGB JPEG image.\n}',
  "TableCell": 'rix::pdf::TableCell cell("Value");\ncell.set_align(rix::pdf::Align::Right);',
  "TableRow": 'rix::pdf::TableRow row;\nrow.add_cell("Name");\nrow.add_cell("Value");',
  "TableStyle": 'auto style = rix::pdf::TableStyle{};\nstyle.set_stripe_rows(true);\ntable.set_style(style);',
  "rix::pdf::version": 'auto library_version = rix::pdf::version();',
  "rix::pdf::version_major": 'int major = rix::pdf::version_major();',
  "rix::pdf::version_minor": 'int minor = rix::pdf::version_minor();',
  "rix::pdf::version_patch": 'int patch = rix::pdf::version_patch();',
  "rix::pdf::version_number": 'int encoded = rix::pdf::version_number();',
  "rix::pdf::to_string": 'auto label = rix::pdf::to_string(rix::pdf::Align::Left);',
  "rix::pdf::is_left": 'bool left = rix::pdf::is_left(rix::pdf::Align::Left);',
  "rix::pdf::is_center": 'bool center = rix::pdf::is_center(rix::pdf::Align::Center);',
  "rix::pdf::is_right": 'bool right = rix::pdf::is_right(rix::pdf::Align::Right);',
  "rix::pdf::is_justify": 'bool justify = rix::pdf::is_justify(rix::pdf::Align::Justify);',
  "rix::pdf::operator==": 'bool same = rix::pdf::Color::black() == rix::pdf::Color::black();',
  "rix::pdf::operator!=": 'bool different = rix::pdf::Color::black() != rix::pdf::Color::white();',
  "rix::pdf::make_pdf_ok": 'auto error = rix::pdf::make_pdf_ok();\nif (error.ok())\n{\n    // No PDF error is present.\n}',
  "rix::pdf::make_pdf_error": 'auto error = rix::pdf::make_pdf_error(rix::pdf::PdfErrorCode::InvalidInput, "Invalid value");',
  "rix::pdf::base_font_name": 'auto name = rix::pdf::base_font_name(rix::pdf::Font::HelveticaBold);',
  "rix::pdf::family_name": 'auto name = rix::pdf::family_name(rix::pdf::Font::Courier);',
  "rix::pdf::font_family": 'auto family = rix::pdf::font_family(rix::pdf::Font::TimesBold);',
  "rix::pdf::font_style": 'auto style = rix::pdf::font_style(rix::pdf::Font::TimesBold);',
  "rix::pdf::is_bold": 'bool bold = rix::pdf::is_bold(rix::pdf::Font::HelveticaBold);',
  "rix::pdf::is_italic": 'bool italic = rix::pdf::is_italic(rix::pdf::Font::TimesItalic);',
  "rix::pdf::is_monospaced": 'bool monospaced = rix::pdf::is_monospaced(rix::pdf::Font::Courier);',
  "rix::pdf::is_standard_font": 'bool standard = rix::pdf::is_standard_font(rix::pdf::Font::Helvetica);',
  "rix::pdf::is_solid": 'bool solid = rix::pdf::is_solid(rix::pdf::LineStyle::Solid);',
  "rix::pdf::is_dashed": 'bool dashed = rix::pdf::is_dashed(rix::pdf::LineStyle::Dashed);',
  "rix::pdf::is_dotted": 'bool dotted = rix::pdf::is_dotted(rix::pdf::LineStyle::Dotted);',
  "rix::pdf::POINTS_PER_INCH": 'rix::pdf::Point inches_in_points = rix::pdf::POINTS_PER_INCH;',
  "rix::pdf::MILLIMETERS_PER_INCH": 'float millimeters = rix::pdf::MILLIMETERS_PER_INCH;',
  "rix::pdf::centimeters": 'rix::pdf::Point width = rix::pdf::centimeters(2.5F);',
  "rix::pdf::points_to_inches": 'float inches = rix::pdf::points_to_inches(144.0F);',
  "rix::pdf::points_to_millimeters": 'float millimeters = rix::pdf::points_to_millimeters(72.0F);',
  "rix::pdf::points_to_centimeters": 'float centimeters = rix::pdf::points_to_centimeters(72.0F);',
  "rix::pdf::is_positive": 'bool positive = rix::pdf::is_positive(1.0F);',
  "rix::pdf::is_non_negative": 'bool allowed = rix::pdf::is_non_negative(0.0F);',
  "rix::pdf::clamp_non_negative": 'rix::pdf::Point width = rix::pdf::clamp_non_negative(-1.0F);',
  "rix::pdf::pdf_color_space_name": 'auto name = rix::pdf::pdf_color_space_name(rix::pdf::ImageColorSpace::DeviceRGB);',
 },
 "csv": {
  "Row": 'rix::csv::Row row = {"Ada", "C++", ""};',
  "Table": 'rix::csv::Table table = {{"name", "language"}, {"Ada", "C++"}};',
  "Options": "rix::csv::Options options;\noptions.separator = ';';\noptions.max_field_size = 4096;\nauto table = rix::csv::parse(input, options);",
  "WriteOptions": 'rix::csv::WriteOptions options;\noptions.line_ending = "\\r\\n";\nauto bytes = rix::csv::write(table, options);',
  "StreamingParser": 'rix::csv::StreamingParser parser([](const rix::csv::Row &row)\n{\n    // Process row before this callback returns.\n});\nparser.parse(input);',
  "ParseError": 'try\n{\n    auto table = rix::csv::parse(input);\n}\ncatch (const rix::csv::ParseError &error)\n{\n    std::cerr << error.line() << ":" << error.col() << ": " << error.message() << \'\\n\';\n}',
  "RowView": 'for (auto row : rix::csv::rows(table))\n{\n    auto index = rix::csv::column_index(row.header(), "name");\n    if (index && *index < row.data().size())\n    {\n        std::cout << row.at(*index) << \'\\n\';\n    }\n}',
  "DictReader": 'rix::csv::DictReader reader(table);\nfor (auto row : reader)\n{\n    // Use row while table is alive.\n}',
  "DictWriter": 'rix::csv::DictWriter writer({"name", "age"});\nwriter.writerow({{"name", "Ada"}, {"age", "9"}});\nauto bytes = writer.str();',
  "Dialect": 'auto guess = rix::csv::sniff(sample);\noptions.separator = guess.separator;',
  "rix::csv::parse": 'rix::csv::Options options;\noptions.max_field_size = 4096;\nauto table = rix::csv::parse(input, options);',
  "rix::csv::write": 'rix::csv::Table table = {{"a", "b"}};\nauto bytes = rix::csv::write(table);',
  "rix::csv::write_row": 'auto line = rix::csv::write_row({"a", "b,c"});\n// line is a,"b,c" without a final line ending.',
  "rix::csv::write_to": 'rix::csv::write_to(output, table);\nif (!output.good())\n{\n    // Handle the stream failure.\n}',
  "rix::csv::load": 'try\n{\n    auto table = rix::csv::load("data.csv");\n}\ncatch (const std::ios_base::failure &error)\n{\n    // Handle the file failure.\n}',
  "rix::csv::save": 'rix::csv::save("output.csv", table);\n// Handle std::ios_base::failure at the application boundary.',
  "rix::csv::rows": 'for (auto row : rix::csv::rows(table))\n{\n    // row borrows table storage.\n}',
  "rix::csv::column_index": 'auto index = rix::csv::column_index(table.front(), "name");\nif (index)\n{\n    // Use *index as a zero-based column index.\n}',
  "rix::csv::column": 'auto names = rix::csv::column(table, "name");',
  "rix::csv::select_columns": 'auto selected = rix::csv::select_columns(table, {"name", "city"});',
  "rix::csv::filter_rows": 'auto selected = rix::csv::filter_rows(table, [](const rix::csv::Row &row)\n{\n    return row.size() > 1;\n});',
  "rix::csv::transform_fields": 'auto changed = rix::csv::transform_fields(table, [](std::string &field)\n{\n    field += "!";\n});',
  "rix::csv::transpose": 'auto transposed = rix::csv::transpose(table);',
  "rix::csv::vstack": 'auto combined = rix::csv::vstack(first, second);',
  "rix::csv::vstack_skip_header": 'auto combined = rix::csv::vstack_skip_header(first, second);',
  "rix::csv::tables_equal": 'bool equal = rix::csv::tables_equal(first, second);',
  "rix::csv::sniff": 'auto guess = rix::csv::sniff(sample);\noptions.separator = guess.separator;',
  "rix::csv::describe": 'std::cout << rix::csv::describe(table) << \'\\n\';',
  "Csv": 'rix::csv::Csv csv;\nauto table = csv.parse(input);',
  "rix::csv::version": 'auto header_version = rix::csv::version();\n// This is not the Registry package version.',
  "RIXCPP_CSV_VERSION_MAJOR": 'int header_major = RIXCPP_CSV_VERSION_MAJOR;',
  "RIXCPP_CSV_VERSION_MINOR": 'int header_minor = RIXCPP_CSV_VERSION_MINOR;',
  "RIXCPP_CSV_VERSION_PATCH": 'int header_patch = RIXCPP_CSV_VERSION_PATCH;',
  "RIXCPP_CSV_VERSION": 'int encoded_header_version = RIXCPP_CSV_VERSION;',
  "InputStreamLike": 'static_assert(rix::csv::InputStreamLike<std::istream>);',
  "RowPredicate": 'auto accepts = [](const rix::csv::Row &row) { return !row.empty(); };\nstatic_assert(rix::csv::RowPredicate<decltype(accepts)>);',
  "FieldTransformer": 'auto change = [](std::string &field) { field += "!"; };\nstatic_assert(rix::csv::FieldTransformer<decltype(change)>);',
  "rix::csv::RowView::iterator": 'for (auto [name, value] : rix::csv::RowView(header, data))\n{\n    // name and value borrow the rows.\n}',
  "rix::csv::DictReader::iterator": 'for (auto row : reader)\n{\n    // row borrows the reader table.\n}',
 }
}
MEMBER_NOTES = {
 "rix::csv::Options::max_field_size": "Maximum parsed field bytes after optional trimming and before field_transformer. Zero disables the limit. A transformer can enlarge the field after this check.",
 "rix::csv::Options::skip_empty_lines": "Drops a row only if its fields are empty after field_transformer runs. A transformer can make a blank line nonempty.",
 "rix::csv::Options::skip_comments": "Comment filtering occurs after field_transformer. A transformer may change whether the row begins with the configured comment byte.",
 "rix::csv::DictWriter::flush_to": "Writes the current buffer and then clears it. If the output stream records a failure without throwing, the buffer is still cleared; check the stream state.",
 "rix::csv::DictReader::DictReader": "The const Table overload borrows; the Table rvalue overload owns. Do not copy or move an owning reader in this version.",
 "rix::csv::RowView::contains": "Checks only whether the header contains the name. A short data row may still make operator[] throw.",
}
def slug(value):
    value = value.replace("operator==","operator-equal").replace("operator!=","operator-not-equal").replace("operator[]","operator-index").replace("operator++","operator-increment").replace("operator*","operator-dereference").replace("~","destructor-")
    return re.sub("[^a-z0-9]+","-",value.lower()).strip("-")
def brief(raw):
    if not raw: return ""
    lines=[]
    for line in raw.splitlines():
        line=re.sub(r"^\s*(?:/\*+|\*/|\*|///)\s?","",line).strip()
        if not line:
            if lines: break
            continue
        if line.startswith("@brief"):line=line[6:].strip()
        if line.startswith(("@param","@return","@throws","@code","@endcode","@note","@deprecated","@tparam")):break
        if not line.startswith("//"):lines.append(line)
    result=" ".join(lines)
    if any(x in result.lower() for x in ("arbitrarily large","larger than available ram","strict rfc","every aspect","no memory is consumed")):return ""
    result=result.replace("@p ","").replace(" — ",": ")
    if result.endswith("for example:"):result=result[:-12].rstrip()
    return result[:400]
def page(path,title,description,route,body):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text("---\ntitle: "+title+"\ndescription: "+description+"\nroute: "+route+"\n---\n"+body.rstrip()+"\n")
def process(lib):
    inventory=ROOT/"planning"/("rix-"+lib+"-public-api.json")
    data=json.loads(inventory.read_text());old=data["entities"]
    # Repeated namespace openings and forward declarations do not create new identities.
    defined={(e["name"],e["kind"]) for e in old if e["kind"] in ("class","struct","enum") and any(x["name"].startswith(e["name"]+"::") for x in old)}
    seen={};entries=[]
    for e in old:
        if e["kind"] in ("class","struct","enum") and (e["name"],e["kind"]) in defined and e["declaration"].strip().endswith(";"):continue
        key=(e["name"],e["kind"],e["declaration"]) if e["kind"]!="namespace" else (e["name"],"namespace")
        if key in seen:
            previous=entries[seen[key]]
            if e["kind"] in ("class","struct","enum") and e["line"]>previous["line"]:
                entries[seen[key]]=e
            continue
        seen[key]=len(entries);entries.append(e)
    entries.sort(key=lambda e:(e["header"],e["line"],e["name"],e["kind"]))
    data["entities"]=entries
    base="/libraries/"+lib+"/reference/"
    reference_dir=ROOT/"content/en/libraries"/lib/"reference"
    if reference_dir.exists():
        shutil.rmtree(reference_dir)
    groups=defaultdict(list)
    records={e["name"]:e for e in entries if e["kind"] in ("class","struct","class_template","enum")}
    for e in entries:
        e["source_revision"]=data["content_equivalent_git_revision"]
        if e["kind"]=="namespace":
            # libclang can return only the trailing token of a shorthand
            # namespace opening. Store a valid namespace synopsis instead.
            e["declaration"]="namespace "+e["name"]+"\n{\n}"
        if e["disposition"] in ("private_implementation","implementation_detail"):
            e["documentation_disposition"]="excluded_private" if e["disposition"]=="private_implementation" else "excluded_implementation_detail"
            e["reference_route"]=None
            e["member_anchor"]=None
            continue
        if e["kind"]=="namespace":
            route=base+"namespaces/"
        else:
            parent=e["name"].rsplit("::",1)[0] if "::" in e["name"] else ""
            if e["kind"] in ("class","struct","class_template","enum"):
                route=base+"types/"+slug(e["name"].replace("rix::"+lib+"::",""))+"/"
            elif parent in records:
                route=base+"types/"+slug(parent.replace("rix::"+lib+"::",""))+"/"
            elif e["kind"] in ("alias","concept"):
                route=base+"types/"+slug(e["name"].replace("rix::"+lib+"::",""))+"/"
            elif e["kind"] in ("macro","variable"):
                route=base+"constants/"+slug(e["name"].replace("rix::"+lib+"::",""))+"/"
            else:
                route=base+"functions/"+slug(e["name"].replace("rix::"+lib+"::",""))+"/"
        e["reference_route"]=route
        e["documentation_disposition"]=e["disposition"]
        groups[route].append(e)
    for route,group in groups.items():
        counts=Counter()
        for e in group:
            name=e["name"].split("::")[-1]
            counts[name]+=1
            e["member_anchor"]=slug(name)+("-"+str(counts[name]) if counts[name]>1 else "")
        if route.endswith("/namespaces/"):
            body="# Namespaces {#namespaces}\n\nThe canonical library namespace is `rix::"+lib+"`. The other listed namespaces are exposed through installed headers. Each declaration below is a syntax synopsis; the source link shows the actual namespace opening.\n\n"
            for e in group:
                body+="## `"+e["name"]+"` {#"+e["member_anchor"]+"}\n\n```cpp\n"+e["declaration"].strip()+"\n```\n\n[Source declaration]("+e["source_url"]+").\n\n"
            page(ROOT/"content/en/libraries"/lib/"reference/namespaces/index.md",lib.upper()+" namespaces","Namespaces in the published "+lib.upper()+" package.",route,body)
            continue
        root=next((e for e in group if e["kind"] in ("class","struct","class_template","enum","alias","concept")),group[0])
        name=root["name"];short=name.split("::")[-1];classification=root["disposition"]
        introduction=(NOTES[lib].get(name) or NOTES[lib].get(short)) if classification=="public" else None
        introduction=introduction or brief(root.get("raw_comment",""))
        if not introduction:
            if classification=="legacy_header":
                introduction=""
            else:
                introduction="Declaration available in the published "+lib.upper()+" package."
        body="# "+name+" {#api-"+slug(name)+"}\n\n"
        if introduction: body+=introduction+"\n\n"
        if classification=="legacy_header":
            body+="**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.\n\n"
        elif classification in ("low_level_public","implementation_detail"):
            body+="**Low-level or implementation-reachable interface.** This declaration is present in an installed header but lies outside the primary facade. No independent compatibility promise is established.\n\n"
        if "[[deprecated" in root["declaration"]:
            body+="**Deprecated in this version.** Use the replacement named in the declaration. No removal date is established by the published package policy.\n\n"
        if lib=="csv" and (short.startswith("RIXCPP_CSV_VERSION") or name=="rix::csv::version"):
            body+="**Version label discrepancy.** This header reports 2.0.0; the Registry package is 0.1.0. See [compatibility](/libraries/csv/docs/guarantees-and-limitations/).\n\n"
        body+="Declared in `<"+root["header"].removeprefix("include/")+">`. Available in `rixcpp/"+lib+"@0.1.0`.\n\n"
        if root["kind"] in ("class","struct","class_template"):
            body+="The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.\n\n"
        type_root=root["kind"] in ("class","struct","class_template","enum","alias","concept")
        example=EXAMPLES[lib].get(name) or EXAMPLES[lib].get(short)
        if not type_root:
            if example and classification=="public":
                body+="## Example {#example}\n\nThis fragment assumes the library header and the named surrounding values are in scope.\n\n```cpp\n"+example+"\n```\n\n"
            body+="## Declarations {#declarations}\n\n"
        for position,e in enumerate(group):
            label=e["name"].split("::")[-1]
            if type_root and e is root:
                body+="## Public interface {#"+e["member_anchor"]+"}\n\n"
            else:
                if type_root and position==1:
                    if example and classification=="public":
                        body+="## Example {#example}\n\nThis fragment assumes the library header and the named surrounding values are in scope.\n\n```cpp\n"+example+"\n```\n\n"
                    body+="## Members {#members}\n\n"
                body+="### `"+label+"` {#"+e["member_anchor"]+"}\n\n"
            declaration=e["declaration"].strip()
            if e["kind"] in ("class","struct","class_template","enum"):
                children=[x for x in group if x is not e and x["name"].startswith(e["name"]+"::") and x["name"].count("::")==e["name"].count("::")+1 and x["disposition"] not in ("private_implementation","implementation_detail")]
                members=[]
                for child in children:
                    if child["kind"] in ("class","struct","enum"):
                        members.append(child["declaration"].strip()+";")
                    elif child["kind"]!="enumerator":
                        members.append(child["declaration"].strip())
                if e["kind"]=="enum":
                    members=[x["declaration"].strip().rstrip(",") for x in children if x["kind"]=="enumerator"]
                    declaration+="\n{\n"+",\n".join("    "+m for m in members)+"\n};"
                else:
                    declaration+="\n{\npublic:\n"+ "\n\n".join("    "+m.replace("\n","\n    ") for m in members)+"\n};"
            body+="```cpp\n"+declaration+"\n```\n\n"
            description=MEMBER_NOTES.get(e["name"]) or brief(e.get("raw_comment",""))
            if description and not (e is root and description==introduction):body+=description+"\n\n"
            if e["parameters"]:
                params=", ".join("`"+p["name"]+"` (`"+p["type"]+"`)" for p in e["parameters"] if p["name"])
                if params:body+="Parameters: "+params+".\n\n"
            if e["return_type"] and e["kind"] in ("method","function","function_template","conversion"):
                body+="Returns `"+e["return_type"]+"`.\n\n"
            body+="[Published-source declaration]("+e["source_url"]+").\n\n"
        if type_root and len(group)==1 and example and classification=="public":
            body+="## Example {#example}\n\nThis fragment assumes the library header and the named surrounding values are in scope.\n\n```cpp\n"+example+"\n```\n\n"
        body+="["+lib.upper()+" guides](/libraries/"+lib+"/docs/) · ["+lib.upper()+" reference]("+base+")\n"
        rel=route.removeprefix(base).strip("/")
        page(ROOT/"content/en/libraries"/lib/"reference"/rel/"index.md",name,"Declarations and use of "+name+" in "+lib.upper()+" 0.1.0.",route,body)
    index="# "+lib.upper()+" API reference {#api-reference}\n\nThese declarations are available in the published `rixcpp/"+lib+"` 0.1.0 package. Header availability is distinct from a cross-version compatibility commitment. Start with the ["+lib.upper()+" guides](/libraries/"+lib+"/docs/) for workflows and limitations.\n\n"
    for category in ("types","functions","constants"):
        index+="## "+category.title()+" {#"+category+"}\n\n"
        for route,group in sorted(groups.items()):
            if "/"+category+"/" not in route:continue
            root=next((e for e in group if e["kind"] in ("class","struct","class_template","enum","alias","concept")),group[0])
            index+="- [`"+root["name"]+"`]("+route+")"
            if root["disposition"]!="public":index+=" ("+root["disposition"].replace("_"," ")+")"
            index+="\n"
        index+="\n"
    index+="[Namespaces]("+base+"namespaces/)\n"
    page(ROOT/"content/en"/(lib+"-reference.md"),lib.upper()+" API reference","Public API declarations for "+lib.upper()+" 0.1.0.",base,index)
    inventory.write_text(json.dumps(data,indent=2)+"\n")
    print(lib,len(entries),"identities",len(groups),"reference pages",dict(Counter(e["documentation_disposition"] for e in entries)))
for lib in ("pdf","csv"):process(lib)
