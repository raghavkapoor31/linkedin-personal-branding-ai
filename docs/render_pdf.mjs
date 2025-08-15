import { fileURLToPath, pathToFileURL } from 'url';
import path from 'path';
import fs from 'fs';
import puppeteer from 'puppeteer';

const delay = (ms) => new Promise((res) => setTimeout(res, ms));

async function main() {
  const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)));
  const inputHtml = path.join(root, 'LPB_Steps.html');
  const outputPdf = path.join(root, 'LPB_Steps.pdf');

  if (!fs.existsSync(inputHtml)) {
    console.error('Input HTML not found:', inputHtml);
    process.exit(1);
  }

  const browser = await puppeteer.launch({ headless: true });
  const page = await browser.newPage();

  const url = pathToFileURL(inputHtml).toString();
  await page.goto(url, { waitUntil: 'load' });

  // Small delay to ensure local images/files render
  await delay(600);

  await page.pdf({
    path: outputPdf,
    format: 'A4',
    printBackground: true,
    margin: { top: '15mm', bottom: '15mm', left: '12mm', right: '12mm' },
  });

  await browser.close();
  console.log('PDF written:', outputPdf);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
