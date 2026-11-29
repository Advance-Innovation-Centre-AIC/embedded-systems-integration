// emu_run.mjs - drive the live BENTO IDE (https://ide.bentoedge.com) headless.
//
//   node tools/emu_run.mjs offers OUT.json
//     For Eva Kit, Dev Kit and reTerminal: pick the board on the Welcome page,
//     open Example Explorer and search every example id. Writes which ids the
//     board's own filter shows, plus the server's hidden/archived/unlisted lists.
//     The unlisted list is removed from the page's copy so the board filter is
//     measured on its own; the TSV of verify_examples.py reports UNLISTED apart.
//
//   node tools/emu_run.mjs run PLAN.tsv OUT_DIR [WAIT_S]
//     PLAN.tsv rows: session, item, kind (id|file), target, board (eva|devkit|reterminal).
//     For each row: fresh page, pick the board, Python tab, load the code
//     (file: paste it; id: Explorer card -> Open in Editor), Run on Emulator,
//     wait WAIT_S (default 15) s, save the Terminal text and a screenshot.
//     Writes OUT_DIR/emu_run.tsv and OUT_DIR/emu/<session>_<item>.png|.txt.
//
// Needs playwright-core (set PLAYWRIGHT_CORE to its folder if it is not
// resolvable from here) and Chrome (CHROME=<executable>, else the installed
// Google Chrome).
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const IDE = 'https://ide.bentoedge.com/';
const BOARDS = {
  eva: 'ifx.psoc_edge_e84.eval_epc2',
  devkit: 'tesa.psoc_edge_e84.dev_kit',
  reterminal: 'seeed.rpi_cm4.reterminal',
};
const ERROR_RE = /Traceback|\b[A-Z][A-Za-z]*Error\b|\bException\b/;
const CONCURRENCY = 3;

const { chromium } = process.env.PLAYWRIGHT_CORE
  ? createRequire(import.meta.url)(process.env.PLAYWRIGHT_CORE)
  : await import('playwright-core');

const launch = () => chromium.launch(process.env.CHROME
  ? { executablePath: process.env.CHROME, headless: true }
  : { channel: 'chrome', headless: true });

// Load the IDE with the board picked, as a student does on the Welcome page.
async function openIde(context, board) {
  const page = await context.newPage();
  await page.goto(IDE, { waitUntil: 'domcontentloaded', timeout: 90000 });
  await page.waitForFunction(() => window.BentoWelcome && window.ExamplesExplorer && window.cmEditor, null, { timeout: 60000 });
  // selectBoard returns false until the board registry has loaded.
  await page.waitForFunction((pkg) => window.BentoWelcome.selectBoard(pkg), BOARDS[board], { timeout: 60000, polling: 500 })
    .catch(() => { throw new Error(`Welcome page did not take board ${board}`); });
  await page.waitForFunction((pkg) => window.BENTO_ACTIVE_PACKAGE_ID === pkg, BOARDS[board], { timeout: 30000 })
    .catch(() => { throw new Error(`board package ${BOARDS[board]} did not become active`); });
  await page.evaluate(() => window.BentoWelcome.close && window.BentoWelcome.close());
  await page.waitForFunction(() => window.ExamplesExplorer.visibilityKnown(), null, { timeout: 30000 }).catch(() => {});
  return page;
}

async function offers(outFile) {
  const browser = await launch();
  const result = { ide: IDE, boards: {} };
  for (const board of Object.keys(BOARDS)) {
    const context = await browser.newContext({ viewport: { width: 1440, height: 900 } });
    await context.route('**/api/examples/visibility', async (route) => {
      const res = await route.fetch();
      const body = await res.json();
      result.visibility = { hidden: body.hidden_slugs || [], archived: body.archived_slugs || [], unlisted: body.unlisted_slugs || [] };
      await route.fulfill({ response: res, json: { ...body, unlisted_slugs: [] } });
    });
    const page = await openIde(context, board);
    const shown = await page.evaluate(async () => {
      await window._loadExamplesDB();
      window.ExamplesExplorer.open();
      const grid = () => document.querySelector('#examplesGrid .example-card');
      for (let t = 0; t < 100 && !grid(); t++) await new Promise((r) => setTimeout(r, 100));
      const input = document.getElementById('examplesSearchInput');
      const has = (id) => !!document.querySelector(`#examplesGrid .example-card[data-id="${CSS.escape(id)}"]`);
      const search = async (id) => {
        input.value = id;
        input.dispatchEvent(new Event('input'));
        await new Promise((r) => requestAnimationFrame(() => setTimeout(r, 0)));
        return has(id);
      };
      const out = {};
      for (const row of EXAMPLES_DB) out[row.id] = await search(row.id);
      // A miss can be a slow render: search each miss once more after a pause.
      for (const id of Object.keys(out).filter((i) => !out[i])) {
        await new Promise((r) => setTimeout(r, 30));
        out[id] = await search(id);
      }
      return { version: window.TESAIOT_VERSION, active: window.BENTO_ACTIVE_PACKAGE_ID, shown: out };
    });
    result.version = shown.version;
    result.boards[board] = { package: shown.active, shown: shown.shown };
    const n = Object.values(shown.shown).filter(Boolean).length;
    console.error(`${board}: ${n} of ${Object.keys(shown.shown).length} ids shown`);
    await context.close();
  }
  await browser.close();
  fs.writeFileSync(outFile, JSON.stringify(result));
}

