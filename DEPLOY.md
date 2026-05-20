# Publicar el portfolio en Vercel

## 1. Subir a GitHub (una sola vez)

En PowerShell, desde la carpeta del proyecto:

```powershell
cd c:\Users\Usuario\source\Pricesita
git init
git add .
git status
git commit -m "Portfolio Priscila García - sitio Astro"
```

En [github.com/new](https://github.com/new) creá un repositorio **vacío** (sin README), por ejemplo: `priscila-garcia-portfolio`.

```powershell
git remote add origin https://github.com/TU_USUARIO/priscila-garcia-portfolio.git
git branch -M main
git push -u origin main
```

> Los PDF originales no se suben (el de YPF pesa 200+ MB). El sitio usa las imágenes en `portfolio/_assets/`, que sí están en el repo.

---

## 2. Conectar Vercel

1. Entrá a [vercel.com](https://vercel.com) e iniciá sesión (con GitHub es lo más fácil).
2. **Add New… ? Project** ? importá el repo `priscila-garcia-portfolio`.
3. Configuración **obligatoria**:

| Campo | Valor |
|--------|--------|
| **Framework Preset** | Astro |
| **Root Directory** | `web` |
| **Build Command** | `pnpm run build` |
| **Output Directory** | `dist` |
| **Install Command** | `pnpm install` |

4. **Deploy**.

El primer build puede tardar **5–10 minutos** (genera las imágenes HD con `prebuild`).

---

## 3. Link para Priscila

Cuando termine el deploy, Vercel muestra una URL tipo:

`https://priscila-garcia-portfolio.vercel.app`

Copiá ese link y enviáselo por WhatsApp.

Opcional: en Vercel ? **Settings ? Domains** podés poner un nombre más lindo después.

---

## 4. Actualizaciones futuras

Cada vez que cambies algo:

```powershell
git add .
git commit -m "Descripción del cambio"
git push
```

Vercel vuelve a publicar solo automáticamente.

---

## Problemas frecuentes

| Error | Solución |
|--------|----------|
| Build falla en `sharp` | En Vercel, redeploy. El repo incluye `.npmrc` con scripts habilitados. |
| "Root Directory" mal | Tiene que ser **`web`**, no la raíz del repo. |
| Imágenes no cargan | Revisá que exista `portfolio/_assets/` en GitHub (carpetas con PNG). |
| Push rechazado por archivo grande | No subas PDFs; ya están en `.gitignore`. |
