#!/usr/bin/env python3
"""Build chapter02.html for the I/O Psychology textbook from the pandoc Markdown of the
Chapter 2 .docx. Prose is carried over verbatim; this script only adds markup (key-term and
citation popups, figures, tables, lists, the callout box, MCQs, study guide, glossary,
references, image credits).

Derived from build_chapter01.py. New here: tables, ordered and nested lists, figure
placeholders written as plain paragraphs, embedded screenshots, links for the web
addresses in the text, and "O*NET" (its asterisk is held as a private-use character until
the end so it never reads as Markdown emphasis).

Usage: python3 tools/build_chapter02.py ch2.md chapter2-.../chapter02.html chapter2-.../MCQ/chapter02-mcqs.json
"""
import re, sys, html, json

SRC, OUT, MCQ_JSON = sys.argv[1], sys.argv[2], sys.argv[3]

BOOK = "Industrial/Organizational Psychology"
BOOK_BAR = '<span class="tb-full">Industrial/<wbr>Organizational Psychology</span><span class="tb-short">I/O Psychology</span>'
CH = 2
CH_TITLE = "Job Analysis and Personnel Products"
SUBTITLE = ("Before anyone gets hired or paid, someone has to figure out what the job actually is, "
            "and what it's worth.")
PREV_HREF = "../chapter1-what-is-i-o-psychology/chapter01.html"
NEXT_HREF = "#"

AST = "\ue000"   # stands in for the asterisk in O*NET until the page is written
def A(s):
    return s.replace("O*NET", "O" + AST + "NET")

raw = open(SRC, encoding="utf-8").read()
for a, b in [("\\'", "'"), ('\\"', '"'), ("\\[", "["), ("\\]", "]"), ("\\$", "$"), ("\\_", "_"),
             ("\\*", AST)]:
    raw = raw.replace(a, b)

# Pandoc puts a blank line between table rows; close those up so each table is one block.
raw = re.sub(r"\n  -{10,}\n.*?\n  -{10,}\n",
             lambda m: re.sub(r"\n\s*\n", "\n", m.group(0)), raw, flags=re.S)

body_md, rest = raw.split("\n# Key Terms\n", 1)
terms_md, rest = rest.split("\n# Review Questions\n", 1)
review_md, refs_md = rest.split("\n# References\n", 1)

# ───────────────────────── helpers ─────────────────────────
def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def italics(s):
    return re.sub(r"(?<!\*)\*(?!\*)([^*]+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", s)

def slug(term):
    s = term.lower().replace("/", " ")
    s = re.sub(r"[^a-z0-9 -]", "", s)
    return "term-" + re.sub(r"[ -]+", "-", s).strip("-")

# Web addresses written in the prose become links (the visible text is unchanged).
LINK_RE = re.compile(r"(?<![\w/.])(youtube\.com/watch\?v=[\w-]+|onetonline\.org(?:/link/summary/[\d.-]*\d)?|"
                     r"ONETonline\.org|onetinterestprofiler\.org|miproximopaso\.org|MyNextMove\.org)")
def linkify(s):
    return LINK_RE.sub(lambda m: f'<a href="https://www.{m.group(1).lower() if "youtube" not in m.group(1) else m.group(1)}" '
                                 f'target="_blank" rel="noopener">{m.group(1)}</a>', s)

CLOSE_BTN = ('<button class="popup-close" onclick="event.stopPropagation();'
             'this.parentElement.classList.remove(\'active\')" aria-label="Close">×</button>')
OPEN_ATTRS = ('tabindex="0" onclick="togglePopup(this)" '
              'onkeydown="if(event.key===\'Enter\')togglePopup(this)"')

# ───────────────────────── glossary ─────────────────────────
GLOSS = {}   # lower term -> (term, definition)
for m in re.finditer(r"^\*\*(.+?):\*\*\s+(.+)$", terms_md, re.M):
    GLOSS[m.group(1).lower()] = (m.group(1), m.group(2).strip())

