export interface PortfolioMeta {
  clienta: string;
  profesion: string;
  generado: string;
  total_proyectos: number;
  total_imagenes: number;
}

export type SeccionSitio = 'Colecciones' | 'Proceso' | 'T\u00e9cnico';

export interface Proyecto {
  id: string;
  titulo: string;
  categoria: string;
  tags: string[];
  anio: number;
  curso: string;
  seccion_sitio: SeccionSitio;
  seccion_carpeta: string;
  orden_sitio: number;
  destacado: boolean;
  priscila_rol: string;
  autoria: string;
  integrantes: string[];
  resumen: string;
  total_paginas: number;
  paginas_clave: number[];
  pdf: string;
  carpeta: string;
  assets_dir: string;
  imagenes: string[];
  nota_priscila?: string;
}

export interface Catalog {
  meta: PortfolioMeta;
  proyectos: Proyecto[];
}

export type SeccionSlug = 'colecciones' | 'proceso' | 'tecnico';
