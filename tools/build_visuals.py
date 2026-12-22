#!/usr/bin/env python3
"""Draw the hub's pictures as SVG code: banner, "claimed versus shown", timeline.

    python3 tools/build_visuals.py           # write guide/assets/*.svg
    python3 tools/build_visuals.py --check   # exit 1 if a committed SVG is stale

Each picture has eight files: English/Russian x dark/light x desktop/mobile. Colours come from the ASRP theme
(tools/theme/asrp-dark.json); the light variant keeps the same hues, darkened for contrast on a light ground.
A state is always written as a word, never shown by colour alone. Text is measured and wrapped; the build stops
when a line does not fit. Every date on the timeline is checked against the file it comes from.
"""
import json
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import facts as factsmod  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "guide" / "assets"
THEME = json.loads((ROOT / "tools" / "theme" / "asrp-dark.json").read_text(encoding="utf-8"))
F = factsmod.facts()
FONT = THEME["fonts"]["sans"].replace("'", "")
_c = THEME["colors"]
PAL = {
    "dark": {"bg": _c["bg"], "bg2": _c["bg2"], "panel": _c["panel"], "line": _c["border"], "ink": _c["text"], "muted": _c["muted"],
             "blue": _c["accent"], "violet": _c["accent2"], "gold": _c["implemented"]},
    "light": {"bg": "#F8FAFD", "bg2": "#EAF1FA", "panel": "#FFFFFF", "line": "#C3D0E4", "ink": "#0B1220", "muted": "#45556F",
              "blue": "#0369A1", "violet": "#4F46E5", "gold": "#92600A"},
}


def width(s, size, bold=False):
    w = 0.0
    for ch in s:
        if ch in " il.,:;'|!·()":
            w += 0.36
        elif ch in "mwMW@ШЩЖМЫЮшщжмыю":
            w += 0.95
        elif ch.isupper() or ch.isdigit():
            w += 0.70
        else:
            w += 0.62
    return w * size * (1.08 if bold else 1.0)


def wrap(s, size, box, bold=False):
    if "\n" in s:
        return [ln for part in s.split("\n") for ln in wrap(part, size, box, bold)]
    lines, cur = [], ""
    for word in s.split(" "):
        trial = f"{cur} {word}".strip()
        if cur and width(trial, size, bold) > box:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    lines.append(cur)
    for ln in lines:
        if width(ln, size, bold) > box:
            raise SystemExit(f"build_visuals: text does not fit {box}px: {ln!r}")
    return lines


class Svg:
    def __init__(self, w, title, desc, theme):
        self.w, self.title, self.desc, self.p, self.o = w, title, desc, PAL[theme], []

    def text(self, x, y, s, size, color="ink", bold=False, anchor="start", spacing=0):
        ls = f' letter-spacing="{spacing}"' if spacing else ""
        self.o.append(f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{self.p[color]}" text-anchor="{anchor}"'
                      f'{" font-weight=" + chr(34) + "700" + chr(34) if bold else ""}{ls}>{escape(s, quote=False)}</text>')

    def para(self, x, y, s, size, box, color="ink", bold=False):
        """Wrapped text; returns the y below the last line."""
        for ln in wrap(s, size, box, bold):
            y += size * 1.35
            self.text(x, y, ln, size, color, bold)
        return y

    def rect(self, x, y, w, h, fill="panel", stroke="line", rx=12):
        self.o.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{self.p[fill]}" stroke="{self.p[stroke]}" stroke-width="1.5"/>')

    def raw(self, s):
        self.o.append(s)

    def render(self, h):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {h:g}" width="{self.w}" height="{h:g}" role="img" '
                f'aria-labelledby="t d" font-family="{FONT}">\n<title id="t">{escape(self.title)}</title>\n<desc id="d">{escape(self.desc)}</desc>\n'
                f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{self.p["bg"]}"/>'
                f'<stop offset="1" stop-color="{self.p["bg2"]}"/></linearGradient></defs>\n'
                f'<rect x="1" y="1" width="{self.w - 2}" height="{h - 2:g}" rx="18" fill="url(#g)" stroke="{self.p["line"]}"/>\n'
                + "\n".join(self.o) + "\n</svg>\n")