// Put the program in the Python editor the way the worksheet says.
async function load(page, kind, target) {
  if (kind === 'file') {
    await page.locator('button', { hasText: /^\s*Python\s*$/ }).first().click();
    await page.evaluate((code) => window.cmEditor.setContent(code), fs.readFileSync(target, 'utf8'));
    return '';
  }
  const before = await page.evaluate(() => window.cmEditor.getContent());
  await page.evaluate((id) => window.ExamplesExplorer.preview(id), target);
  const open = page.locator('#btnOpenInEditor');
  await open.waitFor({ state: 'visible', timeout: 15000 }).catch(() => {});
  if (!(await open.isVisible()) || !(await open.isEnabled())) return 'Open in Python is not offered on this board';
  await open.click();
  const loaded = await page.waitForFunction((old) => {
    const now = window.cmEditor.getContent();
    return now.trim() && now !== old;
  }, before, { timeout: 20000 }).then(() => true, () => false);
  return loaded ? '' : 'editor did not change after Open in Python';
}

// "[emulator] ..." lines are the IDE talking (pictures, fonts, broker); only an error among them counts.
function classify(text) {
  const lines = text.split('\n').map((l) => l.trim()).filter(Boolean);
  const err = lines.find((l) => ERROR_RE.test(l) && !/Traceback/.test(l)) || lines.find((l) => ERROR_RE.test(l));
  if (err) return { cls: 'ERROR', first: err };
  return lines.some((l) => !l.startsWith('[emulator]')) ? { cls: 'RUNS', first: '' } : { cls: 'NO-OUTPUT', first: '' };
}

async function runOne(browser, row, outDir, waitS) {
  const name = `${row.session}_${row.item}`.replace(/[^\w.-]+/g, '-');
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const base = { ...row, cls: 'NOT-RUN', first: '', badge: '', last: '', shot: '' };
  try {
    const page = await openIde(context, row.board);
    const why = await load(page, row.kind, row.target);
    if (why) return { ...base, first: why };
    await page.evaluate(() => document.getElementById('btnClearTerminal').click());
    await page.getByRole('button', { name: /Run on Emulator/ }).first().click();
    await page.waitForTimeout(waitS * 1000);
    const st = await page.evaluate(() => ({
      badge: document.getElementById('emulatorBadge')?.innerText.trim() || '',
      term: document.getElementById('terminalOutput')?.innerText || '',
    }));
    const shot = path.join(outDir, 'emu', `${name}.png`);
    await page.screenshot({ path: shot });
    fs.writeFileSync(path.join(outDir, 'emu', `${name}.txt`), st.term);
    const lines = st.term.split('\n').map((l) => l.trim()).filter(Boolean);
    return { ...base, ...classify(st.term), badge: st.badge, last: lines.at(-1) || '', shot };
  } catch (e) {
    return { ...base, first: `driver stopped: ${e.message.split('\n')[0]}` };
  } finally {
    await context.close();
  }
}

async function run(planFile, outDir, waitS) {
  fs.mkdirSync(path.join(outDir, 'emu'), { recursive: true });
  const [, ...rows] = fs.readFileSync(planFile, 'utf8').trim().split('\n');
  const plan = rows.map((l) => l.split('\t')).map(([session, item, kind, target, board]) => ({ session, item, kind, target, board }));
  const browser = await launch();
  const results = new Array(plan.length);
  let next = 0;
  await Promise.all(Array.from({ length: CONCURRENCY }, async () => {
    while (next < plan.length) {
      const i = next++;
      results[i] = plan[i].kind === 'none' ? { ...plan[i], cls: 'NO-ID', first: '', badge: '', last: '', shot: '' }
        : await runOne(browser, plan[i], outDir, waitS);
      console.error(`${results[i].session} ${results[i].item} ${results[i].board} ${results[i].cls} ${results[i].first}`);
    }
  }));
  await browser.close();
  const clean = (s) => String(s).replace(/[\t\n]+/g, ' ').slice(0, 200);
  const head = ['session', 'item', 'kind', 'target', 'board', 'class', 'first_error_line', 'badge', 'last_line', 'screenshot'];
  const body = results.map((r) => [r.session, r.item, r.kind, r.kind === 'file' ? path.basename(r.target) : r.target, r.board, r.cls, r.first, r.badge, r.last, r.shot].map(clean).join('\t'));
  fs.writeFileSync(path.join(outDir, 'emu_run.tsv'), [head.join('\t'), ...body].join('\n') + '\n');
}

const [mode, a, b, c] = process.argv.slice(2);
if (mode === 'offers' && a) await offers(a);
else if (mode === 'run' && a && b) await run(a, b, Number(c) || 15);
else {
  console.error('usage: node tools/emu_run.mjs offers OUT.json | run PLAN.tsv OUT_DIR [WAIT_S]');
  process.exit(2);
}
