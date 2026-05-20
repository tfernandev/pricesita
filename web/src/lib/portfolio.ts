import catalogData from '@portfolio/catalog.json';
import type { Catalog, Proyecto, SeccionSlug } from '../types/portfolio';

export const catalog = catalogData as Catalog;
export const meta = catalog.meta;
export const proyectos = catalog.proyectos;

const TECNICO = 'T\u00e9cnico';

const SECCION_MAP: Record<SeccionSlug, string> = {
  colecciones: 'Colecciones',
  proceso: 'Proceso',
  tecnico: TECNICO,
};

export type ImageSize = 'sm' | 'md' | 'full';

export function getProyectosBySeccion(seccion: SeccionSlug): Proyecto[] {
  const label = SECCION_MAP[seccion];
  return proyectos
    .filter((p) => p.seccion_sitio === label)
    .sort((a, b) => a.orden_sitio - b.orden_sitio);
}

export function getProyectoById(id: string): Proyecto | undefined {
  return proyectos.find((p) => p.id === id);
}

export function getDestacados(): Proyecto[] {
  return proyectos.filter((p) => p.destacado).sort((a, b) => a.orden_sitio - b.orden_sitio);
}

/** Imagenes WebP de alta definicion (generadas en prebuild) */
export function assetUrl(proyecto: Proyecto, page: number, size: ImageSize = 'full'): string {
  const padded = String(page).padStart(2, '0');
  const suffix = size === 'full' ? '' : size === 'md' ? '-md' : '-sm';
  return `/portfolio-hq/${proyecto.id}/page-${padded}${suffix}.webp`;
}

export function assetSrcSet(proyecto: Proyecto, page: number): string {
  return [
    `${assetUrl(proyecto, page, 'sm')} 720w`,
    `${assetUrl(proyecto, page, 'md')} 1400w`,
    `${assetUrl(proyecto, page, 'full')} 2200w`,
  ].join(', ');
}

export function seccionPath(proyecto: Proyecto): SeccionSlug {
  switch (proyecto.seccion_sitio) {
    case 'Colecciones':
      return 'colecciones';
    case TECNICO:
      return 'tecnico';
    default:
      return 'proceso';
  }
}

export function proyectoHref(proyecto: Proyecto): string {
  return `/${seccionPath(proyecto)}/${proyecto.id}`;
}

export function seccionListHref(seccion: SeccionSlug): string {
  return `/${seccion}`;
}