COL = ("blue", "violet", "gold")

# --- banner: three open pages, one per article ----------------------------------------------
B = {
    "en": {"k": "ADVANCED SCIENTIFIC RESEARCH PROJECTS · ASRP", "t": "ASRP.science", "s": "Journal documents: what each article claims, and what it shows",
           "chips": [f"{F['articles']} articles with DOI", "self-published", "peer review not documented"],
           "pages": [("001", "Inspira-X", "breathing pilot"), ("002", "Reincarnation", "theoretical essay"), ("003", "Hyperbolic field", "preliminary report")]},
    "ru": {"k": "ADVANCED SCIENTIFIC RESEARCH PROJECTS · ASRP", "t": "ASRP.science", "s": "Документы журнала: что статья заявляет и что показывает",
           "chips": [f"статей с DOI: {F['articles']}", "самоиздание", "рецензирование не задокументировано"],
           "pages": [("001", "Inspira-X", "пилот по дыханию"), ("002", "Реинкарнация", "теоретическое эссе"), ("003", "Гиперболическое поле", "предварительный отчёт")]},
}


def page_card(v, x, y, w, h, col, no, title, sub):
    c = v.p[col]
    v.rect(x, y, w, h, stroke=col)
    f = 26
    v.raw(f'<path d="M{x + w - f:g},{y:g} v{f} h{f}" fill="none" stroke="{c}" stroke-width="1.5"/>')
    v.text(x + 16, y + 40, no, 26, col, True)
    yy = v.para(x + 16, y + 52, title, 16, w - 26, "ink", True)
    v.para(x + 16, yy + 2, sub, 15, w - 28, "muted")
    for i, frac in enumerate((0.78, 0.6, 0.7)):
        v.raw(f'<rect x="{x + 16:g}" y="{y + h - 48 + i * 12:g}" width="{(w - 32) * frac:g}" height="4" rx="2" fill="{c}" opacity="0.45"/>')


def row_card(v, x, y, w, h, col, no, title, sub):
    v.rect(x, y, w, h, stroke=col)
    v.text(x + 16, y + 45, no, 26, col, True)
    v.text(x + 84, y + 31, title, 22, "ink", True)
    v.text(x + 84, y + 57, sub, 19, "muted")


def chips(v, x, y, labels, box, size=14):
    cx = x
    for lab in labels:
        w = width(lab, size, True) + 28
        if cx > x and cx + w > x + box:
            cx, y = x, y + 42
        v.rect(cx, y, w, 34, stroke="muted", rx=17)
        v.text(cx + w / 2, y + 23, lab, size, "ink", True, "middle")
        cx += w + 10
    return y + 32


def banner(lang, theme, mobile):
    t = B[lang]
    desc = f"{t['t']}. {t['s']}. {', '.join(t['chips'])}. " + "; ".join(f"{a} {b}, {c}" for a, b, c in t["pages"]) + "."
    v = Svg(600 if mobile else 1200, f"{t['t']} · {t['s']}", desc, theme)
    if mobile:
        v.text(28, 48, "ASRP", 16, "blue", True, spacing=2)
        v.text(28, 104, t["t"], 46, "ink", True)
        y = v.para(28, 116, t["s"], 21, 540, "muted")
        y = chips(v, 28, y + 22, t["chips"], 544, 19)
        for i, (pg, col) in enumerate(zip(t["pages"], COL)):
            row_card(v, 28, y + 24 + i * 84, 544, 72, col, *pg)
        return v.render(y + 24 + 3 * 84 + 14)
    v.text(48, 62, t["k"], 14, "blue", True, spacing=1.5)
    v.text(48, 130, t["t"], 56, "ink", True)
    y = v.para(48, 146, t["s"], 20, 460, "muted")
    chips(v, 48, y + 26, t["chips"], 470)
    for i, (pg, col) in enumerate(zip(t["pages"], COL)):
        page_card(v, 540 + i * 208, 70 + i * 18, 196, 204, col, *pg)
    return v.render(344)


