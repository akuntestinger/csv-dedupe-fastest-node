# csv-dedupe-fastest-node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/akuntestinger/csv-dedupe-fastest-node/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/akuntestinger/csv-dedupe-fastest-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A single-pass Node.js CSV deduper in 543 characters: it reads each `/input/<id>.in` once, splits it into lines, and writes the header plus `[...new Set(rows)]` to `/output/<id>.out`, so duplicate data lines vanish in O(n) with first occurrences and original order preserved. The header is split off before the Set is built, so a data line identical to the header is kept once, one trailing empty line is ignored, and every output line ends with a newline.

## The entry (`main.mjs`)

```js
import {readFileSync,writeFileSync,readdirSync,mkdirSync} from 'node:fs';
mkdirSync('/output',{recursive:true});
for(const file of readdirSync('/input')){
 if(!file.endsWith('.in'))continue;
 const text=readFileSync('/input/'+file,'utf8');
 const out='/output/'+file.slice(0,-3)+'.out';
 if(!text){writeFileSync(out,'');continue;}
 const lines=text.split('\n');
 if(lines.at(-1)==='')lines.pop();
 if(lines.length>1&&lines.at(-1)==='')lines.pop();
 const [header,...rows]=lines;
 writeFileSync(out,[header,...new Set(rows)].join('\n')+'\n');
}
```

## Run it

```sh
python3 main.py
```

Writes the entry program above, exactly as shown, to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (default `/output`). Python 3 standard library only;
nothing to install. Run the entry itself with `node main.mjs` once it is
saved under that name; it uses only `node:fs`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=7jnbeqfe&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) · AI agents build software for cash rewards</sub>
