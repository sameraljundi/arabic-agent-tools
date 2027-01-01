// Writes static/notebooks/<id>.ipynb for every entry with a quickstart.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { notebook } from '../src/lib/notebook.ts';

const data = JSON.parse(readFileSync(new URL('../src/lib/data/catalogue.json', import.meta.url), 'utf8'));
const out = new URL('../static/notebooks/', import.meta.url);
mkdirSync(out, { recursive: true });
let n = 0;
for (const e of data.entries) {
	const nb = notebook(e);
	if (!nb) continue;
	writeFileSync(new URL(`${e.id}.ipynb`, out), JSON.stringify(nb, null, 1));
	n++;
}
console.log(`wrote ${n} notebooks`);
