import fs from 'node:fs';
const src = fs.readFileSync(process.argv[2], 'utf8').replace(/ as const;/g, ';').replace(/export const/g, 'const');
const f = new Function(src + '; return {MARK, MARK_PATHS};');
const {MARK, MARK_PATHS} = f();
const [tx, ty] = MARK.translate;
const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${MARK.cropViewBox}"><g transform="translate(${tx} ${ty})" fill="#d7ff3a"><path class="eb" d="${MARK_PATHS.echoBack}" fill-opacity="0.4"/><path class="em" d="${MARK_PATHS.echoMid}" fill-opacity="0.7"/><path class="solid" d="${MARK_PATHS.solid}"/></g></svg>`;
fs.writeFileSync('mark.svg', svg);
console.log('mark.svg', svg.length, MARK.cropViewBox);
