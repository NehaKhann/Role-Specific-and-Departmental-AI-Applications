// Optional local export with an existing @oai/artifact-tool runtime on NODE_PATH.
const fs = require('node:fs/promises');
const path = require('node:path');
const { pathToFileURL } = require('node:url');

const root = path.resolve(__dirname, '..');

async function save(destination, blob) {
  await fs.writeFile(destination, Buffer.from(await blob.arrayBuffer()));
}

async function main() {
  const moduleEntry = require.resolve('@oai/artifact-tool');
  const { FileBlob, PresentationFile } = await import(pathToFileURL(moduleEntry).href);
  const output = path.join(root, 'output', 'Day_01_SupplyChain_IQ');
  const deck = await PresentationFile.importPptx(await FileBlob.load(output + '.pptx'));
  const previews = path.join(root, 'previews');
  await fs.mkdir(previews, { recursive: true });
  for (const [index, slide] of deck.slides.items.entries()) {
    await save(path.join(previews, 'slide-' + (index + 1) + '.png'),
      await deck.export({ slide, format: 'png', scale: 1 }));
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
