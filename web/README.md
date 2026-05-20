# Portfolio web — Priscila García

Sitio estático con **Astro 6**, **TypeScript** y **Tailwind CSS 4**. Lee el catálogo desde `../portfolio/catalog.json`.

## Requisitos

- Node.js ≥ 22.12
- [pnpm](https://pnpm.io)

### Builds nativos (pnpm)

Si `esbuild` o `sharp` no compilan:

```bash
pnpm approve-builds
# seleccionar esbuild y sharp
pnpm install
```

O en `package.json` ya está `pnpm.onlyBuiltDependencies`.

## Comandos

```bash
cd web
pnpm install
pnpm dev      # http://localhost:4321
pnpm build
pnpm preview
```

## Assets

- **Alta definición:** `pnpm run optimize-images` genera `public/portfolio-hq/` (WebP 720 / 1400 / 2200 px, calidad 92). Se ejecuta solo antes de `dev` y `build` si hace falta.
- **Legacy:** `public/portfolio` → `../portfolio/_assets` (PNG originales).
- **Hero:** `src/assets/hero-prototype.png` → WebP en build (calidad 92).

## Textos en español

Los textos de interfaz están en `src/lib/ui.ts` con escapes Unicode para evitar caracteres rotos (``) en Windows.

## Rutas

| Ruta | Contenido |
|------|-----------|
| `/` | Home + hero |
| `/colecciones` | Colecciones |
| `/colecciones/[slug]` | Detalle |
| `/proceso` | Investigación |
| `/proceso/[slug]` | Detalle |
| `/tecnico` | Fichas técnicas |
| `/tecnico/[slug]` | Detalle |
| `/sobre` | Bio y contacto |

## Deploy

`pnpm build` genera `dist/`. Subir a Vercel, Netlify o Cloudflare Pages.
