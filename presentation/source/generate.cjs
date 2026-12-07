const fs = require('node:fs');
const path = require('node:path');
const pptxgen = require('pptxgenjs');

const root = path.resolve(__dirname, '../..');
const sections = [
  [1, 'Understanding the Supply Chain'],
  [8, 'Understanding AI Technologies'],
  [14, 'Demand Forecasting and Inventory Intelligence'],
  [24, 'Warehouse and Logistics Intelligence'],
  [32, 'Predictive Maintenance and Operational Efficiency'],
  [38, 'Solution Architecture and Engineering'],
  [45, 'Practical Demonstration and Business Value']
];
const sources = {
  12: 'n8n Wait node | https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/',
  14: 'SAP Integrated Business Planning | https://www.sap.com/products/scm/integrated-business-planning.html',
  18: 'scikit-learn lagged features example | https://scikit-learn.org/1.8/auto_examples/applications/plot_time_series_lagged_features.html',
  20: 'Oracle Fusion Cloud Supply Chain Planning | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faips/scp-about-oracle-fusion-cloud-supply-chain-planning.html',
  24: 'Blue Yonder Warehouse Management | https://blueyonder.com/solutions/warehouse-management/warehouse-management-operations',
  28: 'Google OR-Tools vehicle routing | https://developers.google.com/optimization/routing',
  30: 'project44 | https://www.project44.com/',
  33: 'IBM Maximo predictive maintenance data | https://www.ibm.com/docs/en/ma-pmis?topic=analyzing-predictive-maintenance-data',
  43: 'Ollama Qwen2.5 tags and sizes | https://ollama.com/library/qwen2.5/tags'
};
const slides = fs.readFileSync(path.join(__dirname, 'slides.txt'), 'utf8').trim().split(/\r?\n/)
  .map((line, index) => {
    const [title, takeaway, exhibit, layout, talk, question] = line.split('|');
    if (!question || !talk) throw new Error('Incomplete slide ' + (index + 1));
    return { n: index + 1, title, takeaway, entries: exhibit.split('~'), layout, talk, question };
  });

const deck = new pptxgen();
deck.layout = 'LAYOUT_WIDE';
deck.title = 'Supply Chain, Warehouse & Logistics — Applying AI to Transform Operations';
deck.subject = 'Role-Specific & Departmental AI Applications / Day 1';
deck.author = 'SupplyChain IQ';
deck.lang = 'en-GB';
const colour = {
  graphite: '191D20', charcoal: '303638', ivory: 'F5F0E6', copper: 'B77950',
  lime: 'C3DD78', faint: 'DDD5C8', muted: '514D46', pale: 'BDBEB4', bronze: '854C2C'
};
const font = { display: 'Georgia', body: 'Arial' };
const S = deck.ShapeType;

function rect(slide, x, y, w, h, fill) {
  slide.addShape(S.rect, { x, y, w, h, line: { transparency: 100 }, fill: { color: fill } });
}

function rule(slide, x, y, w, h, stroke) {
  slide.addShape(S.line, { x, y, w, h, line: { color: stroke, width: 0.7 } });
}

function text(slide, value, x, y, w, h, options = {}) {
  slide.addText(value, {
    x, y, w, h, margin: 0, valign: 'mid', fontFace: font.body,
    fontSize: 18, color: colour.graphite, breakLine: false, ...options
  });
}

function section(n) {
  return sections.findLast(([first]) => first <= n);
}

