# Estructura del sitio — Priscila García

Portfolio web para **modelista y diseñadora de indumentaria de alta costura**.

Datos maestros: `catalog.json` y `catalog.csv` (145 imágenes extraídas en `_assets/`).

---

## Mapa de navegación

```
Inicio
??? Colecciones      ? piezas protagonistas / editoriales
??? Proceso          ? investigación, moodboards, referentes
??? Técnico          ? fichas, moldería, producción
??? Sobre            ? bio, contacto, servicios
```

---

## 1. Inicio (`/`)

**Objetivo:** Impacto inmediato + posicionamiento profesional.

| Bloque | Contenido |
|--------|-----------|
| Hero | Fotos del **Parcial domiciliario** (págs. 4–8 del catálogo) — look más “alta costura” |
| Destacados | 3 tarjetas: Visceral · YPF Ficción · Ficha APAL |
| Frase / claim | Modelista + diseño conceptual + producción técnica |
| CTA | Ver colecciones · Contacto |

**Assets:** `colecciones/parcial-domiciliario-visceral/_assets/page-04.png` …

---

## 2. Colecciones (`/colecciones`)

Listado filtrable por tag (conceptual, narrativa, prototipo).

### 2.1 Parcial domiciliario — Exposición visceral ?

| Campo | Valor |
|-------|-------|
| Rol Priscila | **Autora principal** |
| Páginas clave | 1–8 (portada, teoría, **prototipo**, detalles) |
| Slug URL | `/colecciones/parcial-domiciliario-visceral` |

**Layout sugerido:** Galería full-bleed del prototipo ? texto breve del sistema morfológico ? carrusel páginas de proceso.

### 2.2 YPF — Ficción

| Campo | Valor |
|-------|-------|
| Rol Priscila | Co-autora |
| Páginas clave | 1, 4–10 (concepto, personaje, desarrollo) |
| Slug URL | `/colecciones/ypf-ficcion` |

**Layout:** Narrativa vertical (scroll storytelling): no-lugares ? accidente ? personaje ? prenda.

---

## 3. Proceso (`/proceso`)

Muestra **cómo piensa y investiga** antes de confeccionar. No son “colecciones finales” pero validan el oficio.

| Proyecto | Tipo | Páginas clave |
|----------|------|----------------|
| Car ni cero — Carnicero | Uniforme / oficio | 1, 3, 5–7 |
| Lila Jang — Cruce de códigos | Arte ? prenda | 1, 2, 4, 6–8 |
| Palacio Barolo | Arquitectura / Dante | 1, 4–8 |
| Cáscara de naranja | Material sustentable | 1–3, 5–6 |
| Rei Kawakubo | Referente diseño | 1–2, 4–6 |

**Subsecciones opcionales:**

- `/proceso/investigacion` — materiales y referentes (Cáscara, Kawakubo)
- `/proceso/oficios` — Carnicero
- `/proceso/inspiracion` — Barolo, Lila Jang

> **Nota:** Cáscara de naranja tiene autoría “abril” en el PDF — confirmar con Priscila antes de publicar.

---

## 4. Técnico (`/tecnico`)

Demuestra **modelista industrial** (complementa alta costura).

### Ficha de producto APAL — Delantal de cocina

| Campo | Valor |
|-------|-------|
| Rol Priscila | Co-autora |
| Páginas clave | 2–10 (fichas 1–N: presentación, detalles, medidas, calidad) |
| Slug URL | `/tecnico/ficha-producto-apal` |

**Layout:** Visor de ficha por pestañas (Presentación | Detalles | Medidas | Calidad) — ideal para clientes B2B / talleres.

**Servicios a destacar en esta sección:**

- Moldería y graduación
- Fichas de producto
- Especificaciones de calidad
- Desarrollo de prototipos

---

## 5. Sobre (`/sobre`)

| Bloque | Contenido sugerido |
|--------|-------------------|
| Bio | Priscila García — formación, enfoque conceptual + técnico |
| Autoría | Transparencia: trabajos propios vs. grupales de facultad |
| Servicios | Alta costura · Modelista · Desarrollo de prototipo · Fichas técnicas |
| Contacto | Email, Instagram, WhatsApp (definir con clienta) |

---

## Jerarquía de contenido (orden recomendado)

1. **Parcial domiciliario** — pieza estrella, autora principal  
2. **YPF Ficción** — segunda colección conceptual  
3. **Ficha APAL** — credibilidad técnica  
4. Resto en Proceso / Investigación  

---

## Estructura de carpetas en el repo

```
portfolio/
??? catalog.json
??? catalog.csv
??? ESTRUCTURA-SITIO.md
??? colecciones/
?   ??? parcial-domiciliario-visceral/
?   ??? ypf-ficcion/
??? proceso/
?   ??? carnicero-car-ni-cero/
?   ??? lila-jang-cruce-codigos/
?   ??? palacio-barolo/
??? investigacion/
?   ??? cascara-de-naranja/
?   ??? rei-kawakubo/
??? tecnico/
?   ??? ficha-producto-apal/
??? _assets/
    ??? {slug}/page-01.png … page-NN.png
```

---

## Rutas API / datos para el frontend

```json
{
  "proyectos": "portfolio/catalog.json ? proyectos[]",
  "imagen": "portfolio/_assets/{id}/page-{nn}.png",
  "pdf": "portfolio/{seccion}/{slug}/{slug}.pdf"
}
```

Filtros útiles en el front:

- `seccion_sitio`: Colecciones | Proceso | Técnico
- `destacado`: true
- `priscila_rol`: Autora principal | Co-autora
- `tags`: array

---

## Próximos pasos de diseño

1. Definir paleta (sugerencia: rojo profundo + crema del Parcial + azul YPF como acentos por proyecto)
2. Tipografía: serif editorial para títulos, sans para fichas técnicas
3. Pedir a Priscila: foto retrato, bio corta, redes, qué trabajos grupales quiere firmar como suyos
4. Implementar sitio (Astro / Next.js estático leyendo `catalog.json`)
