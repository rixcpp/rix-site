"""Inventory installed-source library headers with libclang 17.

The inventory includes explicitly declared identities, not implicit C++ members.
Headers are compared with the published package tree separately.
"""
from pathlib import Path
from clang import cindex as ci
from collections import Counter
import hashlib,json,re,sys
ci.Config.set_library_file('/lib/x86_64-linux-gnu/libclang-17.so.17')
SITE=Path(__file__).resolve().parents[1]
CONFIG={
 'pdf': {'root':SITE.parent/'pdf','revision':'8b90e68e600043e31fc71b5257dca37b5e02a635','digest':'sha256:7a887275a5d40f38f6c9508905c057cc904881463302b693a84188b9dea00b3f','includes':['rix/pdf.hpp','rix/pdf/pdf.hpp']},
 'csv': {'root':SITE.parent/'csv','revision':'254ffe3a102b99fd6edb49baab01f982147a16ad','digest':'sha256:9d32ea208d1608c41fd0fe6ffb1c99cfbd7b1a7475101c29bc0d8a83a033b327','includes':['rix/csv.hpp']},
}
K={
 ci.CursorKind.NAMESPACE:'namespace',ci.CursorKind.CLASS_DECL:'class',ci.CursorKind.STRUCT_DECL:'struct',ci.CursorKind.ENUM_DECL:'enum',ci.CursorKind.ENUM_CONSTANT_DECL:'enumerator',
 ci.CursorKind.TYPE_ALIAS_DECL:'alias',ci.CursorKind.TYPEDEF_DECL:'alias',ci.CursorKind.CONCEPT_DECL:'concept',ci.CursorKind.CLASS_TEMPLATE:'class_template',
 ci.CursorKind.FUNCTION_DECL:'function',ci.CursorKind.FUNCTION_TEMPLATE:'function_template',ci.CursorKind.CXX_METHOD:'method',ci.CursorKind.CONSTRUCTOR:'constructor',ci.CursorKind.DESTRUCTOR:'destructor',
 ci.CursorKind.CONVERSION_FUNCTION:'conversion',ci.CursorKind.FIELD_DECL:'field',ci.CursorKind.VAR_DECL:'variable',ci.CursorKind.MACRO_DEFINITION:'macro',
}
RECORD={ci.CursorKind.CLASS_DECL,ci.CursorKind.STRUCT_DECL,ci.CursorKind.CLASS_TEMPLATE}
FUNC={ci.CursorKind.FUNCTION_DECL,ci.CursorKind.FUNCTION_TEMPLATE,ci.CursorKind.CXX_METHOD,ci.CursorKind.CONSTRUCTOR,ci.CursorKind.DESTRUCTOR,ci.CursorKind.CONVERSION_FUNCTION}