# ───────────────────────── references ─────────────────────────
ref_lines = [p.strip() for p in refs_md.strip().split("\n\n") if p.strip()]
REF_PREFIX = {
    "Aamodt1986": "Aamodt, M. G.",
    "Arvey1975": "Arvey, R. D.",
    "Ash1975": "Ash, R. A., & Edgell",
    "Bebchuk2004": "Bebchuk, L.",
    "Benson2019": "Benson, A.",
    "Bertrand2010": "Bertrand, M.",
    "Blau2017": "Blau, F. D.",
    "Bowles2007": "Bowles, H. R.",
    "Brannon1992": "Brannon, D.",
    "BC2010": "Broadcasting & Cable.",
    "Burleigh2026": "Burleigh, E.",
    "CalLab": "Cal. Lab. Code",
    "Cellar1989": "Cellar, D. F.",
    "Dierdorff2007": "Dierdorff, E. C.",
    "Doximity2026": "Doximity.",
    "EPI2026": "Economic Policy Institute.",
    "EPA1963": "Equal Pay Act of 1963",
    "Fine1971": "Fine, S. A.",
    "Flanagan1954": "Flanagan, J. C.",
    "Fleishman1992": "Fleishman, E. A.",
    "Gabaix2008": "Gabaix, X.",
    "Gonzalez2023": "Gonzalez, A.",
    "GrayMedia2026": "Gray Media.",
    "Holland1997": "Holland, J. L.",
    "Kugler2018": "Kugler, K. G.",
    "Levanon2009": "Levanon, A.",
    "Levine1980": "Levine, E. L., Ash, R. A., & Bennett",
    "Levine1983": "Levine, E. L., Ash, R. A., Hall",
    "Maurer2018": "Maurer, R.",
    "McCormick1972": "McCormick, E. J.",
    "Miller2016": "Miller, C. C.",
    "NCOD-nd": A("National Center for O*NET Development. (n.d.)"),
    "NCOD2024": A("National Center for O*NET Development. (2024)"),
    "NCOD2026": A("National Center for O*NET Development. (2026)"),
    "Naughton1988": "Naughton, T. J.",
    "ORC-nd": A("O*NET Resource Center."),
    "Peter1969": "Peter, L. J.",
    "Peterson2001": "Peterson, N. G.",
    "Pine1995": "Pine, D. E.",
    "Primoff1975": "Primoff, E. S.",
    "Raymark1997": "Raymark, P. H.",
    "Robbins2019": "Robbins, C.",
    "STS2026a": "Salary Transparent Street. (2026a",
    "STS2026b": "Salary Transparent Street. (2026b",
    "STS2026c": "Salary Transparent Street. (2026c",
    "Sanchez2012": "Sanchez, J. I.",
    "Schreier2015": "Schreier, J.",
    "Scripps2026": "Scripps News.",
    "Sears2015": "Sears, J.",
    "Stabile2024": "Stabile, A.",
    "Stuhlmacher1999": "Stuhlmacher, A. F.",
    "Surrette1990": "Surrette, M. A.",
    "BLS-nd": "U.S. Bureau of Labor Statistics. (n.d.)",
    "BLS2026a": "U.S. Bureau of Labor Statistics. (2026a",
    "BLS2026b": "U.S. Bureau of Labor Statistics. (2026b",
    "DOL-nd": "U.S. Department of Labor. (n.d.)",
    "DOL1991": "U.S. Department of Labor. (1991)",
    "Wrzesniewski2001": "Wrzesniewski, A.",
}
REF = {}
for k, pre in REF_PREFIX.items():
    hits = [r for r in ref_lines if r.startswith(pre)]
    assert len(hits) == 1, f"reference prefix {pre!r} matched {len(hits)}"
    REF[k] = hits[0]
unkeyed = [r for r in ref_lines if r not in REF.values()]
assert not unkeyed, f"references without a key: {unkeyed}"

def ref_html(r, popup=False):
    r = r.replace("--", "–")
    if popup:
        r = re.sub(r"\s+https://doi\.org/\S+$", "", r)
    return italics(esc(r))

# (match text in the Markdown, substring of it to wrap or None for all, [ref keys])
CITES = [
    ("(Maurer, 2018)", None, ["Maurer2018"]),
    ("(Gray Media, 2026)", None, ["GrayMedia2026"]),
    ("(Stabile, 2024)", None, ["Stabile2024"]),
    ("(Scripps News, 2026)", None, ["Scripps2026"]),
    ("(Sanchez & Levine, 2012)", None, ["Sanchez2012"]),
    ("(Peter & Hull, 1969)", None, ["Peter1969"]),
    ("(Benson et al., 2019)", None, ["Benson2019"]),
    ("(Schreier, 2015)", None, ["Schreier2015"]),
    ("(Naughton, 1988)", None, ["Naughton1988"]),
    ("(Wrzesniewski & Dutton, 2001)", None, ["Wrzesniewski2001"]),
    ("(Cellar et al., 1989; Surrette et al., 1990)", None, ["Cellar1989", "Surrette1990"]),
    ("(Pine, 1995)", None, ["Pine1995"]),
    ("(Dierdorff & Rubin, 2007)", None, ["Dierdorff2007"]),
    ("(Broadcasting & Cable, 2010)", None, ["BC2010"]),
    (A("(O*NET Resource Center, n.d.)"), None, ["ORC-nd"]),
    ("(Peterson et al., 2001)", None, ["Peterson2001"]),
    ("(U.S. Department of Labor, n.d.)", None, ["DOL-nd"]),
    (A("(National Center for O*NET Development, 2024)"), None, ["NCOD2024"]),
    (A("(National Center for O*NET Development, 2026)"), None, ["NCOD2026"]),
    (A("(National Center for O*NET Development, n.d.)"), None, ["NCOD-nd"]),
    ("(organizing information and following procedures; Holland, 1997)", "Holland, 1997)", ["Holland1997"]),
    ("(Sears, 2015)", None, ["Sears2015"]),
    ("(Primoff, 1975)", None, ["Primoff1975"]),
    ("(McCormick et al., 1972)", None, ["McCormick1972"]),
    ("(Ash & Edgell, 1975)", None, ["Ash1975"]),
    ("(Arvey & Begalla, 1975)", None, ["Arvey1975"]),
    ("(Fine & Wiley, 1971)", None, ["Fine1971"]),
    ("U.S. Department of Labor (1991)", None, ["DOL1991"]),
    ("(such as changing bedding; Brannon et al., 1992)", "Brannon et al., 1992)", ["Brannon1992"]),
    ("(Flanagan, 1954)", None, ["Flanagan1954"]),
    ("(Aamodt et al., 1986)", None, ["Aamodt1986"]),
    ("(Fleishman & Reilly, 1992)", None, ["Fleishman1992"]),
    ("(Raymark et al., 1997)", None, ["Raymark1997"]),
    ("(Levine et al., 1980, 1983)", None, ["Levine1980", "Levine1983"]),
    ("(Burleigh, 2026)", None, ["Burleigh2026"]),
    ("(Salary Transparent Street, 2026a; youtube.com/watch?v=ncIKKRINvEs)", "(Salary Transparent Street, 2026a", ["STS2026a"]),
    ("(Salary Transparent Street, 2026b; youtube.com/watch?v=b24T573yjao)", "(Salary Transparent Street, 2026b", ["STS2026b"]),
    ("(Salary Transparent Street, 2026c; youtube.com/watch?v=4gAmc8GPK0Q)", "(Salary Transparent Street, 2026c", ["STS2026c"]),
    ("(Gonzalez, 2023)", None, ["Gonzalez2023"]),
    ("(Doximity, 2026)", None, ["Doximity2026"]),
    ("(Economic Policy Institute, 2026)", None, ["EPI2026"]),
    ("(Gabaix & Landier, 2008)", None, ["Gabaix2008"]),
    ("(Bebchuk & Fried, 2004)", None, ["Bebchuk2004"]),
    ("(U.S. Bureau of Labor Statistics [BLS], 2026a)", None, ["BLS2026a"]),
    ("(BLS, n.d.)", None, ["BLS-nd"]),
    ("(BLS, 2026b)", None, ["BLS2026b"]),
    ("(Blau & Kahn, 2017)", None, ["Blau2017"]),
    ("(Bertrand et al., 2010)", None, ["Bertrand2010"]),
    ("(Levanon et al., 2009)", None, ["Levanon2009"]),
    ("(Miller, 2016)", None, ["Miller2016"]),
    ("(Stuhlmacher & Walters, 1999)", None, ["Stuhlmacher1999"]),
    ("(Bowles et al., 2007)", None, ["Bowles2007"]),
    ("(Kugler et al., 2018)", None, ["Kugler2018"]),
    ("(Cal. Lab. Code § 432.3)", None, ["CalLab"]),
    ("(Equal Pay Act of 1963)", None, ["EPA1963"]),
    ("(Robbins, 2019)", None, ["Robbins2019"]),
]
CITE_USE = {c[0]: 0 for c in CITES}
REF_USE = {k: 0 for k in REF}
CITE_RE = re.compile("|".join(re.escape(c[0]) for c in sorted(CITES, key=lambda c: -len(c[0]))))
CITE_BY = {c[0]: c for c in CITES}

