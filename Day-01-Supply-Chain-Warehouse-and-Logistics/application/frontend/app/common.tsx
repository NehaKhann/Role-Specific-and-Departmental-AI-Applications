"use client";

import { useEffect, useRef, useState, type FormEvent, type ReactNode } from "react";

export function display(value: string) { return value.replaceAll("_", " "); }
const numberFormatter = new Intl.NumberFormat("en-US", { maximumFractionDigits: 2 });
export function formatNumber(value: number) { return numberFormatter.format(value); }
export function percentage(value: number | null) { return value === null ? "Unavailable" : formatNumber(value * 100) + "%"; }

export async function api<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await fetch("/api" + path, {
    cache: "no-store",
    ...options,
    headers: { "Content-Type": "application/json", ...options?.headers },
  });
  if (!response.ok) {
    const body = await response.json().catch(() => null);
    const detail = body?.detail;
    const validation = Array.isArray(detail) ? detail.map(value => value.msg).join(" · ") : null;
    throw new Error(typeof detail === "string" ? detail : validation ?? "The local API is unavailable.");
  }
  return response.json() as Promise<T>;
}

export function useResource<T>(path: string) {
  const [version, setVersion] = useState(0);
  const key = path + ":" + version;
  const [state, setState] = useState<{ key: string; data?: T; error?: string }>();
  useEffect(() => {
    const request = new AbortController();
    api<T>(path, { signal: request.signal }).then(
      data => { if (!request.signal.aborted) setState({ key, data }); },
      error => { if (!request.signal.aborted) setState({ key, error: error.message }); },
    );
    return () => request.abort();
  }, [path, key]);
  return { data: state?.key === key ? state.data : undefined, error: state?.key === key ? state.error : undefined,
    refresh: () => setVersion(value => value + 1) };
}

export function Resource<T>({ result, children }: {
  result: ReturnType<typeof useResource<T>>; children: (value: T) => ReactNode;
}) {
  if (result.error) return <div className="notice error" role="alert">{result.error} <button onClick={result.refresh}>Retry</button></div>;
  if (result.data === undefined) return <p className="notice" role="status">Loading records…</p>;
  return children(result.data);
}

export function Form({ children, run, done, success = "Saved." }: {
  children: ReactNode; run: (fields: FormData) => Promise<unknown>; done?: () => void; success?: string;
}) {
  const [busy, setBusy] = useState(false);
  const [status, setStatus] = useState<{ text: string; error?: boolean }>();
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const values = new FormData(event.currentTarget);
    setBusy(true);
    setStatus(undefined);
    try {
      await run(values);
      setStatus({ text: success });
      done?.();
    } catch (error) {
      setStatus({ error: true, text: error instanceof Error ? error.message : "The request failed." });
    } finally {
      setBusy(false);
    }
  }
  return <form onSubmit={submit}><fieldset disabled={busy}>{children}</fieldset>
    {busy && <p role="status">Working…</p>}
    {status && <p role={status.error ? "alert" : "status"} className={status.error ? "error" : undefined}>{status.text}</p>}
  </form>;
}

export function mutate<T>(path: string, payload: object, method = "POST") {
  return api<T>(path, { method, body: JSON.stringify(payload) });
}

export function Panel({ title, children }: { title: string; children: ReactNode }) {
  return <section className="panel"><h2>{title}</h2>{children}</section>;
}

export function Tag({ value }: { value: string }) {
  const warning = ["Shortage", "Inspect", "exception", "Delayed", "pending", "stale"].includes(value);
  return <span className={warning ? "tag warning" : "tag"}>{display(value)}</span>;
}

export function Table({ heads, rows, empty = "No matching records." }: {
  heads: string[]; rows: ReactNode[][]; empty?: string;
}) {
  if (!rows.length) return <p className="notice">{empty}</p>;
  return <div className="table-scroll"><table className={heads.length > 4 ? "wide-table" : undefined}><thead><tr>{heads.map(head => <th key={head}>{head}</th>)}</tr></thead>
    <tbody>{rows.map((row, index) => <tr key={index}>{row.map((cell, column) => <td key={column}>{cell}</td>)}</tr>)}</tbody>
  </table></div>;
}

