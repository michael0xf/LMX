// The site returns UTF-16 offsets. Emit one ASCII role per source code point.
import {highlightSource} from "../../../../lmx-dev/js-parser/highlight.mjs";
import fs from "node:fs";
const text = fs.readFileSync(0, "utf8");
const roles = {plain:" ", name:"n", head:"h", number:"m", door:"d", signature:"g",
               call:"f", operator:"o", punctuation:"p", string:"s", comment:"c"};
const ink = highlightSource(text).map(({start, end, kind}) =>
    roles[kind].repeat([...text.slice(start, end)].length));
process.stdout.write(ink.join(""));