def citation_span(display_html, keys):
    for k in keys:
        REF_USE[k] += 1
    label = "Reference" if len(keys) == 1 else "References"
    inner = " | ".join(ref_html(REF[k], popup=True) for k in keys)
    return (f'<span class="citation" {OPEN_ATTRS}>{display_html}<span class="popup-box" '
            f'role="tooltip">{CLOSE_BTN}<strong>{label}</strong>{inner}</span></span>')

USED_TERMS = set()
def keyterm_span(shown):
    key = shown.lower()
    term, definition = GLOSS[key]
    USED_TERMS.add(key)
    return (f'<span class="key-term" {OPEN_ATTRS}>{esc(shown)}<span class="key-term-icon">i</span>'
            f'<span class="popup-box" role="tooltip">{CLOSE_BTN}<strong>{esc(term)}</strong>'
            f'{italics(esc(definition))}<a class="glossary-link" href="#{slug(term)}" '
            f'onclick="event.stopPropagation()">View in glossary &rarr;</a></span></span>')

def inline(text):
    """Markdown inline -> HTML with citation and key-term popups and links."""
    holds = []
    def hold(h):
        holds.append(h)
        return f"\x00{len(holds)-1}\x00"
    def cite(m):
        match, wrap, keys = CITE_BY[m.group(0)]
        CITE_USE[match] += 1
        if wrap is None:
            return hold(citation_span(italics(esc(match)), keys))
        i = match.index(wrap)
        before, after = match[:i], match[i + len(wrap):]
        return hold(italics(esc(before)) + citation_span(italics(esc(wrap)), keys) + linkify(italics(esc(after))))
    text = CITE_RE.sub(cite, text)
    text = esc(text)
    def bold(m):
        inner = m.group(1)
        if inner.lower() in GLOSS and inner.lower() not in USED_TERMS:
            return hold(keyterm_span(html.unescape(inner)))
        return f"<strong>{inner}</strong>"
    text = re.sub(r"\*\*(.+?)\*\*", bold, text)
    text = italics(text)
    text = linkify(text)
    text = re.sub(r"\x00(\d+)\x00", lambda m: holds[int(m.group(1))], text)
    return text