# --- claimed versus shown --------------------------------------------------------------------
E = {
    "en": {"t": "What is claimed and what is shown", "h": ("CLAIMS", "SHOWS", "MISSING"),
           "rows": [
               ("001 · Inspira-X", "A statistically significant improvement, better than other breathing methods",
                f"Before/after averages in one group, N={F['a001_n']}, 4\u00a0weeks. Not a medical device",
                "Comparison group, statistical test, statements on ethics, consent and conflict of interest"),
               ("002 · Reincarnation", "A scientific paradigm for studying reincarnation",
                "A literature essay that says unambiguous empirical proof is absent", "An experiment and a full English text"),
               ("003 · Hyperbolic field", "A directional response in plasma and yeast",
                "Plasma: one blinded detector at p\u00a0=\u00a00.027 before correction.\nYeast: 2 of 3 cycles, 1\u00a0reversed.\nPlants: not confirmatory.\n“Not\u00a0proof”",
                "Significance after correction, ethics and consent records, outside replication"),
           ]},
    "ru": {"t": "Что заявлено и что показано", "h": ("ЗАЯВЛЯЕТ", "ПОКАЗЫВАЕТ", "НЕ ХВАТАЕТ"),
           "rows": [
               ("001 · Inspira-X", "Статистически значимое улучшение, лучше других методов дыхания",
                f"Средние «до» и «после» в одной группе, N={F['a001_n']}, 4\u00a0недели. Не медицинское изделие",
                "Группы сравнения, статистического теста, заявлений об этике, согласии и конфликте интересов"),
               ("002 · Реинкарнация", "Научная парадигма для изучения реинкарнации",
                "Обзорное эссе; по его словам, однозначных эмпирических доказательств нет", "Эксперимента и полного текста на английском"),
               ("003 · Гиперболическое поле", "Направленный отклик в плазме и дрожжах",
                "Плазма: один ослеплённый детектор, p\u00a0=\u00a00,027 до поправки.\nДрожжи: 2 цикла из 3, 1\u00a0обратный.\nРастения: вывод не подтверждающий.\n«Не\u00a0доказательство»",
                "Значимости после поправки, записей об этике и согласии, внешнего повторения"),
           ]},
}


def evidence(lang, theme, mobile):
    t = E[lang]
    desc = " ".join(f"{r[0]}: " + "; ".join(f"{h.lower()}: {c}" for h, c in zip(t["h"], r[1:])).replace("\n", " ") + "." for r in t["rows"])
    v = Svg(600 if mobile else 1200, t["t"], desc, theme)
    if mobile:
        y = v.para(28, 22, t["t"], 26, 544, "ink", True) + 20
        for r, col in zip(t["rows"], COL):
            top, at = y, len(v.o)
            y = v.para(48, y + 12, r[0], 22, 500, col, True) + 6
            for h, c in zip(t["h"], r[1:]):
                y = v.para(48, y + 14, h, 18, 500, "muted", True)
                y = v.para(48, y, c, 19, 500)
            y += 20
            v.rect(28, top, 544, y - top, stroke=col)
            v.o.insert(at, v.o.pop())
            y += 16
        return v.render(y + 8)
    v.text(40, 54, t["t"], 26, "ink", True)
    xs = (260, 560, 860)
    for x, h in zip(xs, t["h"]):
        v.text(x, 92, h, 14, "muted", True, spacing=1)
    y = 106
    for r, col in zip(t["rows"], COL):
        top, at = y, len(v.o)
        ends = [v.para(60, top + 12, r[0], 17, 180, col, True)] + [v.para(x, top + 12, c, 16, 272) for x, c in zip(xs, r[1:])]
        y = max(ends) + 20
        v.rect(40, top, 1120, y - top, stroke=col)
        v.o.insert(at, v.o.pop())
        y += 12
    return v.render(y + 14)