export function Chart({ series, label, pointLabels, axisLabel, flaggedPoints }: {
  label: string; series: { name: string; colour: string; values: number[] }[];
  pointLabels?: string[]; axisLabel?: string; flaggedPoints?: boolean[];
}) {
  const ref = useRef<HTMLCanvasElement>(null);
  const [point, setPoint] = useState(0);
  const selected = Math.min(point, (pointLabels?.length ?? 1) - 1);
  useEffect(() => {
    const canvas = ref.current;
    const ctx = canvas?.getContext("2d");
    if (!canvas || !ctx) return;
    const width = canvas.width, height = canvas.height, left = 54, top = 16, right = width - 14, bottom = height - 28;
    const max = Math.max(1, ...series.flatMap(value => value.values));
    ctx.clearRect(0, 0, width, height);
    if (pointLabels && selected >= 0) {
      const x = left + (right - left) * selected / Math.max(1, pointLabels.length - 1);
      ctx.fillStyle = "#ddd2c1";
      ctx.fillRect(x, top, 1, bottom - top);
    }
    ctx.font = "14px Arial";
    for (let step = 0; step <= 4; step++) {
      const y = bottom - (bottom - top) * step / 4;
      ctx.strokeStyle = "#ded7c8";
      ctx.beginPath(); ctx.moveTo(left, y); ctx.lineTo(right, y); ctx.stroke();
      ctx.fillStyle = "#554e44";
      ctx.fillText((max * step / 4).toFixed(max >= 10 ? 0 : 1), 7, y + 4);
    }
    for (const item of series) {
      ctx.strokeStyle = item.colour;
      ctx.lineWidth = 2.8;
      ctx.beginPath();
      item.values.forEach((value, i) => {
        const x = left + (right - left) * i / Math.max(1, item.values.length - 1);
        const y = bottom - (bottom - top) * value / max;
        if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      });
      ctx.stroke();
      if (pointLabels && selected >= 0) {
        const x = left + (right - left) * selected / Math.max(1, item.values.length - 1);
        const y = bottom - (bottom - top) * item.values[selected] / max;
        ctx.fillStyle = item.colour;
        ctx.beginPath(); ctx.arc(x, y, 4, 0, Math.PI * 2); ctx.fill();
      }
    }
    flaggedPoints?.forEach((flagged, index) => {
      if (!flagged) return;
      const values = series[0].values;
      const x = left + (right - left) * index / Math.max(1, values.length - 1);
      const y = bottom - (bottom - top) * values[index] / max;
      ctx.fillStyle = "#943b29";
      ctx.beginPath(); ctx.arc(x, y, 4, 0, 2 * Math.PI); ctx.fill();
    });
    if (axisLabel) {
      ctx.fillStyle = "#554e44";
      ctx.fillText(axisLabel, left, height - 5);
    }
  }, [series, pointLabels, selected, axisLabel, flaggedPoints]);
  return <figure><canvas ref={ref} width={760} height={230} aria-label={label} role="img"
    onPointerMove={pointLabels ? event => {
      const bounds = event.currentTarget.getBoundingClientRect();
      const x = (event.clientX - bounds.left) * 760 / bounds.width;
      const nearest = Math.round((x - 54) * (pointLabels.length - 1) / (760 - 14 - 54));
      setPoint(Math.max(0, Math.min(pointLabels.length - 1, nearest)));
    } : undefined} />
    <figcaption>
      <div className="legend">{series.map(item => <span key={item.name}><i style={{ background: item.colour }} />{item.name}</span>)}</div>
      {pointLabels && selected >= 0 && <div className="forecast-chart-detail">
        <span><strong>{pointLabels[selected]}</strong> · {series.map(item => item.name + ": " + formatNumber(item.values[selected]) + " units").join(" · ")}</span>
        {pointLabels.length > 1 && <label>Explore chart dates
          <input type="range" min="0" max={pointLabels.length - 1} value={selected}
            aria-valuetext={pointLabels[selected]} onChange={event => setPoint(Number(event.target.value))} />
        </label>}
      </div>}
    </figcaption>
  </figure>;
}
