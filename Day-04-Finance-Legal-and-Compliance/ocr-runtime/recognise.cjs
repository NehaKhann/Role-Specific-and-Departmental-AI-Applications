const { createWorker } = require("tesseract.js");
const { dirname, join, resolve } = require("node:path");
const { tmpdir } = require("node:os");
const { access, mkdtemp, rm } = require("node:fs/promises");

async function main() {
  const input = resolve(process.argv[2]);
  const language = join(dirname(require.resolve("@tesseract.js-data/eng")), "4.0.0");
  const core = dirname(require.resolve("tesseract.js-core/package.json"));
  await access(join(language, "eng.traineddata.gz"));
  const cache = await mkdtemp(join(tmpdir(), "finguard-tess-"));
  let worker;
  try {
    worker = await createWorker("eng", 1, { langPath: language, corePath: core, cachePath: cache, cacheMethod: "none" });
    const { data } = await worker.recognize(input);
    process.stdout.write(data.text);
  } finally {
    if (worker) await worker.terminate();
    await rm(cache, { recursive: true, force: true });
  }
}

main().catch((error) => {
  process.stderr.write(error.message + "\n");
  process.exitCode = 1;
});
