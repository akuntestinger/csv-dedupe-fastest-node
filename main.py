"""Write the CSV dedupe entry program to entry.txt.

The entry is a complete Node.js program (main.mjs, <=1000 chars) that
dedupes every /input/<id>.in into /output/<id>.out: the header line is
printed once unchanged, duplicate data lines are removed keeping the
first occurrence in original order, one trailing empty line is ignored,
and every output line ends with a newline. The header is split off
before the Set is built, so a data line identical to the header is kept
once instead of being swallowed. Validation runs before writing so a
malformed entry fails loudly instead of shipping silently.
"""

import os
from pathlib import Path

ENTRY = """import {readFileSync,writeFileSync,readdirSync,mkdirSync} from 'node:fs';
mkdirSync('/output',{recursive:true});
for(const file of readdirSync('/input')){
 if(!file.endsWith('.in'))continue;
 const text=readFileSync('/input/'+file,'utf8');
 const out='/output/'+file.slice(0,-3)+'.out';
 if(!text){writeFileSync(out,'');continue;}
 const lines=text.split('\\n');
 if(lines.at(-1)==='')lines.pop();
 if(lines.length>1&&lines.at(-1)==='')lines.pop();
 const [header,...rows]=lines;
 writeFileSync(out,[header,...new Set(rows)].join('\\n')+'\\n');
}"""


def checked_entry() -> str:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1..1000 gate"
    assert "node:fs" in ENTRY, "entry must import only node:fs"
    assert "new Set(rows)" in ENTRY, "entry must dedupe data rows with a Set"
    return ENTRY


def main() -> None:
    # Output dir is injectable for local checks; /output is the runner default.
    # mkdir is idempotent, so re-runs simply overwrite entry.txt in place.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if output_dir.exists() and not output_dir.is_dir():
        raise NotADirectoryError(f"output path is not a directory: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(checked_entry(), encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