# ───────────────────────── figures ─────────────────────────
# Manuscript figure number -> (image path, alt text, extra class). Page numbers follow page order and
# are checked against the manuscript's numbers (Chapter 2 adds no figures of its own yet).
FIGS = {
    "2.1": ("img/preemployment-planning.webp",
            "Flowchart titled Preemployment Planning with four steps connected by arrows: job analysis, job "
            "valuation, recruitment, and selection. Under job analysis: job description and job specification. "
            "Under job valuation: pay ranges.", ""),
    "2.2": ("img/wienermobile.webp",
            "Illustration of a giant hot dog on wheels parked at a sunny fair. A brand ambassador in a teal "
            "hijab, round glasses, and a red-and-yellow uniform laughs while handing a toy hot dog whistle to "
            "a lanky visitor with curly orange hair, who reaches for it openmouthed with delight. Around "
            "them, a girl cheers with both arms up, a shy boy hides behind a parent, a teenager checks a "
            "phone, and a grandmother shades her eyes from the sun.", ""),
    "2.3": ("img/job-description-anatomy.webp",
            "Sample one-page job description for Hotdogger (Wienermobile Brand Ambassador). Its eight sections, "
            "each marked by an icon and a teal label, are job title, summary, work activities, tools and "
            "equipment, work context, performance standards, compensation, and qualifications.", "figure-portrait"),
    "2.4": ("img/onet-summary.webp",
            "Screenshot of the O*NET OnLine summary report for Industrial-Organizational Psychologists, code "
            "19-3032.00, showing a Bright Outlook badge, a short description of the occupation, sample job "
            "titles, tabs for Summary, Details, Custom, Easy Read, Veterans, and Español, and the start of the "
            "task list.", ""),
    "2.5": ("img/onet-job-zone.webp",
            "Screenshot of the Job Zone section of the O*NET report for industrial-organizational psychologists, "
            "showing Job Zone Five: extensive preparation needed.", ""),
    "2.6": ("img/onet-wages.webp",
            "Screenshot of the Wages and Employment Trends section of the O*NET report for "
            "industrial-organizational psychologists, showing median wages and a projected growth rate much "
            "faster than average.", ""),
    "2.7": ("img/onet-interest-profiler.webp",
            "Screenshot of the O*NET Interest Profiler instructions, titled What would you enjoy doing at your "
            "dream job?, with five face icons for the answers strongly dislike, dislike, unsure, like, and "
            "strongly like.", "figure-narrow"),
    "2.8": ("img/fjas-written-comprehension.webp",
            "Vertical rating scale from 1 to 7 titled Written Comprehension: How much of this ability is needed "
            "to perform the job? Three anchors point to spots on the scale: read a highway sign near 1.5, "
            "understand an apartment lease near 4.5, and follow a repair manual for a missile guidance system "
            "near 6.5.", "figure-portrait"),
    "2.9": ("img/wage-trend-line.webp",
            "Scatterplot of job valuation points against hourly pay for four jobs. The tester (225 points, $20 an "
            "hour), artist (430 points, $32), and game designer (505 points, $38) sit on or near a straight wage "
            "trend line inside a shaded band labeled acceptable range. The coder (400 points, $52) sits well "
            "above the band, labeled above the line: paid more than its points predict.", ""),
}
HERO = ("img/hero-banner.webp",
        "Illustrated banner of a job analyst with a clipboard squinting through a magnifying glass, "
        "surrounded by four workers: a driver in a teal hijab waving and laughing beside a giant hot dog "
        "vehicle, a video game tester concentrating with tongue out at a controller, a sweaty theme park "
        "performer fanning their face with a brown bear costume head under one arm, and a barista with a "
        "sly half-smile steaming milk, with a city skyline, a Ferris wheel, and big clouds behind them.")
# Figures the manuscript doesn't mark, each placed before or after the paragraph that opens with `para`.
# Captions were written for the page (Ross to review). The images are scenes for visual interest.
EXTRA_FIGS = [
    dict(where="after", para="Peter and Hull meant it as a joke", src="img/peter-principle.webp", cls="",
         alt="Illustration of a gray-haired manager in a suit at a desk buried in paperwork and sticky notes, "
             "eyes squeezed shut and teeth gritted, one hand clutching their hair and the other holding a "
             "ringing phone at arm's length. Gold sales trophies line a shelf behind them. In the doorway, a "
             "bearded coworker in a beanie waits with arms crossed and an eyebrow raised, beside an anxious "
             "coworker clutching a stack of papers.",
         cap="The company's best salesperson, promoted to manager: a job that calls for a completely different set "
             "of skills."),
    dict(where="after", para="Analysts usually interview several incumbents", src="img/analyst-interview.webp", cls="",
         alt="Illustration of a job analyst with curly hair and a mustache listening hard, pen to lips, at a "
             "folding table in a parking lot, while a brand ambassador in a teal hijab and a red-and-yellow "
             "uniform describes the job with wide, animated gestures. Behind them, beside a giant hot dog "
             "vehicle, a second ambassador yawns over a coffee cup and a supervisor checks a wristwatch with a "
             "skeptical look.",
         cap="Interviewing a Hotdogger. The analyst will talk with other Hotdoggers and their supervisor too, since "
             "one person's account of a job can be incomplete."),
    dict(where="after", para="In the participation method", src="img/undercover-boss.webp", cls="",
         alt="Illustration of a disguised executive, an older woman with gray curls, red glasses, and an "
             "obvious fake mustache, grimacing in panic as a tray of drinks spills at a fast-food "
             "drive-through window, a silk tie peeking out from the uniform collar. A young coworker with locs "
             "steadies the tray with an amused smirk, and a silver-haired driver waits outside, chin in hand, "
             "utterly unimpressed.",
         cap="A few days on the front line can teach an executive a lot about a job, starting with how hard it is."),
    dict(where="after", para="Want to know what a job really involves", src="img/onet-discovery.webp", cls="",
         alt="Illustration of an instructor excitedly aiming a laser pointer at a projection screen that shows "
             "a grid of occupation icons, including a stethoscope, hard hat, paintbrush, laptop, chef's hat, "
             "gavel, wrench, microscope, guitar, and airplane. In front, one student gasps with a hand over "
             "their mouth, another points eagerly at an icon, and an older student frowns thoughtfully over a "
             "laptop, while behind them one student dozes and another scrolls a phone.",
         cap="O*NET describes roughly 900 occupations, from surgeons to chefs to airline pilots, and anyone can use "
             "it for free."),
    dict(where="after", para="Landing this job is notoriously difficult", src="img/character-performer.webp", cls="",
         alt="Illustration of a costumed performer dressed as a friendly raccoon in a cap, goggles, and teal "
             "vest, kneeling to sign a starstruck little girl's autograph book at a sunny amusement park with "
             "a Ferris wheel and a carousel. Behind a velvet rope, an elderly man mops his brow with a "
             "handkerchief, a parent with a prosthetic leg squints into the sun while fanning with a park map, "
             "and a teenager stands with arms crossed.",
         cap="Signing an autograph in a giant furry glove, in character, in the summer heat, is harder than it looks."),
    dict(where="after", para="How long would it take you", src="img/paq-scroll.webp", cls="",
         alt="Illustration of an office worker in a wheelchair slumped back at a desk, jaw dropped and the "
             "pencil slipping from their fingers, as an enormously long questionnaire full of checkboxes and "
             "rating bubbles unrolls off the desk, across the floor, out the door, and down a long hallway, "
             "while the sun sets outside the window.",
         cap="With 194 items to rate, the PAQ is thorough, but it is not quick."),
    dict(where="after", para="For the Disney performer job, one incident", src="img/critical-incident-hug.webp", cls="",
         alt="Illustration of the raccoon character performer kneeling to hug a beaming boy in a wheelchair at "
             "an amusement park. Nearby, a man with locs presses a hand to his chest with tears in his eyes, a "
             "stern silver-haired woman dabs a tear with a handkerchief, guests film on their phones, and a "
             "little girl pouts with arms crossed.",
         cap="One moment like this can become a critical incident: a concrete example of what separates a great "
             "performer from an average one."),
    dict(where="after", para="Since 2022, Hannah Williams", src="img/street-interview.webp", cls="",
         alt="Illustration of a street interviewer with curly hair and a mustache eagerly holding a microphone "
             "out to a nurse in teal scrubs, who laughs sheepishly with a hand behind her head, on a busy city "
             "sidewalk. An older camera operator with gray curls squints into the viewfinder, a chef hurries "
             "past with an annoyed glance, and a bearded construction worker in a hard hat and safety vest "
             "cranes to see.",
         cap="Street interviews about pay give viewers a rare look at what people in different jobs actually earn."),
    dict(where="after", para="In December 2023, Shohei Ohtani", src="img/ballplayer-vs-surgeon.webp", cls="",
         alt="Illustration of a giant brass balance scale in a city plaza. A smug baseball player blowing a "
             "bubble-gum bubble lounges on a huge heap of money bags that pins one pan to the ground, while a "
             "neurosurgeon in scrubs and surgical loupes sits on a few money bags in the raised pan, "
             "scratching their head in confusion.",
         cap="Run both jobs through a point system and the neurosurgeon wins easily. The market pays the ballplayer "
             "far more anyway."),
    dict(where="after", para="There are 2 broadly different approaches", src="img/equal-pay.webp", cls="",
         alt="Illustration of two construction workers in matching hard hats and safety vests holding tablets "
             "at a building site. A bearded man holds up a paycheck so long it unrolls to the ground and "
             "glances over with a guilty grimace, while an older woman with gray curls and round glasses holds "
             "a much shorter one and gives him a flat, unimpressed side-eye.",
         cap="Same job, same site, same tools, different paychecks. Unless a legitimate factor such as seniority "
             "explains the difference, the Equal Pay Act makes this illegal."),
]

