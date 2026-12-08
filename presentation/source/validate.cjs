const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const JSZip = require('jszip');
const { screenshots,pairs,showcase,category,essential } = require('./refinement.cjs');

const root = path.resolve(__dirname, '../..');

function xml(value) {
  return value.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
}

async function main() {
  const read = relative => fs.readFile(path.join(root, relative), 'utf8');
  const rows = (await read('presentation/source/slides.txt')).trim().split(/\r?\n/);
  const deck = await JSZip.loadAsync(await fs.readFile(path.join(root, 'presentation/output/Day_01_SupplyChain_IQ.pptx')), { checkCRC32: true });
  const files = Object.keys(deck.files);
  const part = name => {
    const file = deck.file(name);
    assert.ok(file, 'Missing ' + name);
    return file.async('string');
  };
  assert.equal(rows.length, 50);
  assert.equal(files.filter(name => /^ppt\/slides\/slide\d+\.xml$/.test(name)).length, 50);
  assert.equal(files.filter(name => /^ppt\/notesSlides\/notesSlide\d+\.xml$/.test(name)).length, 50);
  const metadata = await part('ppt/presentation.xml');
  const dimensions = metadata.match(/<p:sldSz[^>]*cx="(\d+)"[^>]*cy="(\d+)"/);
  assert.ok(dimensions);
  const [,width,height] = dimensions.map(Number);
  assert.equal(width * 9, height * 16);
  const order = [...metadata.matchAll(/<p:sldId\b[^>]*r:id="([^"]+)"/g)].map(match => match[1]);
  assert.equal(order.length, 50);
  const relationships = await part('ppt/_rels/presentation.xml.rels');
  const notesMd = await read('presentation/notes/PRESENTER_NOTES.md');
  const manifest = await read('documentation/VISUAL_ASSET_MANIFEST.md');
  const slideTexts = [];
  for (const [index, row] of rows.entries()) {
    const n = index + 1;
    const title = row.split('|')[0];
    const slide = await part('ppt/slides/slide' + n + '.xml');
    const note = await part('ppt/notesSlides/notesSlide' + n + '.xml');
    const relation = relationships.match(new RegExp('<Relationship\\b[^>]*Id="' + order[index] + '"[^>]*>'));
    assert.ok(relation?.[0].includes('slides/slide' + n + '.xml"'), 'Order on slide ' + n);
    assert.ok(slide.includes('<a:t>' + xml(title) + '</a:t>'), 'Title on slide ' + n);
    assert.ok(slide.includes('<a:t>' + String(n).padStart(2, '0') + ' / 50</a:t>'), 'Number on slide ' + n);
    assert.ok(slide.includes('<p:sp>'), 'Native slide ' + n);
    const captureCount=(n===47?showcase:pairs[n])?.length ?? (screenshots[n]?1:0);
    if (captureCount) assert.equal([...slide.matchAll(/Actual SupplyChain IQ/g)].length,captureCount,'Capture count on '+n);
    assert.ok(slide.includes('DAY 01 / ' + xml(category(n))), 'Category on slide ' + n);
    for (const tag of ['Main point', 'Discussion', 'Panel cue', 'Transition']) {
      assert.ok(note.includes(tag), 'Notes on slide ' + n);
    }
    for (const match of slide.matchAll(/<(?:a|p):xfrm\b[^>]*><a:off x="(-?\d+)" y="(-?\d+)"\/><a:ext cx="(\d+)" cy="(\d+)"\/>/g)) {
      const [,x,y,w,h] = match.map(Number);
      assert.ok(x >= 0 && y >= 0 && x + w <= width && y + h <= height, 'Bounds on slide ' + n);
    }
    assert.ok(notesMd.includes('## ' + n + '. ' + title + '\n'));
    assert.ok(manifest.includes('| ' + n + ' | ' + title + ' |'));
    slideTexts.push(slide + note);
  }
  assert.ok(deck.file('ppt/charts/chart1.xml'));
  assert.ok(files.some(name => /ppt\/embeddings\/.*\.xlsx$/.test(name)));
  for (const n of [23,24,26,27,41,42,44,45]) assert.ok(slideTexts[n - 1].includes('SYNTHETIC'));
  for (const [slide, terms] of [[24,['435','160','155','120']],[26,['SKU-001','SKU-003','435']],
                               [32,['6.61','9.16']],[33,['6 false alerts','75 holdout readings']], [41,['150','6.86']]]) {
    for (const term of terms) assert.ok(slideTexts[slide-1].includes(term), term);
  }
  assert.equal(new Set([...Object.values(screenshots).map(row=>row[0]),
    ...Object.values(pairs).flat().map(row=>row[0]), ...showcase.map(row=>row[0])]).size,11);
  for (const keyword of ['Executive dashboard', 'demand forecasting', 'inventory intelligence',
    'Reorder recommendations and approval automation', 'warehouse intelligence', 'delivery route optimisation',
    'Predictive maintenance', 'supplier performance', 'logistics visibility', 'AI operations assistant',
    'scikit-learn', 'OR-Tools', 'Ollama', 'n8n']) {
    assert.ok(slideTexts.slice(34,47).some(value=>value.toLowerCase().includes(keyword.toLowerCase())), keyword);
  }
  const schedule = await read('documentation/PRESENTATION_SEQUENCE.md');
  const scheduleRows = [...schedule.matchAll(/^\| (\d{2}):(\d{2})–(\d{2}):(\d{2}) \| ([\d, ]+) \|/gm)];
  assert.equal(scheduleRows.length, 5);
  let end = 0;
  const selected = new Set();
  for (const [,startMin,startSec,endMin,endSec,selection] of scheduleRows) {
    assert.equal(Number(startMin) * 60 + Number(startSec), end);
    end = Number(endMin) * 60 + Number(endSec);
    for (const slide of selection.split(',').map(Number)) {
      assert.ok(slide >= 1 && slide <= 50 && !selected.has(slide));
      selected.add(slide);
    }
  }
  assert.equal(end, 5 * 60);
  assert.deepEqual([...selected],[...essential]);
  console.log('Passed: 50 ordered widescreen slides, native editable elements, bounds, 50 note sections and manifest rows, native chart, eleven actual app captures, evidence labels, and a five-slide/five-minute schedule.');
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
