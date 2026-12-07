import "./base.css";
import "./site.css";
import { loadData, type StudyData } from "./data";
import { readPrefs, writePrefs } from "./prefs";
import { Playback, reducedMotion } from "./playback";
import { downloadJson } from "./export";

interface Cell { graphs: number; mean_degree: number; ergopmi: number; sc: number }
type Regime = "log" | "linear";
const SIZES: Record<Regime, number[]> = { log: [100, 200, 400, 800, 1600, 3200], linear: [100, 200, 400, 800, 1600] };
const REGIME_LABEL: Record<Regime, string> = { log: "log regime", linear: "linear regime" };
const CLAIM_FOR: Record<Regime, string> = { log: "C11", linear: "C12" };
const PREFS_KEY = "rw-snr-inspector";

const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;

const fmt = (x: number) => x.toFixed(1);
const keyOf = (r: Regime, n: number) => `${r}-${n}`;
const higher = (c: Cell) => (c.ergopmi > c.sc ? "GramErgoPMI" : "spectral clustering");

function parseKey(k: string): [Regime, number] | null {
  const m = /^(log|linear)-(\d+)$/.exec(k);
  if (!m || !SIZES[m[1] as Regime].includes(Number(m[2]))) return null;
  return [m[1] as Regime, Number(m[2])];
}

function sizeOptions(r: Regime, selected: number): string {
  return SIZES[r].map((n) => `<option value="${n}"${n === selected ? " selected" : ""}>n = ${n}</option>`).join("");
}

function cellOptions(selected: string): string {
  return (["log", "linear"] as Regime[]).flatMap((r) => SIZES[r].map((n) => {
    const k = keyOf(r, n);
    return `<option value="${k}"${k === selected ? " selected" : ""}>${REGIME_LABEL[r]}, n = ${n}</option>`;
  })).join("");
}

function readout(title: string, c: Cell, id: string): string {
  return `<div class="card" id="${id}"><h3>${title}</h3>
    <dl class="pair-list readout">
      <dt>Graphs</dt><dd>${c.graphs}</dd>
      <dt>Observed mean degree</dt><dd>${fmt(c.mean_degree)}</dd>
      <dt>GramErgoPMI mean 1D-SNR</dt><dd class="ergo">${fmt(c.ergopmi)}</dd>
      <dt>Spectral clustering mean 1D-SNR</dt><dd>${fmt(c.sc)}</dd>
      <dt>Higher in this cell</dt><dd>${higher(c)}</dd>
    </dl></div>`;
}

