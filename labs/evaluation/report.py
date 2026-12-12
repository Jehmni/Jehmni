"""Render the per-case results as a standalone SVG for code reviews."""
from html import escape
from pathlib import Path
import argparse

if __package__:
    from .example import replay
else:
    from example import replay


def render(report):
    rows = report["cases"]
    height = 164 + 46 * len(rows)
    ink, dim, mint, amber = "#ebf3f7", "#aec0cc", "#60f5c5", "#ffad68"
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" '
        f'width="900" height="{height}" role="img">',
        '<title>Comparison of baseline and candidate answers</title>',
        f'<rect width="900" height="{height}" rx="12" fill="#091117"/>',
        '<g font-family="Consolas,monospace" font-size="21">',
    ]

    def label(x, y, value, color=ink, size=21):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">'
                     f'{escape(str(value))}</text>')

    label(30, 40, "ANSWER REPLAY   /   " + report["scorer"], mint, 19)
    label(720, 40, "PASS" if report["passed"] else "BLOCKED",
          mint if report["passed"] else amber)
    label(30, 87, "CASE", dim)
    label(236, 87, f'BEFORE  {report["baseline"]}/{report["total"]}', dim)
    label(460, 87, f'AFTER  {report["candidate"]}/{report["total"]}', dim)
    label(685, 87, "CHANGE", dim)
    for index, row in enumerate(rows):
        y = 130 + index * 46
        parts.append(f'<path d="M30 {y-30}H870" stroke="#293944"/>')
        key = row["id"]
        if len(key) > 14:
            key = key[:9] + "…" + str(index + 1)
        label(30, y, key)
        for x, field in [(236, "before"), (460, "after")]:
            ok = row[field]
            label(x, y, "PASS" if ok else "FAIL", mint if ok else amber)
        if row["regression"]:
            label(685, y, "Regression", amber)
        elif row["after"] and not row["before"]:
            label(685, y, "Fixed", mint)
        else:
            label(685, y, "Unchanged", dim)
    label(30, height - 20, "SHA-256   " + report["dataset"][:16], dim, 16)
    parts.append("</g></svg>")
    return "\n".join(parts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recording", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.suffix.lower() != ".svg":
        parser.error("Expected an SVG destination")
    svg = render(replay(args.recording))
    args.output.write_text(svg + "\n", encoding="utf-8")
