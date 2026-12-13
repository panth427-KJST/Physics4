// รับ JSON {key: latex} ทาง stdin  คืน {"d:key": svg-display, "i:key": svg-inline}
import {mathjax} from 'mathjax-full/js/mathjax.js';
import {TeX} from 'mathjax-full/js/input/tex.js';
import {SVG} from 'mathjax-full/js/output/svg.js';
import {liteAdaptor} from 'mathjax-full/js/adaptors/liteAdaptor.js';
import {RegisterHTMLHandler} from 'mathjax-full/js/handlers/html.js';
import {AllPackages} from 'mathjax-full/js/input/tex/AllPackages.js';
import fs from 'fs';
const adaptor = liteAdaptor(); RegisterHTMLHandler(adaptor);
const doc = mathjax.document('', {InputJax: new TeX({packages: AllPackages}), OutputJax: new SVG({fontCache: 'local'})});
const eqs = JSON.parse(fs.readFileSync(0, 'utf8')); const out = {};
for (const [k, v] of Object.entries(eqs)) {
  out['d:' + k] = adaptor.outerHTML(doc.convert(v, {display: true}));
  out['i:' + k] = adaptor.outerHTML(doc.convert(v, {display: false}));
}
process.stdout.write(JSON.stringify(out));
