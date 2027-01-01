#!/usr/bin/env python3
"""Draw the course clock from the Progress Tracker in CME295_schedule.md.

Run after ticking the tracker: python3 CME295/progress.py
Writes progress.svg and PROGRESS.md next to this file.

Tracker lines it understands:
  - [X] S08 · Title          one session ("★" in the title = core topic)
  - [ ] S31–S40 · 3/10 done  a block of sessions; "k/n done" = partial progress
"""
import math
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
DONE, NOW, TODO = "#257de0", "#f47230", "#dcdbd6"
INK, MUTED, SURFACE = "#0b0b0b", "#52514e", "#fcfcfb"


def parse(text):
    tracker = text.split("## Progress Tracker", 1)[1].split("\n---", 1)[0]
    lectures, sessions = [], []
    for line in tracker.splitlines():
        if m := re.match(r"### .*Lecture (\d+): (.+)", line):
            lectures.append((int(m[1]), m[2].strip()))
        elif m := re.match(r"- \[([ xX])\] S(\d+)(?:–S(\d+))? · (.+)", line):
            first, last = int(m[2]), int(m[3] or m[2])
            part = re.search(r"(\d+)/\d+ done", m[4])
            done = last - first + 1 if m[1] != " " else int(part[1]) if part else 0
            title = m[4].replace("★", "").strip() if first == last else lectures[-1][1]
            for i, n in enumerate(range(first, last + 1)):
                sessions.append(dict(n=n, title=title, done=i < done,
                                     core="★" in m[4], lecture=lectures[-1][0]))
    # Tracker order is the study order; a session can sit out of number order (S23 is in Lecture 5).
    if sorted(s["n"] for s in sessions) != list(range(1, len(sessions) + 1)):
        raise SystemExit("Tracker sessions must use each number 1, 2, 3, ... once: check the tracker lines")
    return lectures, sessions


def pt(r, deg):
    a = math.radians(deg - 90)
    return f"{300 + r * math.cos(a):.2f} {300 + r * math.sin(a):.2f}"


def wedge(r0, r1, a0, a1):
    return (f"M{pt(r1, a0)}A{r1} {r1} 0 0 1 {pt(r1, a1)}"
            f"L{pt(r0, a1)}A{r0} {r0} 0 0 0 {pt(r0, a0)}Z")


def draw(lectures, sessions, now):
    total, done = len(sessions), sum(s["done"] for s in sessions)
    gap = 3.0  # degrees between lectures
    step = (360 - gap * len(lectures)) / total
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 660" '
           f'font-family="system-ui, sans-serif" text-anchor="middle" role="img" '
           f'aria-label="Course clock: {done} of {total} sessions done">',
           f'<rect width="600" height="660" rx="16" fill="{SURFACE}"/>']
    angle = gap / 2
    for num, _ in lectures:
        group = [s for s in sessions if s["lecture"] == num]
        mid = angle + step * len(group) / 2
        x, y = pt(262, mid).split()
        here = now and now["lecture"] == num
        out.append(f'<text x="{x}" y="{float(y) + 6:.2f}" font-size="18" '
                   f'font-weight="{700 if here else 400}" fill="{INK if here else MUTED}">L{num}</text>')
        for s in group:
            fill = DONE if s["done"] else NOW if s is now else TODO
            out.append(f'<path d="{wedge(180, 226, angle + .35, angle + step - .35)}" fill="{fill}">'
                       f'<title>S{s["n"]:02d} · {escape(s["title"])}</title></path>')
            if s["core"]:
                x, y = pt(236, angle + step / 2).split()
                out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>')
            if s is now:
                a = angle + step / 2
                out.append(f'<path d="M{pt(174, a)}L{pt(128, a - 3)}L{pt(128, a + 3)}Z" fill="{INK}"/>')
            angle += step
        angle += gap
    label = f'Next: S{now["n"]:02d}' if now else "Course complete"
    where = f'Lecture {now["lecture"]} of {len(lectures)}' if now else ""
    out += [f'<text x="300" y="300" font-size="54" font-weight="700" fill="{INK}">{done}/{total}</text>',
            f'<text x="300" y="328" font-size="18" fill="{MUTED}">sessions done</text>',
            f'<text x="300" y="362" font-size="20" font-weight="700" fill="{INK}">{label}</text>',
            f'<text x="300" y="386" font-size="16" fill="{MUTED}">{where}</text>']
    for x, color, name in ((70, DONE, "Done"), (175, NOW, "Next"), (280, TODO, "To do")):
        out.append(f'<rect x="{x}" y="616" width="16" height="16" rx="3" fill="{color}"/>'
                   f'<text x="{x + 24}" y="630" font-size="16" text-anchor="start" fill="{MUTED}">{name}</text>')
    out.append(f'<circle cx="398" cy="624" r="4" fill="{INK}"/><text x="410" y="630" font-size="16" '
               f'text-anchor="start" fill="{MUTED}">Core topic (deep)</text></svg>')
    return "\n".join(out) + "\n"


def page(lectures, sessions, now):
    total, done = len(sessions), sum(s["done"] for s in sessions)
    rows = []
    for num, title in lectures:
        group = [s for s in sessions if s["lecture"] == num]
        d = sum(s["done"] for s in group)
        here = " ← you are here" if now and now["lecture"] == num else ""
        rows.append(f"| L{num} · {title}{here} | {d}/{len(group)} |")
    nxt = f'**Next: S{now["n"]:02d} · {now["title"]}**' if now else "**Course complete**"
    core = [s for s in sessions if s["core"]]
    return "\n".join([
        "# Where I am in CME295", "",
        "<!-- Generated by progress.py from CME295_schedule.md. Do not edit by hand. -->", "",
        "![Course clock](progress.svg)", "",
        f"{done} of {total} sessions done ({100 * done / total:.0f}%). {nxt}", "",
        "| Lecture | Sessions done |", "| --- | --- |", *rows, "",
        f'Core topics (deep): {sum(s["done"] for s in core)} of {len(core)} done: '
        + ", ".join(f'S{s["n"]:02d}' for s in core) + ".", ""])


if __name__ == "__main__":
    lectures, sessions = parse((HERE / "CME295_schedule.md").read_text(encoding="utf-8"))
    now = next((s for s in sessions if not s["done"]), None)
    (HERE / "progress.svg").write_text(draw(lectures, sessions, now), encoding="utf-8")
    (HERE / "PROGRESS.md").write_text(page(lectures, sessions, now), encoding="utf-8")
    print(f'{sum(s["done"] for s in sessions)}/{len(sessions)} done; next: '
          + (f'S{now["n"]:02d} · {now["title"]}' if now else "course complete"))
