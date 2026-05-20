import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import sharp from 'sharp';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const SRC = path.resolve(__dirname, '../../portfolio/_assets');
const OUT = path.resolve(__dirname, '../public/portfolio-hq');

const SIZES = [
  { suffix: '-sm', width: 720 },
  { suffix: '-md', width: 1400 },
  { suffix: '', width: 2200 },
];

async function optimizeFile(inputPath, outDir, baseName) {
  for (const { suffix, width } of SIZES) {
    const outPath = path.join(outDir, `${baseName}${suffix}.webp`);
    await sharp(inputPath)
      .rotate()
      .resize({ width, withoutEnlargement: true })
      .webp({ quality: 92, effort: 4 })
      .toFile(outPath);
  }
}

async function main() {
  if (!fs.existsSync(SRC)) {
    console.error('No existe:', SRC);
    process.exit(1);
  }
  if (fs.existsSync(OUT)) {
    const srcMtime = fs.statSync(SRC).mtimeMs;
    const outMtime = fs.statSync(OUT).mtimeMs;
    if (outMtime >= srcMtime) {
      console.log('portfolio-hq/ al dia, omitiendo optimizacion.');
      return;
    }
  }
  fs.mkdirSync(OUT, { recursive: true });
  const slugs = fs.readdirSync(SRC, { withFileTypes: true }).filter((d) => d.isDirectory());
  let count = 0;
  for (const dir of slugs) {
    const inFolder = path.join(SRC, dir.name);
    const outFolder = path.join(OUT, dir.name);
    fs.mkdirSync(outFolder, { recursive: true });
    const pages = fs
      .readdirSync(inFolder)
      .filter((f) => /^page-\d+\.png$/i.test(f));
    for (const file of pages) {
      const base = file.replace(/\.png$/i, '');
      await optimizeFile(path.join(inFolder, file), outFolder, base);
      count += 1;
      if (count % 10 === 0) console.log(`  ${count} imagenes...`);
    }
  }
  console.log(`Listo: ${count} paginas optimizadas en portfolio-hq/`);
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