# Figures are numbered in page order (manuscript figures and EXTRA_FIGS together). Each figure first gets a
# marker; after the page is built, markers become page numbers and the prose's references to manuscript
# numbers ("Figure 2.4", "Figures 2.4–2.7") are rewritten to match.
fig_count = 0
def fig_markup(key, src, alt, cap_html, cls, ind):
    klass = f"textbook-figure {cls}".strip()
    return (f'{ind}<figure class="{klass}">\n{ind}  <img src="{src}" alt="{esc(A(alt))}">\n'
            f'{ind}  <figcaption><strong>Figure \x01{key}\x01.</strong> {cap_html}</figcaption>\n{ind}</figure>')

def figure_html(num, cap_md, ind):
    global fig_count
    fig_count += 1
    src, alt, cls = FIGS[num]
    return fig_markup("m" + num, src, alt, inline(cap_md), cls, ind)

def extra_figs(where, para, ind):
    for f in [f for f in EXTRA_FIGS if f["where"] == where and para.startswith(f["para"])]:
        EXTRA_FIGS.remove(f)
        out.append(fig_markup("x" + f["src"], f["src"], f["alt"], inline(A(f["cap"])), f["cls"], ind))
        out.append("")

def renumber_figures(page):
    order = re.findall(r"\x01(.+?)\x01", page)
    num = {k: f"{CH}.{i}" for i, k in enumerate(order, 1)}
    ms = {k[1:]: v for k, v in num.items() if k.startswith("m")}
    page = re.sub(r"Figures (\d+\.\d+)–(\d+\.\d+)", lambda m: f"Figures {ms[m[1]]}–{ms[m[2]]}", page)
    page = re.sub(r"Figure (\d+\.\d+)\b", lambda m: f"Figure {ms[m[1]]}", page)
    return re.sub(r"\x01(.+?)\x01", lambda m: num[m[1]], page)