function frame(slide, item, dark) {
  const { n, title, takeaway } = item;
  const [, sectionName] = section(n);
  const ink = dark ? colour.ivory : colour.graphite;
  const accent = dark ? colour.lime : colour.bronze;
  slide.background = { color: dark ? colour.graphite : colour.ivory };
  rect(slide, 0.73, 0.43, 0.27, 0.06, accent);
  text(slide, sectionName.toUpperCase(), 1.13, 0.33, 11.4, 0.24,
    { color: accent, fontSize: 10, bold: true, charSpacing: 1.7 });
  const stroke = dark ? colour.charcoal : colour.faint;
  rule(slide, 0.73, 6.89, 11.87, 0, stroke);
  const status = [19, 22, 29, 46].includes(n) ? 'SYNTHETIC EXAMPLE' : 'DAY 01  /  SUPPLYCHAIN IQ';
  text(slide, status, 0.73, 7.01, 6.5, 0.21, { color: accent, fontSize: 10, bold: true, charSpacing: 1.4 });
  text(slide, String(n).padStart(2, '0') + ' / 50', 11.6, 7.01, 1, 0.21,
    { color: ink, fontSize: 10, align: 'right', bold: true });
  if (item.layout === 'cover') return;
  text(slide, title, 0.73, 0.76, 11.87, 1.04, {
    fontFace: font.display, fontSize: title.length > 57 ? 33 : 39, color: ink, objectName: 'Title'
  });
  text(slide, takeaway, 0.75, 1.97, 11.7, 0.67, {
    fontSize: 20, color: dark ? colour.pale : colour.muted, objectName: 'Subtitle'
  });
}

function cover(slide, item) {
  // Editable warehouse-bay geometry with a separate title area.
  rect(slide, 8.2, 0.82, 4.4, 5.83, colour.charcoal);
  for (let column = 0; column < 4; column++) {
    const x = 8.54 + column * 0.94;
    rect(slide, x, 1.26, 0.053, 4.83, colour.copper);
    for (let level = 0; level < 5; level++) {
      const y = 1.53 + level * 0.87;
      rule(slide, x, y + 0.47, 0.86, 0, colour.pale);
      const fill = (column * 3 + level) % 6 === 0 ? colour.lime : colour.graphite;
      rect(slide, x + 0.12, y, 0.62, 0.37, fill);
    }
  }
  text(slide, item.title, 0.73, 1.03, 7.05, 2.61, {
    fontFace: font.display, fontSize: item.n === 1 ? 49 : 44, color: colour.ivory, objectName: 'Title'
  });
  text(slide, item.takeaway, 0.77, 3.85, 6.8, 0.94, {
    fontSize: 21, color: colour.pale, objectName: 'Subtitle'
  });
  text(slide, item.entries.join('  /  '), 0.77, 5.1, 6.85, 1.04, {
    fontSize: 18, color: colour.lime, bold: true
  });
}

function matrix(slide, item, dark) {
  const accent = dark ? colour.lime : colour.bronze;
  const ink = dark ? colour.ivory : colour.graphite;
  const stroke = dark ? colour.charcoal : colour.faint;
  const height = Math.min(1.12, 3.7 / item.entries.length);
  item.entries.forEach((entry, index) => {
    const [label, detail] = entry.split('=');
    const y = 2.88 + index * height;
    rule(slide, 0.76, y, 11.82, 0, stroke);
    text(slide, label, 0.78, y + 0.08, 3.28, height - 0.17,
      { color: accent, fontSize: 19, bold: true });
    text(slide, detail, 4.25, y + 0.08, 8.24, height - 0.17, { color: ink, fontSize: 19 });
  });
}

function flow(slide, item, dark) {
  const panel = dark ? colour.charcoal : 'EAE3D8';
  const ink = dark ? colour.ivory : colour.graphite;
  const width = (11.84 - (item.entries.length - 1) * 0.34) / item.entries.length;
  item.entries.forEach((entry, index) => {
    const x = 0.76 + index * (width + 0.34);
    const y = 3.22 + index * 0.29;
    if (index < item.entries.length - 1) {
      slide.addShape(S.line, { x: x + width, y: y + 0.82, w: 0.34, h: 0.29,
        line: { color: colour.copper, width: 2, endArrowType: 'triangle' } });
    }
    rect(slide, x, y, width, 1.64, panel);
    rect(slide, x, y, width, 0.055, index === item.entries.length - 1 ? colour.lime : colour.copper);
    text(slide, entry, x + 0.14, y + 0.18, width - 0.28, 1.23, { color: ink, fontSize: 19, bold: true });
  });
}

