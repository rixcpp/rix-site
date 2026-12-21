// Shared presentation metadata. Release identities remain independent.
export const libraries = [
  {
    id: 'pdf',
    name: 'PDF',
    category: 'Documents',
    package: 'rixcpp/pdf',
    version: '0.1.0',
    description: 'Generate PDF documents with pages, text, drawing, tables, JPEG images and metadata.',
    requirements: 'C++20 · static library · MIT',
    entry: '/libraries/pdf/',
    docs: '/libraries/pdf/docs/',
    reference: '/libraries/pdf/reference/',
    releases: '/libraries/pdf/releases/',
    source: 'https://github.com/rixcpp/pdf',
    registry: 'https://registry.vixcpp.com/rixcpp/pdf'
  },
  {
    id: 'csv',
    name: 'CSV',
    category: 'Data',
    package: 'rixcpp/csv',
    version: '0.1.0',
    description: 'Parse and write CSV data with configurable formats, streams and row operations.',
    requirements: 'C++20 · header only · MIT',
    entry: '/libraries/csv/',
    docs: '/libraries/csv/docs/',
    reference: '/libraries/csv/reference/',
    releases: '/libraries/csv/releases/',
    source: 'https://github.com/rixcpp/csv',
    registry: 'https://registry.vixcpp.com/rixcpp/csv'
  }
];

export const interfaceText = {
  en: {
    skip: 'Skip to content', search: 'Search', searchSite: 'Search site', menu: 'Menu',
    github: 'GitHub', registry: 'Registry', onPage: 'On this page',
    documentMenu: 'Browse documentation', previous: 'Previous', next: 'Next',
    copy: 'Copy', copyAll: 'Copy all', copyCommands: 'Copy commands', copied: 'Copied',
    selectText: 'Select text', allLibraries: 'All libraries', librarySearch: 'Find a library',
    noLibraries: 'No libraries match this search.', librariesCount: 'libraries',
    frameworkDocs: 'Framework documentation', pdfDocs: 'PDF documentation', csvDocs: 'CSV documentation',
    overview: 'Overview', source: 'Source', apiReference: 'API reference',
    package: 'Package', version: 'Version', requirements: 'Requirements',
    company: 'Developed by Softadastra', home: 'Rix home', by: 'By'
  },
  fr: {
    skip: 'Aller au contenu', search: 'Rechercher', searchSite: 'Rechercher sur le site', menu: 'Menu',
    github: 'GitHub', registry: 'Registre', onPage: 'Sur cette page',
    documentMenu: 'Parcourir la documentation', previous: 'Précédent', next: 'Suivant',
    copy: 'Copier', copyAll: 'Tout copier', copyCommands: 'Copier les commandes', copied: 'Copié',
    selectText: 'Sélectionner le texte', allLibraries: 'Toutes les bibliothèques', librarySearch: 'Chercher une bibliothèque',
    noLibraries: 'Aucune bibliothèque ne correspond.', librariesCount: 'bibliothèques',
    frameworkDocs: 'Documentation du framework', pdfDocs: 'Documentation PDF', csvDocs: 'Documentation CSV',
    overview: 'Vue d’ensemble', source: 'Source', apiReference: 'Référence API',
    package: 'Package', version: 'Version', requirements: 'Prérequis',
    company: 'Développé par Softadastra', home: 'Accueil Rix', by: 'Par'
  }
};

export const primaryNavigation = [
  {label:'Framework',route:'/framework/',links:[
    ['Overview','/framework/'],['Get started','/docs/first-application/'],
    ['Architecture','/docs/architecture/overview/'],['Production','/docs/production/configuration/'],
    ['Security','/docs/security/security-model/'],['Compatibility','/docs/compatibility/'],
    ['Releases','/framework/releases/']]},
  {label:'Libraries',route:'/libraries/',links:[
    ['All libraries','/libraries/'],['PDF','/libraries/pdf/'],['CSV','/libraries/csv/']]},
  {label:'Docs',route:'/docs/',links:[
    ['Framework documentation','/docs/'],['App and routes','/docs/app-and-routes/'],['Framework API reference','/docs/reference/'],
    ['Specifications','/docs/specifications/'],['PDF documentation','/libraries/pdf/docs/'],
    ['PDF API reference','/libraries/pdf/reference/'],['CSV documentation','/libraries/csv/docs/'],
    ['CSV API reference','/libraries/csv/reference/']]},
  {label:'Learn',route:'/learn/'},
  {label:'Community',route:'/community/'},
  {label:'News',route:'/news/'}
];

export const primaryLabelsFr = {
  Framework:'Framework', Libraries:'Bibliothèques', Docs:'Documentation',
  Learn:'Apprendre', Community:'Communauté', News:'Actualités'
};