def extract(name):
 cfg=CONFIG[name];root=cfg['root'];inc=root/'include';headers=sorted((inc/'rix').rglob('*.hpp'))
 wrapper='\n'.join(f'#include <{i}>' for i in cfg['includes'])+'\n'
 tu=ci.Index.create().parse(f'/tmp/{name}-api-inventory.cpp',args=['-std=c++20',f'-I{inc}'],unsaved_files=[(f'/tmp/{name}-api-inventory.cpp',wrapper)],options=ci.TranslationUnit.PARSE_DETAILED_PROCESSING_RECORD)
 diags=[str(x) for x in tu.diagnostics if x.severity>=ci.Diagnostic.Error]
 if diags:raise RuntimeError('\n'.join(diags))
 cache={};rows=[];seen=set()
 def file_of(c):
  if not c.location.file:return None
  p=Path(c.location.file.name).resolve()
  try: rel=p.relative_to(root)
  except ValueError:return None
  return p,rel
 def source(c):
  f=file_of(c)
  if not f:return ''
  p,_=f
  if p not in cache:cache[p]=p.read_bytes()
  s=cache[p]
  a,b=c.extent.start.offset,c.extent.end.offset
  if a>=b or a>=len(s):return ''
  return s[a:min(b,len(s))].decode('utf-8',errors='replace')
 def declaration(c,kind):
  raw=source(c).strip()
  if not raw:return c.spelling
  if kind in ('namespace','class','struct','class_template','enum'):
   # Class and enum bodies are documented as addressable members.
   raw=raw.split('{',1)[0].rstrip()
  elif c.kind in FUNC:
   bodies=[x for x in c.walk_preorder() if x.kind==ci.CursorKind.COMPOUND_STMT]
   if bodies:
    offset=min(x.extent.start.offset for x in bodies)
    start=c.extent.start.offset
    if offset>start:
     p,_=file_of(c)
     raw=cache[p][start:offset].decode('utf-8',errors='replace').strip()
   if c.kind==ci.CursorKind.CONSTRUCTOR:
    raw=re.sub(r'(\)(?:\s+noexcept)?)\s*:\s*.*$',r'\1',raw,flags=re.S)
   if not raw.endswith(';'):raw+=';'
  elif kind=='macro':
   p,_=file_of(c)
   lines=cache[p].decode('utf-8',errors='replace').splitlines()
   pos=c.location.line-1
   parts=[]
   while pos<len(lines):
    parts.append(lines[pos])
    if not lines[pos].rstrip().endswith('\\'):break
    pos+=1
   raw='\n'.join(parts)
  elif kind=='enumerator':
   raw=raw.rstrip(',')
  elif kind in ('field','variable','alias','concept') and not raw.endswith(';'):
   raw+=';'
  return raw
 def visit(c,parts=(),public=True,within_detail=False,record=None):
  kind=K.get(c.kind)
  f=file_of(c)
  if kind and f:
   path,rel=f
   q='::'.join((*parts,c.spelling)) if c.spelling else '::'.join(parts)
   is_detail=within_detail or 'detail' in parts or c.spelling=='detail'
   is_legacy=name=='pdf' and (q=='pdf' or q.startswith('pdf::'))
   access='public' if public else 'private'
   if is_detail:disp='implementation_detail'
   elif not public:disp='private_implementation'
   elif is_legacy:disp='legacy_header'
   elif name=='pdf' and ('::writer::' in q or q=='rix::pdf::writer'):disp='low_level_public'
   else:disp='public'
   if kind=='macro':
    q=c.spelling
    if not q.startswith('RIXCPP_CSV_VERSION'):return
    disp='public'
   dec=declaration(c,kind)
   key=f'{q} {kind} @{rel}:{c.location.line}'
   if key not in seen:
    seen.add(key)
    rows.append({'key':key,'name':q,'kind':kind,'header':str(rel),'line':c.location.line,'declaration':dec,'raw_comment':c.raw_comment or '',
      'access':access,'disposition':disp,'return_type':c.result_type.spelling if c.kind in FUNC and c.kind!=ci.CursorKind.CONSTRUCTOR else None,
      'parameters':[{'name':a.spelling,'type':a.type.spelling} for a in c.get_arguments()] if c.kind in FUNC and c.kind!=ci.CursorKind.FUNCTION_TEMPLATE else [],
      'source_url':f'https://github.com/rixcpp/{name}/blob/{cfg["revision"]}/{rel}#L{c.location.line}',
      'reference_route':None,'member_anchor':None})
  else:q='::'.join(parts)
  # Descend only into project namespaces, records and enums. Templates can wrap a record.
  if c.kind==ci.CursorKind.TRANSLATION_UNIT:
   for ch in c.get_children():
    if ch.kind==ci.CursorKind.MACRO_DEFINITION:visit(ch,parts,True)
    elif ch.kind==ci.CursorKind.NAMESPACE and file_of(ch):visit(ch,parts,True)
   return
  if c.kind==ci.CursorKind.NAMESPACE:
   for ch in c.get_children():visit(ch,(*parts,c.spelling),public,within_detail or c.spelling=='detail')
  elif c.kind in RECORD:
   default=c.kind!=ci.CursorKind.CLASS_DECL
   for ch in c.get_children():
    if ch.kind==ci.CursorKind.CXX_ACCESS_SPEC_DECL:continue
    if ch.kind in K:
     spec=ch.access_specifier
     ch_public=(spec==ci.AccessSpecifier.PUBLIC) if spec!=ci.AccessSpecifier.INVALID else default
     # Class templates can contain a duplicate record child at the same line.
     if c.kind==ci.CursorKind.CLASS_TEMPLATE and ch.kind in RECORD and ch.spelling==c.spelling and ch.location.line==c.location.line:
      visit_children(ch,(*parts,c.spelling),public,within_detail);continue
     visit(ch,(*parts,c.spelling),public and ch_public,within_detail)
  elif c.kind==ci.CursorKind.ENUM_DECL:
   for ch in c.get_children():
    if ch.kind==ci.CursorKind.ENUM_CONSTANT_DECL:visit(ch,(*parts,c.spelling),public,within_detail)
 def visit_children(c,parts,public,detail):
  for ch in c.get_children():
   if ch.kind in K:
    spec=ch.access_specifier
    ch_public=(spec==ci.AccessSpecifier.PUBLIC) if spec!=ci.AccessSpecifier.INVALID else c.kind==ci.CursorKind.STRUCT_DECL
    visit(ch,parts,public and ch_public,detail)
 visit(tu.cursor)
 # Root namespaces are included; public docs classify reachable lower layers separately.
 rows.sort(key=lambda e:(e['header'],e['line'],e['name'],e['kind']))
 public_counts=Counter(e['disposition'] for e in rows)
 output={'schema_version':1,'package':f'rixcpp/{name}','version':'0.1.0','artifact_digest':cfg['digest'],'content_equivalent_git_revision':cfg['revision'],
         'headers':[str(p.relative_to(root)) for p in headers], 'entities':rows}
 fingerprint=hashlib.sha256(json.dumps({'headers':output['headers'],'declarations':[(e['key'],e['declaration'],e['disposition']) for e in rows]},sort_keys=True).encode()).hexdigest()
 if '--check' in sys.argv:
  ledger=json.loads((SITE/'planning/rix-library-source-fingerprints.json').read_text())
  if fingerprint!=ledger[name]:
   raise RuntimeError(f'{name}: published-header identity or declaration changed')
 else:
  (SITE/'planning'/f'rix-{name}-public-api.json').write_text(json.dumps(output,indent=2)+'\n')
 print(name,len(headers),'headers',len(rows),'identities',dict(public_counts),dict(Counter(e['kind'] for e in rows)))
for n in ('pdf','csv'):extract(n)