const metricDetails = {
  22: ['units/day estimated', ['210 units forecast over 12 days', '8-day lead time × 17.5 = 140 units', '140 lead-time demand + 60 safety stock = 200-unit trigger', '12-day order-up-to target = 270 units']],
  29: ['worked route distance', ['Baseline: depot → A → B → C → depot', 'Candidate: depot → B → A → C → depot', 'Same 9 crates, 10-crate van and delivery windows', 'Illustrative matrix arithmetic; solver run planned']],
  46: ['proposed reorder', ['120 units in stock; no inbound stock or backorders', '200-unit reorder point; 270-unit order-up-to target', '120 ÷ 17.5 ≈ 6.9 days of coverage', '8-day lead time; review the pre-receipt gap']]
};

function metric(slide, item) {
  const [label, facts] = metricDetails[item.n];
  rect(slide, 0.76, 3.02, 5.15, 3.42, colour.graphite);
  text(slide, item.entries[0], 1.00, 3.6, 4.65, 1.17, {
    fontFace: font.display, color: colour.lime, fontSize: item.n === 29 ? 44 : 56
  });
  text(slide, label, 1.02, 4.96, 4.59, 0.56, { color: colour.ivory, fontSize: 19 });
  facts.forEach((fact, index) => {
    const y = 3.04 + index * 0.83;
    rule(slide, 6.24, y, 6.33, 0, colour.faint);
    text(slide, fact, 6.24, y + 0.10, 6.33, 0.62, { fontSize: 17 });
  });
}

function chart(slide, item) {
  const values = item.entries.map((row, index) => ['Origin ' + (index + 1), ...row.split(',').slice(1).map(Number)]);
  const series = ['Actual', 'Moving average', 'ML illustration'].map((name, index) => ({
    name, labels: values.map(row => row[0]), values: values.map(row => row[index + 1])
  }));
  slide.addChart(deck.ChartType.bar, series, {
    x: 0.73, y: 2.86, w: 8.05, h: 3.81, barDir: 'col', barGrouping: 'clustered',
    showLegend: true, legendPos: 'b', legendFontFace: font.body, legendFontSize: 11,
    chartColors: [colour.graphite, colour.copper, '758D3D'],
    catAxisLabelFontSize: 12, valAxisLabelFontSize: 11, valAxisMinVal: 0, valAxisMaxVal: 250,
    valAxisMajorUnit: 50, showValAxisTitle: true, valAxisTitle: '12-day demand (units)',
    valAxisTitleFontSize: 11, valGridLine: { color: colour.faint, size: 0.7 }
  });
  rect(slide, 9.05, 3.05, 3.55, 3.34, colour.graphite);
  text(slide, '10 vs 8', 9.32, 3.33, 2.96, 0.81,
    { fontFace: font.display, color: colour.lime, fontSize: 39 });
  text(slide, 'MAE in units\nBaseline vs ML illustration', 9.32, 4.19, 2.99, 0.83,
    { color: colour.ivory, fontSize: 17 });
  text(slide, 'Hand-authored values.\nNo fitted model results.', 9.32, 5.26, 2.99, 0.67,
    { color: colour.pale, fontSize: 14 });
}

function architecture(slide, item) {
  const rows = [[0.78, 3.04], [6.9, 3.04], [6.9, 5.00], [0.78, 5.00]];
  [[6.17, 3.7, 0.73, 0], [9.68, 4.36, 0, 0.64], [6.17, 5.67, 0.36, 0]].forEach(([x,y,w,h]) => {
    slide.addShape(S.line, { x, y, w, h, line: { color: colour.copper, width: 2, endArrowType: 'triangle', beginArrowType: 'triangle' } });
  });
  rule(slide, 6.53, 3.7, 0, 1.97, colour.copper);
  item.entries.forEach((entry, index) => {
    const [label, detail] = entry.split('=');
    const [x, y] = rows[index];
    rect(slide, x, y, 5.39, 1.32, index === 1 ? colour.graphite : 'EAE3D8');
    text(slide, label, x + 0.19, y + 0.11, 4.97, 0.44, {
      color: index === 1 ? colour.lime : colour.bronze, fontSize: 20, bold: true
    });
    text(slide, detail, x + 0.19, y + 0.59, 4.97, 0.56, {
      color: index === 1 ? colour.ivory : colour.graphite, fontSize: 16
    });
  });
}

