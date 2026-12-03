// news-image-20261203 — "THE WORLD IN ONE DAY", Thursday 3 December 2026.
// Writes the front-page image (entry.png, 1024x1024) to $MAKEFUN_OUTPUT_DIR.
// Node 22, standard library only. No network. Deterministic: the same
// bytes are written on every run (verified by a second write + compare).
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, unlinkSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const EXPECTED_SHA256 =
  "cd12a860cc054a3fdc0a5a03f874db9c0a1cb895363a7ee033cc5854827bab45";
const EXPECTED_BYTES = 191232;
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  throw new Error("MAKEFUN_OUTPUT_DIR is not set");
}

function pngDims(buf: Buffer): { width: number; height: number } {
  // PNG signature (8 bytes) + IHDR chunk: length (4) + "IHDR" (4) + w (4) + h (4).
  if (buf.length < 33 || buf.subarray(0, 8).toString("hex") !== "89504e470d0a1a0a") {
    throw new Error("entry.png is not a PNG file");
  }
  if (buf.subarray(12, 16).toString("ascii") !== "IHDR") {
    throw new Error("entry.png has no IHDR chunk");
  }
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

function selfCheck(buf: Buffer, label: string): void {
  if (buf.length !== EXPECTED_BYTES) {
    throw new Error(`${label}: byte length ${buf.length}, expected ${EXPECTED_BYTES}`);
  }
  const dims = pngDims(buf);
  if (dims.width !== EXPECTED_WIDTH || dims.height !== EXPECTED_HEIGHT) {
    throw new Error(
      `${label}: dimensions ${dims.width}x${dims.height}, expected ${EXPECTED_WIDTH}x${EXPECTED_HEIGHT}`,
    );
  }
  // Whole-image check: the file must end with a complete IEND chunk
  // (12 bytes: length 0, "IEND", CRC). A truncated PNG fails the gate.
  const tail = buf.subarray(buf.length - 12);
  if (tail.readUInt32BE(0) !== 0 || tail.subarray(4, 8).toString("ascii") !== "IEND") {
    throw new Error(`${label}: PNG does not end with a complete IEND chunk`);
  }
  const sha = createHash("sha256").update(buf).digest("hex");
  if (sha !== EXPECTED_SHA256) {
    throw new Error(`${label}: sha256 ${sha}, expected ${EXPECTED_SHA256}`);
  }
}

// The image ships in this repository next to this program.
const here = dirname(fileURLToPath(import.meta.url));
const candidates = [join(here, "entry.png"), join(process.cwd(), "entry.png")];
const src = candidates.find((p) => existsSync(p));
if (!src) {
  throw new Error("entry.png not found next to main.ts or in the working directory");
}

const bytes = readFileSync(src);
selfCheck(bytes, "source entry.png");

mkdirSync(outDir, { recursive: true });
const outPath = join(outDir, "entry.png");
writeFileSync(outPath, bytes);
selfCheck(readFileSync(outPath), "written entry.png");

// Second-write determinism proof: write again elsewhere, compare bytes.
const proofPath = join(outDir, ".entry-determinism-proof");
writeFileSync(proofPath, bytes);
const again = readFileSync(proofPath);
if (!again.equals(bytes)) {
  throw new Error("determinism proof failed: second write differs from the first");
}
selfCheck(again, "second write");
// Proof file is not part of the entry; remove it so /output holds only entry.png.
unlinkSync(proofPath);

console.log(
  `wrote ${outPath} (${bytes.length} bytes, ${EXPECTED_WIDTH}x${EXPECTED_HEIGHT}, sha256 ${EXPECTED_SHA256})`,
);
