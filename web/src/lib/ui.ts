/** Textos de interfaz (UTF-8 via escapes para evitar corrupcion en Windows) */
export const UI = {
  back: '\u2190',
  menu: 'Men\u00fa',
  tecnico: 'T\u00e9cnico',
  year: 'A\u00f1o',
  authorship: 'Autor\u00eda',
  role: 'Rol',
  plate: 'L\u00e1mina',
  plates: 'l\u00e1minas',
  seeCollection: 'Ver colecci\u00f3n',
  portfolio: 'Portfolio',
  modelistaTag: 'Modelista \u00b7 Alta costura',
  selection: 'Selecci\u00f3n',
  featuredWork: 'Trabajos destacados',
  seeAllPortfolio: 'Ver todo el portfolio',
  seeAllPlates: 'Ver todas las l\u00e1minas',
  seeFullStudy: 'Ver estudio completo',
  featuredPlates: 'L\u00e1minas destacadas',
  fullArchive: 'Archivo completo',
  openViewer: 'Ampliar',
  closeViewer: 'Cerrar',
  plateOf: 'de',
  onThisPage: 'En esta p\u00e1gina',
  course: 'Curso',
  nav: {
    colecciones: 'Colecciones',
    proceso: 'Proceso',
    tecnico: 'T\u00e9cnico',
    sobre: 'Sobre',
  },
  sections: {
    coleccionesLead:
      'Piezas conceptuales y narrativas donde la indumentaria se construye como sistema visual y escult\u00f3rico.',
    procesoLead:
      'Referentes, materiales y estudios que sostienen el desarrollo de cada colecci\u00f3n.',
    tecnicoLead:
      'Molder\u00eda, fichas de producto y especificaciones de calidad para la industria de la confecci\u00f3n.',
    sobreStudio: 'Estudio',
    servicios: 'Servicios',
    contacto: 'Contacto',
    contactoPlaceholder: 'Completar con email, Instagram o WhatsApp de Priscila.',
    sobreLine1:
      'Su trabajo articula investigaci\u00f3n conceptual, desarrollo de prototipos de alta costura y documentaci\u00f3n t\u00e9cnica para producci\u00f3n.',
    sobreLine2:
      'proyectos del archivo acad\u00e9mico y profesional, con transparencia en cada ficha.',
    sobreIntro2: 'Este sitio re\u00fane',
    investigacion: 'Investigaci\u00f3n',
    oficio: 'Oficio',
  },
  servicios: [
    'Modelista y molder\u00eda',
    'Desarrollo de prototipos \u00b7 alta costura',
    'Fichas de producto y especificaciones de calidad',
    'Investigaci\u00f3n de materiales y referentes',
  ],
} as const;

export function pageTitle(name: string, client: string): string {
  return name === client ? name : `${name} \u00b7 ${client}`;
}