const layouts = { cover, matrix, flow, metric, chart, arch: architecture };
const plannedVisuals = {
  1: ['Warehouse aisle illustration', 'Establish warehouse context', 'Figma', '3:4', 'Right image area', 'Medium', 'No'],
  45: ['Verified product screenshot', 'Show the shared module navigation', 'PowerPoint', '16:9', 'Replace the walkthrough exhibit', 'High after implementation', 'Yes'],
  46: ['Verified stock decision screenshot', 'Show evidence and proposal state', 'PowerPoint', '16:9', 'Replace the arithmetic exhibit only if values match', 'High after implementation', 'Yes'],
  47: ['Verified grounded answer screenshot', 'Show sources and as-of times', 'PowerPoint', '16:9', 'Replace the facts and options exhibit', 'High after implementation', 'Yes']
};
const exhibitNames = {
  cover: 'Editable warehouse-bay geometry', matrix: 'Editable ruled comparison',
  flow: 'Editable process diagram', metric: 'Editable key figure and supporting data',
  chart: 'Native grouped column chart with editable workbook', arch: 'Editable system diagram'
};
const noteOutput = ['# SupplyChain IQ presenter notes', ''];
const manifest = ['# Visual asset manifest', '', 'The initial deck uses native PowerPoint visuals. Screenshot entries apply after the relevant workflow is implemented and verified.', '',
  '| Slide | Title | Existing visual | Additional visual | Purpose | Tool | Ratio | Placement | Priority | App screenshot |',
  '|---|---|---|---|---|---|---|---|---|---|'];
for (const item of slides) {
  const slide = deck.addSlide();
  const dark = item.layout === 'cover' || [8, 14, 24, 32, 38, 45].includes(item.n);
  frame(slide, item, dark);
  layouts[item.layout](slide, item, dark);
  const next = slides[item.n];
  const notes = [
    'Main point — ' + item.takeaway,
    'Discussion — ' + item.talk,
    'Panel Q&A — ' + item.question,
    next ? 'Transition — Next, introduce ' + next.title.replace(/[.]$/, '') + '.' : 'Transition — Invite panel questions.'
  ];
  if (sources[item.n]) {
    const [name, url] = sources[item.n].split(' | ');
    text(slide, name, 6.04, 7.01, 5.28, 0.21,
      { color: dark ? colour.pale : colour.muted, fontSize: 9, align: 'right', hyperlink: { url } });
    notes.push('Reference — ' + url);
  }
  slide.addNotes(notes.join('\n\n'));
  noteOutput.push('## ' + item.n + '. ' + item.title, '', ...notes.flatMap(note => [note, '']));
  const visual = plannedVisuals[item.n] ?? ['None proposed', 'Native exhibit covers the decision', 'PowerPoint', '—', '—', '—', 'No'];
  manifest.push('| ' + [item.n, item.title, exhibitNames[item.layout], ...visual].join(' | ') + ' |');
}
fs.writeFileSync(path.join(root, 'presentation/notes/PRESENTER_NOTES.md'), noteOutput.join('\n').trimEnd() + '\n');
fs.writeFileSync(path.join(root, 'documentation/VISUAL_ASSET_MANIFEST.md'), manifest.join('\n') + '\n');
deck.writeFile({ fileName: path.join(root, 'presentation/output/Day_01_SupplyChain_IQ.pptx') }).catch(error => {
  console.error(error);
  process.exitCode = 1;
});
