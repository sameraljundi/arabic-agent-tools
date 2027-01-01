// The hash-routed preview shell uses root paths; make them relative so it runs from any folder.
import { readFileSync, writeFileSync } from 'node:fs';
const f = new URL('../build-preview/index.html', import.meta.url);
writeFileSync(f, readFileSync(f, 'utf8').replaceAll('"/app/', '"./app/'));
console.log('relativized build-preview/index.html');