function chart(cells: Record<string, Cell>, selected: string, compare: string): string {
  const W = 640, H = 380, L = 72, R = 20, T = 20, B = 56;
  const lx = (v: number) => Math.log(v);
  const regime = parseKey(selected)![0];
  const shown = SIZES[regime].map((n) => cells[keyOf(regime, n)]);
  const xs = shown.map((c) => lx(c.mean_degree));
  const ys = shown.flatMap((c) => [lx(c.ergopmi), lx(c.sc)]);
  const [x0, x1] = [Math.min(...xs) - 0.15, Math.max(...xs) + 0.15];
  const [y0, y1] = [Math.min(...ys) - 0.2, Math.max(...ys) + 0.2];
  const px = (v: number) => L + ((lx(v) - x0) / (x1 - x0)) * (W - L - R);
  const py = (v: number) => H - B - ((lx(v) - y0) / (y1 - y0)) * (H - T - B);
  const sizes = SIZES[regime];
  const xticks = shown.map((c) => c.mean_degree);
  const yticks = [shown[0].ergopmi, shown[shown.length - 1].ergopmi, shown[0].sc, shown[shown.length - 1].sc];
  let g = "";
  for (const v of xticks) g += `<line class="grid" x1="${px(v)}" x2="${px(v)}" y1="${T}" y2="${H - B}"/><text class="tick" x="${px(v)}" y="${H - B + 18}" text-anchor="middle">${fmt(v)}</text>`;
  for (const v of yticks) g += `<line class="grid" x1="${L}" x2="${W - R}" y1="${py(v)}" y2="${py(v)}"/><text class="tick" x="${L - 8}" y="${py(v) + 4}" text-anchor="end">${fmt(v)}</text>`;
  let lines = "";
  for (const r of [regime]) {
    for (const m of ["ergopmi", "sc"] as const) {
      const pts = SIZES[r].map((n) => cells[keyOf(r, n)]).map((c) => `${px(c.mean_degree).toFixed(1)},${py(c[m]).toFixed(1)}`).join(" ");
      lines += `<polyline class="trace ${m}" points="${pts}"/>`;
      for (const n of SIZES[r]) {
        const c = cells[keyOf(r, n)];
        lines += `<circle class="dot ${m}" cx="${px(c.mean_degree)}" cy="${py(c[m])}" r="3.5"/>`;
      }
    }
  }
  const ring = (k: string, cls: string) => {
    const c = cells[k];
    return `<circle class="${cls}" cx="${px(c.mean_degree)}" cy="${py(c.ergopmi)}" r="10"/><circle class="${cls}" cx="${px(c.mean_degree)}" cy="${py(c.sc)}" r="10"/>`;
  };
  return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-labelledby="chart-t chart-d">
    <title id="chart-t">Mean 1D-SNR against observed mean degree in the ${REGIME_LABEL[regime]}, log axes</title>
    <desc id="chart-d">${sizes.length} cells of the ${REGIME_LABEL[regime]}, two methods. Solid teal is GramErgoPMI, dashed grey is spectral clustering. The selected cell is ringed; a comparison cell in the same regime gets a dashed ring.</desc>
    ${g}${lines}${parseKey(compare)![0] === regime ? ring(compare, "ring compare") : ""}${ring(selected, "ring selected")}
    <text class="axis" x="${(L + W - R) / 2}" y="${H - 12}" text-anchor="middle">observed mean degree (log scale)</text>
    <text class="axis" transform="translate(16 ${(T + H - B) / 2}) rotate(-90)" text-anchor="middle">mean 1D-SNR (log scale)</text>
  </svg>`;
}

function render(data: StudyData): void {
  const cells = data.cells as Record<string, Cell>;
  const prefs = readPrefs(PREFS_KEY, { selected: "log-800", compare: "log-100" });
  let selected = parseKey(prefs.selected) ? prefs.selected : "log-800";
  let compare = parseKey(prefs.compare) ? prefs.compare : "log-100";

  app.innerHTML = `
    <div class="controls">
      <fieldset><legend>Regime</legend>
        <label><input type="radio" name="regime" value="log" data-regime="log"> Log regime</label>
        <label><input type="radio" name="regime" value="linear" data-regime="linear"> Linear regime</label>
      </fieldset>
      <label class="field">Size <select id="size"></select></label>
      <label class="field">Compare with <select id="compare"></select></label>
    </div>
    <div class="stack-grid" id="readouts"></div>
    <figure>
      <div class="scroll-region" role="region" aria-label="Chart of mean 1D-SNR against mean degree" tabindex="0" id="chart"></div>
      <figcaption><span class="key ergo">GramErgoPMI</span> <span class="key sc">spectral clustering</span> The chart shows the regime of the selected cell. Each point is a mean over 13 graphs; on log axes the slope of a line is the elasticity.</figcaption>
    </figure>
    <div class="actions">
      <button type="button" id="play">Step through sizes</button>
      <button type="button" id="pause">Pause</button>
      <span class="muted" id="playstate" aria-live="polite">paused</span>
      <button type="button" id="export" class="primary">Export comparison</button>
    </div>`;

  const sizeSel = app.querySelector<HTMLSelectElement>("#size")!;
  const compareSel = app.querySelector<HTMLSelectElement>("#compare")!;
  const radios = [...app.querySelectorAll<HTMLInputElement>("input[name=regime]")];
  const readouts = app.querySelector<HTMLElement>("#readouts")!;
  const chartBox = app.querySelector<HTMLElement>("#chart")!;
  const playBtn = app.querySelector<HTMLButtonElement>("#play")!;
  const pauseBtn = app.querySelector<HTMLButtonElement>("#pause")!;
  const playState = app.querySelector<HTMLElement>("#playstate")!;

  const update = () => {
    const [r, n] = parseKey(selected)!;
    radios.forEach((el) => { el.checked = el.value === r; });
    sizeSel.innerHTML = sizeOptions(r, n);
    compareSel.innerHTML = cellOptions(compare);
    const [cr, cn] = parseKey(compare)!;
    readouts.innerHTML = readout(`Selected: ${REGIME_LABEL[r]}, n = ${n}`, cells[selected], "result") + readout(`Comparison: ${REGIME_LABEL[cr]}, n = ${cn}`, cells[compare], "comparison");
    chartBox.innerHTML = chart(cells, selected, compare);
    writePrefs(PREFS_KEY, { selected, compare });
  };

  radios.forEach((el) => el.addEventListener("change", () => {
    const r = el.value as Regime;
    const [, n] = parseKey(selected)!;
    selected = keyOf(r, SIZES[r].includes(n) ? n : SIZES[r][SIZES[r].length - 1]);
    update();
  }));
  sizeSel.addEventListener("change", () => { selected = keyOf(parseKey(selected)![0], Number(sizeSel.value)); update(); });
  compareSel.addEventListener("change", () => { compare = compareSel.value; update(); });

  const regimeNow = () => parseKey(selected)![0];
  const playback = new Playback(6, 900, (i) => {
    const r = regimeNow();
    selected = keyOf(r, SIZES[r][Math.min(i, SIZES[r].length - 1)]);
    update();
  }, (s) => { playState.textContent = s; });
  if (reducedMotion.matches) { playBtn.hidden = true; pauseBtn.hidden = true; playState.textContent = "static view"; }
  playBtn.addEventListener("click", () => { playback.reset(); playback.play(); });
  pauseBtn.addEventListener("click", () => playback.pause());

  app.querySelector("#export")!.addEventListener("click", () => {
    const pick = (k: string) => ({ key: k, ...cells[k], higher: higher(cells[k]) });
    const claimIds = [...new Set([CLAIM_FOR[parseKey(selected)![0]], CLAIM_FOR[parseKey(compare)![0]]])];
    downloadJson(`cell-comparison-${selected}-vs-${compare}.json`, { cells: [pick(selected), pick(compare)] }, data, claimIds);
  });

  update();
}

async function start(): Promise<void> {
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  status.hidden = false;
  errorBox.hidden = true;
  try {
    const data = await loadData();
    if (!data.cells || typeof data.cells !== "object") throw new Error("no cells");
    render(data);
    app.hidden = false;
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    status.hidden = true;
  } catch {
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();
