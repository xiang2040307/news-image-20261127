// News-image entry (Node 22, standard library only): copies the
// entry.png rendered by render.py beside this file to /output/entry.png
// and validates it first: PNG signature, size, dimensions, IHDR first
// and a CRC32 check of every chunk (a whole image, not a truncated one).
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync, chmodSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const dest = join(outDir, 'entry.png');

// CRC32 (IEEE) over a Buffer, table built once.
const CRC_TABLE = (() => {
  const t = new Int32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    t[n] = c;
  }
  return t;
})();
function crc32(buf) {
  let c = 0xffffffff;
  for (const b of buf) c = CRC_TABLE[(c ^ b) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}

const bytes = readFileSync(src);
if (bytes.length > 1048576) throw new Error(`entry.png too big: ${bytes.length} bytes`);
if (bytes[0] !== 0x89 || bytes[1] !== 0x50 || bytes[2] !== 0x4e || bytes[3] !== 0x47) {
  throw new Error('entry.png is not a PNG');
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) throw new Error(`image too large: ${width}x${height}`);
// Walk every chunk: IHDR must be first, each CRC must match, IEND must end it.
let off = 8;
let first = true;
let chunks = 0;
let sawIEND = false;
while (off + 8 <= bytes.length) {
  const len = bytes.readUInt32BE(off);
  const type = bytes.toString('ascii', off + 4, off + 8);
  if (first && type !== 'IHDR') throw new Error(`first chunk is ${type}, not IHDR`);
  first = false;
  const dataEnd = off + 8 + len;
  if (dataEnd + 4 > bytes.length) throw new Error(`chunk ${type} overruns file`);
  const stored = bytes.readUInt32BE(dataEnd);
  const computed = crc32(bytes.subarray(off + 4, dataEnd));
  if (stored !== computed) throw new Error(`chunk ${type} CRC mismatch`);
  chunks++;
  off = dataEnd + 4;
  if (type === 'IEND') { sawIEND = true; break; }
}
if (!sawIEND) throw new Error('no IEND chunk: truncated PNG');
if (off !== bytes.length) throw new Error('trailing bytes after IEND');
console.log(`entry.png OK: ${width}x${height}, ${bytes.length} bytes, ${chunks} chunks, all CRCs valid`);
copyFileSync(src, dest);
chmodSync(dest, 0o644);
console.log(`copied to ${dest}, mode ${statSync(dest).mode.toString(8)}`);