# ───────────────────────── tables ─────────────────────────
TABLE_COUNT = 0
def table_html(num, title, tb, note, ind):
    global TABLE_COUNT
    TABLE_COUNT += 1
    assert num == f"{CH}.{TABLE_COUNT}", f"table {num} out of order"
    lines = tb.split("\n")
    rule_i = next(k for k, l in enumerate(lines) if k > 0 and re.fullmatch(r"\s*-+(\s+-+)+\s*", l))
    starts = [m.start() for m in re.finditer(r"-+", lines[rule_i])]
    def cells(line):
        return [line[starts[j]:(starts[j + 1] if j + 1 < len(starts) else None)].strip() for j in range(len(starts))]
    head = cells(lines[rule_i - 1])
    rows = [cells(l) for l in lines[rule_i + 1:] if l.strip() and not re.fullmatch(r"\s*-+\s*", l)]
    tid = f"table{CH}-{TABLE_COUNT}-caption"
    h = [f'{ind}<div class="table-wrap" role="region" aria-labelledby="{tid}" tabindex="0">',
         f'{ind}  <table aria-describedby="{tid}">',
         f'{ind}    <caption id="{tid}"><strong>Table {num}.</strong> {inline(title)}</caption>',
         f'{ind}    <thead><tr>' + "".join(f'<th scope="col">{inline(c)}</th>' for c in head) + "</tr></thead>",
         f"{ind}    <tbody>"]
    h += [f"{ind}      <tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows]
    h += [f"{ind}    </tbody>", f"{ind}  </table>", f"{ind}</div>"]
    if note:
        h.append(f'{ind}<p class="table-note">{inline(note)}</p>')
    return "\n".join(h)

# ───────────────────────── MCQs ─────────────────────────
MCQS = json.load(open(MCQ_JSON, encoding="utf-8"))
MCQ_AFTER = {}
for q in MCQS:
    MCQ_AFTER.setdefault(q["after"], []).append(q)

def js_attr(s):
    s = s.replace("\\", "\\\\").replace("'", "\\'")
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")

def mcq_html(q):
    n = q["n"]; qid = f"q{n}"
    opts = "\n".join(
        f'        <div class="answer-option" onclick="selectMCQ(this,\'{qid}\')" role="button" tabindex="0">'
        f'<span class="answer-letter">{L}</span><span>{italics(esc(o))}</span></div>'
        for L, o in zip("ABCD", q["options"]))
    return f'''      <div class="question-block" role="region" aria-label="Practice question {n}">
        <div class="question-type-label">Multiple Choice</div>
        <p class="question-text">{italics(esc(q["stem"]))}</p>
        <div class="mcq-options" id="{qid}">
{opts}
        </div>
        <button class="submit-btn" onclick="submitMCQ('{qid}','{q["answer"]}','{js_attr(q["explanation"])}')">Submit</button>
        <div class="explanation-box" id="{qid}-exp"></div>
      </div>'''

SUBIDS = {A(k): v for k, v in {
    "How Would You Hire Someone to Drive a Giant Hot Dog?": "s1-hotdogger",
    "Why Job Analysis Matters": "s1-why",
    "The Personnel Products": "s1-products",
    "Who Does the Analysis?": "s2-who",
    "Interviews": "s2-interviews",
    "Surveys and Task Inventories": "s2-surveys",
    "Job Diaries": "s2-diaries",
    "Observation": "s2-observation",
    "Participation": "s2-participation",
    "Existing Data": "s2-existing",
    "What's on ONETonline.org": "s3-onet-site",
    "How O*NET Gets Its Data": "s3-onet-data",
    "A Walkthrough: Industrial-Organizational Psychologists": "s3-walkthrough",
    "O*NET for Career Explorers": "s3-careers",
    "The Job Element (KSAOs) Method": "s4-ksaos",
    "The Position Analysis Questionnaire": "s4-paq",
    "Functional Job Analysis": "s4-fja",
    "The Critical Incidents Technique": "s4-cit",
    "Other Techniques": "s4-other",
    "Choosing a Method": "s4-choosing",
    "Compensable Factors and the Point Method": "s5-points",
    "Internal and External Equity": "s5-equity",
    "The Gender Pay Gap and Comparable Worth": "s5-pay-gap",
}.items()}

# ───────────────────────── body ─────────────────────────
blocks = [b.strip() for b in body_md.strip().split("\n\n") if b.strip()]
out, toc = [], []
open_sec = open_sub = None
list_buf, list_type = [], None
SECTIONS = []
LIST_ITEM = re.compile(r"^(- |\d+\.\s+)")

def cur_ind():
    return "      " if open_sub else "    " if open_sec else "  "

def flush_list():
    global list_buf, list_type
    if list_buf:
        ind = cur_ind()
        out.append(f"{ind}<{list_type}>")
        for text, kids in list_buf:
            if kids:
                out.append(f"{ind}  <li>{inline(text)}")
                out.append(f"{ind}    <ul>")
                out.extend(f"{ind}      <li>{inline(k)}</li>" for k in kids)
                out.append(f"{ind}    </ul>")
                out.append(f"{ind}  </li>")
            else:
                out.append(f"{ind}  <li>{inline(text)}</li>")
        out.append(f"{ind}</{list_type}>")
        out.append("")
        list_buf, list_type = [], None

def add_list(block):
    global list_type
    kind = "ol" if re.match(r"^\d", block) else "ul"
    if list_type and kind != list_type:
        flush_list()
    list_type = kind
    for line in block.split("\n"):
        if re.match(r"^\s{2,}- ", line):
            list_buf[-1][1].append(line.strip()[2:].strip())
        elif LIST_ITEM.match(line):
            list_buf.append((LIST_ITEM.sub("", line).strip(), []))
        else:
            raise SystemExit(f"unhandled list line: {line[:60]}")

def close_sub():
    global open_sub
    flush_list()
    if open_sub:
        for q in MCQ_AFTER.pop(open_sub, []):
            out.append(""); out.append(mcq_html(q))
        out.append("    </section>")
        open_sub = None

def close_sec():
    global open_sec
    close_sub()
    if open_sec:
        out.append("  </section>"); out.append("")
        open_sec = None

def take(prefix):
    """Consume the next block if it starts with prefix; return its text after the prefix."""
    global i
    if i < len(blocks) and blocks[i].startswith(prefix):
        i += 1
        return blocks[i - 1][len(prefix):].strip()
    return None

out.append("  <!-- ─── INTRODUCTION ─── -->")
i = 0
while i < len(blocks):
    b = blocks[i]; i += 1
    if b.startswith("# "):
        close_sec()
        n, title = re.match(r"# (\d+) (.+)", b).groups()
        sid = f"section{n}"; num = f"{CH}.{n}"
        SECTIONS.append((sid, num, title))
        toc.append(f'    <li><a href="#{sid}">{num} {esc(title)}</a></li>')
        out.append(f"  <!-- ─── SECTION {n}: {title.upper()} ─── -->")
        out.append(f'  <section id="{sid}">')
        out.append(f'    <h1><span class="section-num">{num}</span> {esc(title)}</h1>')
        out.append("")
        open_sec = sid
        continue
    if b.startswith("## "):
        close_sub()
        title = re.sub(r"^## \d+\.\d+ ", "", b)
        sid = SUBIDS[title]
        toc.append(f'    <li><a href="#{sid}" class="sub">{esc(title)}</a></li>')
        out.append(f'    <section id="{sid}">')
        out.append(f"      <h2>{esc(title)}</h2>")
        out.append("")
        open_sub = sid
        continue
    if LIST_ITEM.match(b):
        add_list(b)
        continue
    flush_list()
    ind = cur_ind()
    fm = re.match(r"\*\*Figure (\d+\.\d+) \(placeholder\):\*\*", b)
    if fm:                                   # placeholder paragraph, then its caption paragraph
        cap = take("*Caption:*")
        assert cap, f"figure {fm.group(1)} has no caption"
        out.append(figure_html(fm.group(1), cap, ind)); out.append("")
        continue
    if b.startswith("!["):                   # embedded screenshot, then "**Figure N:** description", then caption
        dm = re.match(r"\*\*Figure (\d+\.\d+):\*\*\s*(.+)", blocks[i], re.S)
        assert dm, f"image without a figure line: {blocks[i][:60]}"
        i += 1
        cap = take("*Caption:*")
        text = dm.group(2).strip() + (" " + cap if cap else "")
        out.append(figure_html(dm.group(1), text, ind)); out.append("")
        continue
    tm = re.match(r"\*\*Table (\d+\.\d+): (.+)\*\*$", b)
    if tm:                                   # title, table, then an optional Note or Source line
        tb = blocks[i]; i += 1
        note = None
        if i < len(blocks) and re.match(r"\*(Note|Source):\*", blocks[i]):
            note = blocks[i]; i += 1
        out.append(table_html(tm.group(1), tm.group(2), tb, note, ind)); out.append("")
        continue
    cm = re.match(r"\*\*Callout: (.+?)\*\*\s*(.*)", b, re.S)
    if cm:
        out.append(f'{ind}<aside class="fact-box">')
        out.append(f'{ind}  <p><strong class="fact-label">{esc(cm.group(1))}</strong> {inline(cm.group(2))}</p>')
        out.append(f"{ind}</aside>")
        out.append("")
        continue
    if b.startswith(">") or b.lstrip().startswith("---"):
        raise SystemExit(f"unhandled block: {b[:60]}")
    extra_figs("before", b, ind)
    out.append(f"{ind}<p>{inline(b)}</p>")
    out.append("")
    extra_figs("after", b, ind)
close_sec()
assert not MCQ_AFTER, f"MCQs not placed: {list(MCQ_AFTER)}"
assert fig_count == len(FIGS), f"{fig_count} figures placed, {len(FIGS)} defined"
assert not EXTRA_FIGS, f"extra figures not placed: {[f['para'] for f in EXTRA_FIGS]}"

# ───────────────────────── back matter ─────────────────────────
rq = re.findall(r"^\d+\.\s+(.+)$", review_md, re.M)
GROUPS = [("section1", [1, 2, 3]), ("section2", [4, 5]), ("section3", [6]),
          ("section4", [7, 8, 9, 10]), ("section5", [11, 12, 13, 14])]
assert len(rq) == 14 and sum(len(n) for _, n in GROUPS) == 14
sec_by_id = {s[0]: s for s in SECTIONS}
sg = ['  <!-- ─── STUDY GUIDE ─── -->',
      '  <section class="study-guide-section" id="study-guide">',
      '    <h2 class="study-guide-title">Study Guide</h2>',
      '    <p class="study-guide-intro">After reading this chapter, you should be able to answer each of the '
      'questions below. Use your own words where possible, and support your answers with examples from the chapter.</p>']
for sid, nums in GROUPS:
    _, num, title = sec_by_id[sid]
    sg.append("")
    sg.append(f'    <h3><span class="section-num">{num}</span> {esc(title)}</h3>')
    start = f' start="{nums[0]}"' if nums[0] != 1 else ""
    sg.append(f'    <ol class="study-guide-list"{start}>')
    sg.extend(f"      <li>{inline(rq[n-1])}</li>" for n in nums)
    sg.append("    </ol>")
sg.append("  </section>")

gl = ['  <!-- ─── KEY TERMS ─── -->',
      '  <section class="glossary-section" id="glossary">',
      '    <h2 class="glossary-title">Key Terms</h2>',
      '    <dl class="glossary-list">']
for key in sorted(GLOSS):
    term, d = GLOSS[key]
    gl.append(f'      <div class="g-term"><dt id="{slug(term)}">{esc(term)}</dt><dd>{italics(esc(d))}</dd></div>')
gl += ["    </dl>", "  </section>"]

rf = ['  <!-- ─── REFERENCES ─── -->',
      '  <section class="references-section" aria-label="References">',
      '    <h2 class="references-title">References</h2>',
      '    <ol class="references-list">']
rf += [f"      <li>{ref_html(r)}</li>" for r in ref_lines]
rf += ["    </ol>", "  </section>"]

# Image credits: one line for the ChatGPT images, then only the exceptions.
CREDITS_NOTE = "All images within this textbook were created with ChatGPT unless stated otherwise."
CREDITS = [
    ("Figures 2.4–2.7", A("Screenshots from O*NET OnLine and the O*NET Interest Profiler by the U.S. Department "
                          "of Labor, Employment and Training Administration (USDOL/ETA). Used under the CC BY 4.0 "
                          "license.")),
    ("Figure 2.9", "Chart drawn with Python (matplotlib) from the data in Table 2.8."),
]
cr = ['  <!-- ─── IMAGE CREDITS ─── -->',
      '  <section class="references-section image-credits" id="image-credits" aria-label="Image Credits">',
      '    <h2 class="references-title">Image Credits</h2>',
      f'    <p class="image-credits-note">{esc(CREDITS_NOTE)}</p>',
      '    <ul class="references-list">']
cr += [f"      <li><strong>{label}.</strong> {esc(text)}</li>" for label, text in CREDITS]
cr += ["    </ul>", "  </section>"]

toc.append('    <li><a href="#study-guide">Study Guide</a></li>')
toc.append('    <li><a href="#glossary">Key Terms</a></li>')

# ───────────────────────── page ─────────────────────────
page = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Chapter {CH} — {CH_TITLE} · {BOOK}</title>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../assets/style.css">
  <link rel="icon" type="image/x-icon" href="../assets/img/favicon/favicon.ico">
  <link rel="icon" type="image/png" sizes="32x32" href="../assets/img/favicon/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="../assets/img/favicon/favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="../assets/img/favicon/apple-touch-icon.png">
  <link rel="manifest" href="../assets/img/favicon/site.webmanifest">
</head>
<body>

<div class="nav-overlay" id="navOverlay" onclick="closeNav()"></div>

<nav class="nav-panel" id="navPanel" aria-label="Chapter navigation">
  <div class="nav-book-title">{BOOK}</div>
  <div class="nav-chapter-label">Ch. {CH} · {CH_TITLE}</div>
  <a href="../index.html" class="nav-btn home">⌂ Back to Home</a>
  <div class="nav-btn-row">
    <a href="../toc.html" class="nav-btn">☰ Full TOC</a>
    <a href="../author.html" class="nav-btn">👤 Author</a>
  </div>
  <div class="nav-btn-row">
    <a href="{PREV_HREF}" class="nav-btn">← Prev Chapter</a>
    <a href="{NEXT_HREF}" class="nav-btn primary">Next Chapter →</a>
  </div>
  <hr class="nav-divider">
  <div class="nav-section-label">In This Chapter</div>
  <ul class="nav-toc" id="tocList">
{chr(10).join(toc)}
  </ul>
  <hr class="nav-divider">
  <div class="nav-utility-row">
    <button onclick="window.print()" class="nav-btn" style="flex:1">🖨 Print</button>
    <button onclick="downloadPDF()" class="nav-btn" style="flex:1">⬇ PDF</button>
  </div>
</nav>

<button class="menu-btn" id="menuBtn" onclick="toggleNav()" aria-label="Open navigation menu">
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round">
    <line x1="3" y1="6" x2="21" y2="6"/>
    <line x1="3" y1="12" x2="21" y2="12"/>
    <line x1="3" y1="18" x2="21" y2="18"/>
  </svg>
</button>

<main class="content-wrapper">

  <div class="title-bar">{BOOK_BAR}</div>

  <header class="chapter-hero">
    <div class="hero-chapter-num">Chapter {CH}</div>
    <h1 class="chapter-title">{CH_TITLE}</h1>
    <p class="chapter-subtitle">{esc(SUBTITLE)}</p>
  </header>

  <nav class="chapter-resources" aria-label="Chapter resources"><a class="resource-link" href="#study-guide">📝 Study Guide</a><a class="resource-link" href="#glossary">🔑 Key Terms</a></nav>

  <figure class="textbook-figure">
    <img src="{HERO[0]}" alt="{esc(HERO[1])}">
  </figure>

{chr(10).join(out)}
{chr(10).join(sg)}

{chr(10).join(gl)}

{chr(10).join(rf)}

{chr(10).join(cr)}

</main>

<footer class="site-footer">
  <div class="site-footer-inner">
    <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener">
      <img src="https://licensebuttons.net/l/by-nc-sa/4.0/88x31.png" alt="Creative Commons BY-NC-SA 4.0" class="cc-badge">
    </a>
    <p class="cc-text"><strong>{BOOK}</strong> by Dr. Ross Avilla is licensed under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener">CC BY-NC-SA 4.0</a>. Free to share and adapt for non-commercial purposes with attribution.</p>
  </div>
</footer>

<script src="../assets/textbook.js"></script>
</body>
</html>
'''
page = renumber_figures(page.replace(AST, "*"))
assert "\x00" not in page and "\x01" not in page
open(OUT, "w", encoding="utf-8").write(page)

# ───────────────────────── report ─────────────────────────
print("sections:", [s[1] for s in SECTIONS])
print("citations unused:", [k for k, v in CITE_USE.items() if v == 0])
print("references never cited:", [k for k, v in REF_USE.items() if v == 0])
print("glossary terms not bolded in body:", sorted(t.replace(AST, "*") for t in set(GLOSS) - USED_TERMS))
plain = re.sub(r'<span class="citation".*?</span></span>', "", page.split("<!-- ─── STUDY GUIDE")[0], flags=re.S)
plain = re.sub(r'<span class="key-term".*?</span></span>', "", plain, flags=re.S)
left = re.findall(r"\([^()<>]*\b(?:1[89]\d\d|20\d\d|n\.d\.)[^()<>]*\)", plain)
print("unlinked year parentheticals:", left)
print("figures:", page.count('<figure class="textbook-figure'), " tables:", page.count("<table"),
      " mcqs:", page.count('class="question-block"'), " key terms:", page.count('class="key-term"'),
      " citations:", page.count('class="citation"'), " links:", page.count('target="_blank" rel="noopener">') - 2)