# --- timeline --------------------------------------------------------------------------------
D = "documents/"
EVENTS = [  # date, English, Russian, file, text that must be in it, colour
    ("2025-09-13", "Date printed on article 001", "Дата, напечатанная в статье 001", D + "inspira-x/content.en.md", "Sept. 13, 2025", "blue"),
    ("2026-01-25", "OSF framework preregistration cited by 002 and 003", "Рамочная предрегистрация OSF, на неё ссылаются 002 и 003",
     D + "chrono-regulatory-hyperbolic-field/content.en.md", "Registered 25 January 2026", "muted"),
    ("2026-04-11", "Article 001 in the journal database", "Статья 001 в базе журнала", D + "inspira-x/metadata.yaml", "2026-04-11", "blue"),
    ("2026-05-17", "Article 002 in the journal database", "Статья 002 в базе журнала",
     D + "reincarnation-interdisciplinary-research/metadata.yaml", "2026-05-17", "violet"),
    ("2026-06", "Date printed on article 003", "Дата, напечатанная в статье 003", D + "chrono-regulatory-hyperbolic-field/metadata.yaml", "'2026-06'", "gold"),
    ("2026-07-19", "Article 003 in the journal database", "Статья 003 в базе журнала", "metadata.yaml", "'2026-07-19'", "gold"),
]


def timeline(lang, theme, mobile):
    title = {"en": "Dates of the three articles", "ru": "Даты трёх статей"}[lang]
    items = [(e[0], e[1] if lang == "en" else e[2], e[5]) for e in EVENTS]
    v = Svg(600 if mobile else 800, title, "; ".join(f"{d}: {s}" for d, s, _ in items) + ".", theme)
    size, x = (19, 176) if mobile else (17, 160)
    y = v.para(28, 20, title, 26, 540, "ink", True) + 44
    top = y
    marks = []
    for d, s, col in items:
        marks.append((y, col))
        v.text(x - 26, y + 6, d, size, "ink", True, "end")
        y = max(v.para(x + 24, y - size * 1.0, s, size, v.w - x - 44), y) + (34 if mobile else 30)
    v.raw(f'<line x1="{x}" y1="{top:g}" x2="{x}" y2="{marks[-1][0]:g}" stroke="{v.p["line"]}" stroke-width="2"/>')
    for my, col in marks:
        v.raw(f'<circle cx="{x}" cy="{my:g}" r="8" fill="{v.p[col]}"/>')
    return v.render(y)


def outputs():
    for _, _, _, rel, needle, _ in EVENTS:
        if needle not in (ROOT / rel).read_text(encoding="utf-8"):
            raise SystemExit(f"build_visuals: {needle!r} not found in {rel}")
    return {f"{name}{'-mobile' if mob else ''}-{theme}.{lang}.svg": fn(lang, theme, mob)
            for name, fn in (("banner", banner), ("evidence", evidence), ("timeline", timeline))
            for lang in ("en", "ru") for theme in ("dark", "light") for mob in (False, True)}


def main():
    check = "--check" in sys.argv
    out = outputs()
    stale = [n for n, s in out.items() if not (OUT / n).exists() or (OUT / n).read_text(encoding="utf-8") != s]
    extra = [p.name for p in OUT.glob("*.svg") if p.name not in out]
    if check:
        if stale or extra:
            print("stale or unknown SVG, run python3 tools/build_visuals.py:", *stale, *extra, sep="\n  ")
            return 1
    else:
        OUT.mkdir(parents=True, exist_ok=True)
        for n in stale:
            (OUT / n).write_text(out[n], encoding="utf-8")
    print(f"build_visuals: {len(out)} SVG, {len(stale)} {'stale' if check else 'written'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
