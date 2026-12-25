"""Render a fixed, offline dashboard from daily additive counts."""
import argparse
from datetime import date, timedelta
from html import escape
import json
from pathlib import Path


def validate_count(value):
    if type(value) is not int or value < 0 or value > 10**12:
        raise ValueError("count must be a nonnegative integer <= 10^12")
    return value


def render(data):
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    required = ("title", "metric", "unit", "source", "end")
    for key in required:
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"{key} must be a nonempty string")
    end = date.fromisoformat(data["end"])
    if end.isoformat() != data["end"]:
        raise ValueError("end must be YYYY-MM-DD")
    days = [(end - timedelta(days=i)).isoformat() for i in range(13, -1, -1)]
    values = data.get("values")
    if not isinstance(values, dict) or set(values) - set(days):
        raise ValueError("values must be an object within the 14-day window")
    series = [None if values.get(d) is None else validate_count(values[d]) for d in days]
    breakdown = data.get("breakdown", {})
    if not isinstance(breakdown, dict):
        raise ValueError("breakdown must be an object")
    for key, val in breakdown.items():
        if not key.strip():
            raise ValueError("breakdown label must not be empty")
        validate_count(val)
    title, metric, unit, source = [escape(data[k]) for k in required[:4]]

    def total(xs):
        return sum(xs) if None not in xs else None

    previous, current = total(series[:7]), total(series[7:])
    change = f"{(current - previous) / previous * 100:+.1f}%" if (
        current is not None and previous is not None and previous > 0
    ) else "比較不可"

    def count_text(value):
        return "未取得" if value is None else f"{value:,}"

    def card(label, value):
        return f'<section class="card"><h2>{label}</h2><p class="value">{count_text(value)} <small>{unit if value is not None else ""}</small></p></section>'

    maximum = max((x for x in series if x is not None), default=0) or 1
    points = []
    segments = []
    for i, value in enumerate(series):
        if value is None:
            if points:
                segments.append(points)
            points = []
        else:
            points.append((24 + 44 * i, 170 - 140 * value / maximum))
    if points:
        segments.append(points)
    chart = "".join(
        ('<polyline points="' + " ".join(f"{x:.2f},{y:.2f}" for x, y in segment) +
         '" fill="none" stroke="#2563eb" stroke-width="3"/>') +
        "".join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.5" fill="#2563eb"/>' for x, y in segment)
        for segment in segments
    )
    rows = "".join(f'<tr><th scope="row">{day}</th><td>{count_text(value)}</td></tr>'
                   for day, value in zip(days, series))
    detail = ""
    if breakdown:
        items = "".join(f'<tr><th scope="row">{escape(k)}</th><td>{v:,}</td></tr>'
                        for k, v in breakdown.items())
        detail = f'<section><h2>参考内訳（別集計）</h2><table><thead><tr><th>分類</th><th>{unit}</th></tr></thead><tbody>{items}</tbody></table></section>'
    return f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<style>
:root{{font-family:system-ui,sans-serif;color:#162033;background:#f4f5f7;line-height:1.5}}
*{{box-sizing:border-box}}body{{margin:0;padding:20px}}main{{max-width:960px;margin:auto}}
h1{{font-size:clamp(1.4rem,4vw,2rem);margin:0 0 4px;overflow-wrap:anywhere}}
h2{{font-size:1rem;margin:0 0 12px}}p{{margin:4px 0;overflow-wrap:anywhere}}
.meta,.muted{{color:#495569;font-size:.9rem}}.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:12px;margin:20px 0}}
section{{background:white;padding:20px;border:1px solid #dfe3e8;border-radius:12px;margin-bottom:12px;min-width:0}}
.card{{margin:0}}.value{{font-size:1.6rem;font-weight:650;font-variant-numeric:tabular-nums}}
small{{font-size:.65em;font-weight:400}}svg{{display:block;width:100%;height:auto}}
table{{border-collapse:collapse;width:100%;text-align:left;font-variant-numeric:tabular-nums}}
th,td{{padding:8px;border-bottom:1px solid #e5e7eb;overflow-wrap:anywhere}}td{{text-align:right}}th[scope=row]{{font-weight:400}}
</style></head><body><main>
<header><h1>{title}</h1><p class="meta">{days[0]} 〜 {days[-1]} ｜ {metric}（{unit}）</p><p class="meta">{source}</p></header>
<div class="cards">{card("今週 " + days[7] + "〜" + days[-1], current)}
{card("前週 " + days[0] + "〜" + days[6], previous)}
<section class="card"><h2>前週比</h2><p class="value">{change}</p></section></div>
<section><h2>日別推移</h2><p class="muted">点のない日は未取得。日別値は下の表で確認できます。</p>
<svg viewBox="0 0 620 206" aria-hidden="true">
<line x1="24" y1="170" x2="596" y2="170" stroke="#9ca3af"/>
<line x1="24" y1="30" x2="596" y2="30" stroke="#dfe3e8"/>
<text x="24" y="23" fill="#495569" font-size="12">{maximum:,}</text>
<text x="24" y="185" fill="#495569" font-size="12">0</text>{chart}
<text x="24" y="203" fill="#495569" font-size="12">{days[0]}</text>
<text x="596" y="203" text-anchor="end" fill="#495569" font-size="12">{days[-1]}</text></svg></section>
<section><h2>日別データ</h2><table><thead><tr><th scope="col">日付</th><th scope="col">{unit}</th></tr></thead><tbody>{rows}</tbody></table></section>
{detail}</main></body></html>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        parser.error("input and output must be different files")
    try:
        html = render(json.loads(args.input.read_text(encoding="utf-8")))
    except (ValueError, OSError, TypeError) as exc:
        parser.error(str(exc))
    args.output.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
