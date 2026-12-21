const pdf = '/libraries/pdf/';
const csv = '/libraries/csv/';
const entries = (base, pairs) => pairs.map(([label, slug]) => [label, base + slug + '/']);
export const libraryGroups = {
  pdf: [
    {title:'Start',entries:[['Overview',pdf+'docs/'],...entries(pdf+'docs/',[
      ['Installation','installation'],['First document','getting-started'],['Documents','documents'],['Pages','pages']])]},
    {title:'Create',entries:entries(pdf+'docs/',[
      ['Coordinates and units','coordinates-and-units'],['Text and fonts','text-and-fonts'],['Drawing','drawing'],
      ['Tables','tables'],['JPEG images','images'],['Metadata','metadata']])},
    {title:'Operation',entries:entries(pdf+'docs/',[
      ['Serialization and file output','serialization'],['Errors and results','error-handling'],
      ['Resource ownership','resource-ownership'],['Memory behavior','memory'],['Security','security'],
      ['Compatibility and limitations','guarantees-and-limitations']])},
    {title:'API reference',entries:[['All declarations',pdf+'reference/'],
      ...entries(pdf+'reference/types/',[['Document','document'],['Page','page'],['Table','table'],
        ['Image','image'],['PdfModule','pdfmodule'],['PdfResult','pdfresult'],['PdfError','pdferror']])]},
    {title:'Version',entries:[['Package 0.1.0',pdf+'docs/0.1.0/'],['Release history',pdf+'releases/']]}
  ],
  csv: [
    {title:'Start',entries:[['Overview',csv+'docs/'],...entries(csv+'docs/',[
      ['Installation','installation'],['First program','getting-started'],['Rows and tables','data-model']])]},
    {title:'Read and write',entries:entries(csv+'docs/',[
      ['Parsing','parsing'],['Configuration','configuration'],['Writing','writing'],
      ['Quoting and delimiters','quoting-and-delimiters'],['Line endings','line-endings'],
      ['Files and streams','files-and-streams'],['Incremental parsing','streaming']])},
    {title:'Work with data',entries:entries(csv+'docs/',[
      ['Named columns','named-columns'],['Row views','row-views'],['Dictionaries','dictionaries'],
      ['Transformations','transformations'],['Dialect detection','dialect-detection']])},
    {title:'Operation',entries:entries(csv+'docs/',[
      ['Errors','error-handling'],['Encoding','encoding'],['Memory and security','memory-and-security'],
      ['Compatibility and limitations','guarantees-and-limitations']])},
    {title:'API reference',entries:[['All declarations',csv+'reference/'],
      ...entries(csv+'reference/types/',[['Options','options'],['WriteOptions','writeoptions'],
        ['ParseError','parseerror'],['RowView','rowview'],['DictReader','dictreader'],
        ['DictWriter','dictwriter'],['StreamingParser','streamingparser']])]},
    {title:'Version',entries:[['Package 0.1.0',csv+'docs/0.1.0/'],['Release history',csv+'releases/']]}
  ]
};
export const libraryGuidePages = Object.fromEntries(Object.entries(libraryGroups).map(([kind,groups]) =>
  [kind,groups.flatMap(group => group.entries.map(([label,route]) => ({label,route,section:group.title})))])
);
