#!/usr/bin/env python3
"""Build chapter01.html for the I/O Psychology textbook from the pandoc Markdown of the
final .docx. Prose is carried over verbatim; this script only adds markup (key-term and
citation popups, figures, the callout box, MCQs, study guide, glossary, references)."""
import re, sys, html, json

SRC = sys.argv[1]   # pandoc markdown
OUT = sys.argv[2]   # chapter01.html

BOOK = "Industrial/Organizational Psychology"
BOOK_BAR = '<span class="tb-full">Industrial/<wbr>Organizational Psychology</span><span class="tb-short">I/O Psychology</span>'
CH = 1
CH_TITLE = "What Is I/O Psychology?"
SUBTITLE = ("Why are some jobs miserable and others great, and how do you measure "
            "what people actually do at work?")

raw = open(SRC, encoding="utf-8").read()
for a, b in [("\\'", "'"), ('\\"', '"'), ("\\[", "["), ("\\]", "]"), ("\\$", "$")]:
    raw = raw.replace(a, b)
# Mechanical typo fix in the final draft: doubled period after a closing quote.
raw = raw.replace('feeling.”.', 'feeling.”')
# Word fix approved by Ross (Dec 17, 2026): "forbearers" -> "forebears" (Section 1.5, quiz shows).
assert raw.count('forbearers') == 1
raw = raw.replace('forbearers', 'forebears')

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
    "APA-nd": "American Psychological Association. (n.d.)",
    "Autonomy2024": "Autonomy. (2024)",
    "Barrero2023": "Barrero, J. M.",
    "Barrick1991": "Barrick, M. R.",
    "Bloomberg2025": "Bloomberg News.",
    "Briner2011": "Briner, R. B.",
    "CampbellDT1979": "Campbell, D. T.",
    "CampbellWilmot2018": "Campbell, J. P.",
    "CFPB2016": "Consumer Financial Protection Bureau.",
    "Dennis1984": "Dennis, P. M.",
    "Duren2026": "Duren, J. R.",
    "Gilbreth1911": "Gilbreth, F. B.",
    "Goodhart1975": "Goodhart, C. A. E.",
    "Greenhaus1985": "Greenhaus, J. H.",
    "Griggs1971": "*Griggs v. Duke Power Co.*",
    "Harrell1992": "Harrell, T. W.",
    "Judge1993": "Judge, T. A.",
    "Landsberger1958": "Landsberger, H. A.",
    "Landy1980": "Landy, F. J.",
    "Levitt2011": "Levitt, S. D.",
    "Lewis2023": "Lewis, K.",
    "Lowry1940": "Lowry, S. M.",
    "Mayo1933": "Mayo, E.",
    "Meister1999": "Meister, D.",
    "DCWP2023": "New York City Department of Consumer",
    "OSS1948": "OSS Assessment Staff.",
    "Pilcher2016": "Pilcher, J.",
    "Roethlisberger1939": "Roethlisberger, F. J.",
    "Rynes2002": "Rynes, S. L., Colbert",
    "Rynes2007": "Rynes, S. L., Giluk",
    "Schmidt1998": "Schmidt, F. L.",
    "Schneider2019": "Schneider, D.",
    "Skinner1971": "Skinner, B. F.",
    "SIOP-nd": "Society for Industrial and Organizational Psychology. (n.d.)",
    "SIOP2016": "Society for Industrial and Organizational Psychology. (2016)",
    "SIOP2023": "Society for Industrial and Organizational Psychology. (2023)",
    "Stajkovic1997": "Stajkovic, A. D.",
    "Strathern1997": "Strathern, M.",
    "Taylor1911": "Taylor, F. W.",
    "Thornton1982": "Thornton, G. C.",
    "Tippins2006": "Tippins, N. T.",
    "Uniform1978": "Uniform Guidelines",
    "BLS2026": "U.S. Bureau of Labor Statistics.",
    "DOJ2020": "U.S. Department of Justice.",
    "Vann2003": "Vann, M. G.",
    "Vinchur2011": "Vinchur, A. J.",
    "Wilson2023": "Wilson, M.",
    "Wrege1974": "Wrege, C. D.",
    "Yerkes1921": "Yerkes, R. M.",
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
    ("(American Psychological Association, n.d.)", None, ["APA-nd"]),
    ("U.S. Bureau of Labor Statistics (2026)", None, ["BLS2026"]),
    ("(Judge & Watanabe, 1993)", None, ["Judge1993"]),
    ("(Meister, 1999)", None, ["Meister1999"]),
    ("(Society for Industrial and Organizational Psychology [SIOP], 2016)", None, ["SIOP2016"]),
    ("(Briner & Rousseau, 2011)", None, ["Briner2011"]),
    ("Campbell and Wilmot (2018)", None, ["CampbellWilmot2018"]),
    ("(SIOP, n.d.)", None, ["SIOP-nd"]),
    ("(Rynes et al., 2007)", None, ["Rynes2007"]),
    ("Rynes, Colbert, and Brown (2002)", None, ["Rynes2002"]),
    ("(Bloomberg News, 2025)", None, ["Bloomberg2025"]),
    ("(Duren, 2026)", None, ["Duren2026"]),
    ("(Levitt & List, 2011)", None, ["Levitt2011"]),
    ("(Roethlisberger & Dickson, 1939)", None, ["Roethlisberger1939"]),
    ("(Mayo, 1933; Roethlisberger & Dickson, 1939)", None, ["Mayo1933", "Roethlisberger1939"]),
    ("(Mayo, 1933)", None, ["Mayo1933"]),
    ("Mayo (1933)", None, ["Mayo1933"]),
    ("(Landsberger, 1958)", None, ["Landsberger1958"]),
    ("(Goodhart, 1975)", None, ["Goodhart1975"]),
    ("(Strathern, 1997, p. 308)", None, ["Strathern1997"]),
    ("(Vann, 2003)", None, ["Vann2003"]),
    ("(Pilcher, 2016)", None, ["Pilcher2016"]),
    ("(Consumer Financial Protection Bureau [CFPB], 2016)", None, ["CFPB2016"]),
    ("(U.S. Department of Justice, 2020)", None, ["DOJ2020"]),
    ("(Wilson, 2023)", None, ["Wilson2023"]),
    ("(Campbell, 1979)", None, ["CampbellDT1979"]),
    ("(Schneider & Harknett, 2019)", None, ["Schneider2019"]),
    ("(Lewis et al., 2023)", None, ["Lewis2023"]),
    ("(Autonomy, 2024)", None, ["Autonomy2024"]),
    ("(Taylor, 1911)", None, ["Taylor1911"]),
    ("(Wrege & Perroni, 1974)", None, ["Wrege1974"]),
    ("(Gilbreth, 1911; Lowry et al., 1940)", None, ["Gilbreth1911", "Lowry1940"]),
    ("(Yerkes, 1921)", None, ["Yerkes1921"]),
    ("(Dennis, 1984)", None, ["Dennis1984"]),
    ("(Harrell, 1992)", None, ["Harrell1992"]),
    ("(OSS Assessment Staff, 1948)", None, ["OSS1948"]),
    ("(Thornton & Byham, 1982)", None, ["Thornton1982"]),
    ("(SIOP; Vinchur & Koppes, 2011)", "Vinchur & Koppes, 2011)", ["Vinchur2011"]),
    ("(*Griggs v. Duke Power Co.*, 1971)", None, ["Griggs1971"]),
    ("Uniform Guidelines on Employee Selection Procedures (1978)", None, ["Uniform1978"]),
    ("*Beyond Freedom and Dignity* (1971)", "(1971)", ["Skinner1971"]),
    ("(Stajkovic & Luthans, 1997)", None, ["Stajkovic1997"]),
    ("(Landy & Farr, 1980)", None, ["Landy1980"]),
    ("(Greenhaus & Beutell, 1985)", None, ["Greenhaus1985"]),
    ("(Barrick & Mount, 1991; Schmidt & Hunter, 1998)", None, ["Barrick1991", "Schmidt1998"]),
    ("(Tippins et al., 2006)", None, ["Tippins2006"]),
    ("(Barrero et al., 2023)", None, ["Barrero2023"]),
    ("(SIOP, 2023)", None, ["SIOP2023"]),
    ("(New York City Department of Consumer and Worker Protection [DCWP], 2023)", None, ["DCWP2023"]),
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
    """Markdown inline -> HTML with citation and key-term popups."""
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
        return hold(italics(esc(before)) + citation_span(italics(esc(wrap)), keys) + italics(esc(after)))
    text = CITE_RE.sub(cite, text)
    text = esc(text)
    def bold(m):
        inner = m.group(1)
        if inner.lower() in GLOSS and inner.lower() not in USED_TERMS:
            return hold(keyterm_span(html.unescape(inner)))
        return f"<strong>{inner}</strong>"
    text = re.sub(r"\*\*(.+?)\*\*", bold, text)
    text = italics(text)
    text = re.sub(r"\x00(\d+)\x00", lambda m: holds[int(m.group(1))], text)
    return text

# ───────────────────────── figures, callout, MCQs ─────────────────────────
FIGS = {
    "1.1": ("img/i-and-o.webp",
            "Two-column graphic titled The I and the O. The Industrial (Personnel) column lists selection, "
            "training, and performance evaluation. The Organizational column lists motivation, satisfaction, "
            "leadership, teams, and decision making."),
    "1.2": ("img/hawthorne-relay-room.webp",
            "Photo re-creation of five women in 1920s work dresses assembling telephone relays at a long "
            "workbench in a factory test room. One works intently with tweezers, two share a laugh, one glances "
            "warily over her shoulder, and one squints skeptically at a finished relay held up to the light, "
            "while a man in a three-piece suit stands behind them taking notes on a clipboard."),
    "1.3": ("img/hanoi-rat-bounty.webp",
            "Photo re-creation of a tailless rat with a healed stub trotting along a dusty street in colonial "
            "Hanoi around 1902, past a resting rickshaw puller and a woman carrying baskets on a shoulder pole, "
            "beside a weathered wall poster that reads 1 cent per rat tail."),
    "1.4": ("img/five-step-process.webp",
            "Flowchart of five steps: identify the problem, collect data, develop solutions with an "
            "implementation plan, implement and collect more data, and present to the company, with an arrow "
            "looping from the last step back to the first."),
    "1.5": ("img/io-timeline.webp",
            "Horizontal timeline titled A Century of I/O Psychology, with 13 milestones from Taylor's "
            "Principles of Scientific Management in 1911 to New York City's AI hiring law in 2023."),
}
HERO = ("img/hero-banner.webp",
        "Banner photo of a busy shared workspace in a converted warehouse: a warehouse worker in a safety "
        "vest scans a package, a flustered barista balances a tray of wobbling coffee cups, an office "
        "worker squints, baffled, at a laptop, and a team at a whiteboard of charts reacts, one laughing, "
        "one doubtful with arms crossed, and one pointing with a eureka look. A stopwatch and a clipboard "
        "checklist on the table hint at measuring work.")

# Figures added after the manuscript (Dec 17, 2026), anchored to the opening words of a paragraph
# and placed "before" or "after" it. Captions were written for the page; Ross to review.
EXTRA_FIGS = [
    dict(where="before", para="Notice that making the organization more effective is only one item",
         src="img/siop-logo.webp", cls="figure-right",
         alt="SIOP logo: the letters S, I, O, P in dark gray, with red bars and a rising red arrow inside the O.",
         cap="The Society for Industrial and Organizational Psychology (SIOP) is the main professional "
             "organization for I/O psychologists in the United States. It began as a division of the American "
             "Psychological Association in 1945 and took its current name in 1982."),
    dict(where="after", para="If we were to follow an HR manager and an I/O psychologist for a day",
         src="img/io-vs-hr.webp", cls="figure-portrait",
         alt="Infographic titled I/O Psychology versus Human Resources. I/O psychology, the science of workplace "
             "behavior, focuses on employee well-being, does behavioral assessment and workplace interventions, "
             "draws on psychology, research, and data analysis, and aims to enhance productivity and mental health. "
             "Human resources, managing employee relations, focuses on staffing, policies, and compliance, handles "
             "recruitment and employee relations, draws on HR policies, payroll, and benefits, and aims to ensure "
             "policy compliance and staffing. A banner reads Working Together: Bridging Science and Strategy, above "
             "boxes for the I/O psychologist, improving wellness and culture, and the HR professional, managing "
             "people and processes.",
         cap="HR and I/O psychology often work side by side. HR keeps the people and processes running, while "
             "I/O psychology asks which of those processes actually work."),
    dict(where="after", para="The department store, Target, ran into exactly this problem.",
         src="img/target-greeting.webp", cls="",
         alt="Photo of two store employees in red polo shirts and lanyards greeting a shopper with a full cart "
             "at a checkout lane. One wears a huge, stiff, forced grin and waves robotically, the other laughs "
             "warmly with a hand on the counter, and the shopper gives an awkward, unsure half-smile, while a "
             "coworker restocking shelves waves without looking up.",
         cap="Under Target's \"10-4\" program, smiling at shoppers is part of the job. "
             "So are these employees friendly, or just following the rules?"),
    dict(where="after", para="Examples like this turn up in businesses everywhere.",
         src="img/call-time-cartoon.webp", cls="",
         alt="Four-panel newspaper-style comic strip. Panel 1: at home in a wheelchair beside a blinking router, "
             "a frustrated man pinches the bridge of his nose and calls tech support, saying, Hi, my internet "
             "keeps cutting out. Panel 2: a call-center agent in a headset points a finger in the air and yells, "
             "Unplug it and plug it back in! Panel 3: with a smug smile, the agent presses the hang-up button on "
             "the desk phone. Panel 4: a beaming older manager in a bow tie, with an arm around the agent in "
             "front of a wall chart of plunging average call time, says, This new call script is really "
             "increasing efficiency!",
         cap="When a call center grades its agents on average call time, the quickest way to a great number is "
             "to stop helping people."),
]

# Figures are numbered in page order (manuscript placeholders and EXTRA_FIGS together), so the page's
# figure numbers no longer match the manuscript's placeholder numbers.
fig_count = 0

def figure_html(src, alt, caption_md, cls=""):
    global fig_count
    fig_count += 1
    cap = inline(caption_md)
    klass = f"textbook-figure {cls}".strip()
    return (f'    <figure class="{klass}">\n      <img src="{src}" alt="{esc(alt)}">\n'
            f'      <figcaption><strong>Figure {CH}.{fig_count}.</strong> {cap}</figcaption>\n    </figure>')

def extra_figs(where, para, ind):
    for f in [f for f in EXTRA_FIGS if f["where"] == where and para.startswith(f["para"])]:
        EXTRA_FIGS.remove(f)
        out.append(figure_html(f["src"], f["alt"], f["cap"], f["cls"]).replace("\n    ", "\n" + ind)
                   .replace("    <figure", ind + "<figure", 1))
        out.append("")

MCQS = json.load(open(sys.argv[3], encoding="utf-8"))   # list of dicts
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

SUBIDS = {
    'The "I" and the "O"': "s1-io",
    "Isn't This Just HR?": "s1-hr",
    "Two Hats": "s2-hats",
    "When Science and Practice Don't Talk": "s2-gap",
    "Why Measuring People Is Hard": "s3-hard",
    "The Hawthorne Studies": "s3-hawthorne",
    "Goodhart's Law: When a Measure Becomes a Target": "s3-goodhart",
    "How an I/O Psychologist Fixes a Problem": "s4-process",
    "The Beginning: Stopwatches and Scientific Management": "s5-taylor",
    "World War I: Testing a Million Recruits": "s5-wwi",
    "The 1930s: Hawthorne and the Human Relations Movement": "s5-human-relations",
    "World War II: Spy School": "s5-wwii",
    "Civil Rights Changes Everything": "s5-civil-rights",
    "Decade by Decade": "s5-decades",
}

# ───────────────────────── body ─────────────────────────
blocks = [b for b in body_md.strip().split("\n\n") if b.strip()]
out, toc = [], []
intro_done = False
open_sec = open_sub = None
list_buf = []
SECTIONS = []

def flush_list():
    global list_buf
    if list_buf:
        ind = "      " if open_sub else "    "
        out.append(f"{ind}<ul>")
        out.extend(f"{ind}  <li>{inline(i)}</li>" for i in list_buf)
        out.append(f"{ind}</ul>")
        list_buf = []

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

out.append("  <!-- ─── INTRODUCTION ─── -->")
for b in blocks:
    b = b.strip()
    ind = "      " if open_sub else "    " if open_sec else "  "
    if b.startswith("# "):
        close_sec()
        m = re.match(r"# (\d+) (.+)", b)
        n, title = m.group(1), m.group(2)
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
    if b.startswith("- "):
        list_buf.append(b[2:].strip())
        continue
    flush_list()
    if b.startswith(">"):
        lines = [re.sub(r"^>\s?", "", l) for l in b.split("\n")]
        first = lines[0]
        fm = re.match(r"\*\*Figure (\d+\.\d+) \(placeholder\):\*\*", first)
        if fm:
            cap = next(l for l in lines if l.startswith("*Caption:*"))
            cap = cap[len("*Caption:*"):].strip()
            src, alt = FIGS[fm.group(1)]
            out.append(figure_html(src, alt, cap).replace("\n    ", "\n" + ind).replace("    <figure", ind + "<figure", 1))
            out.append("")
            continue
        cm = re.match(r"\*\*Callout: (.+?)\*\*\s*(.*)", " ".join(l for l in lines if l))
        if cm:
            out.append(f'{ind}<aside class="fact-box">')
            out.append(f'{ind}  <p><strong class="fact-label">{esc(cm.group(1))}</strong> {inline(cm.group(2))}</p>')
            out.append(f"{ind}</aside>")
            out.append("")
            continue
        raise SystemExit(f"unhandled blockquote: {first[:60]}")
    extra_figs("before", b, ind)
    out.append(f"{ind}<p>{inline(b)}</p>")
    out.append("")
    extra_figs("after", b, ind)
close_sec()
assert not MCQ_AFTER, f"MCQs not placed: {list(MCQ_AFTER)}"
assert not EXTRA_FIGS, f"extra figures not placed: {[f['src'] for f in EXTRA_FIGS]}"

# ───────────────────────── back matter ─────────────────────────
rq = re.findall(r"^\d+\.\s+(.+)$", review_md, re.M)
GROUPS = [("section1", [1, 2, 3]), ("section2", [4, 5]), ("section3", [6, 7, 8]),
          ("section4", [9]), ("section5", [10])]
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
    sg.extend(f"      <li>{inline(rq[i-1])}</li>" for i in nums)
    sg.append("    </ol>")
sg.append("  </section>")
assert len(rq) == 10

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

# Image credits (after References). Figure numbers follow page order, so list by file and look up numbers.
# Images are ChatGPT-made unless listed here (Ross, Dec 17, 2026).
CREDITS_NOTE = "All images within this textbook were created with ChatGPT unless stated otherwise."
CREDITS = [
    ("img/siop-logo.webp", None, "Logo of the Society for Industrial and Organizational Psychology (SIOP), a registered trademark of SIOP."),
]
cr = ['  <!-- ─── IMAGE CREDITS ─── -->',
      '  <section class="references-section image-credits" id="image-credits" aria-label="Image Credits">',
      '    <h2 class="references-title">Image Credits</h2>',
      f'    <p class="image-credits-note">{esc(CREDITS_NOTE)}</p>',
      '    <ul class="references-list">']
for src, label, text in CREDITS:
    if label is None:
        m = re.search(r'<img src="' + re.escape(src) + r'"[^>]*>\s*<figcaption><strong>(Figure [\d.]+?)\.</strong>', "\n".join(out))
        assert m, src
        label = m.group(1)
    cr.append(f"      <li><strong>{label}.</strong> {esc(text)}</li>")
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
    <a href="#" class="nav-btn">← Prev Chapter</a>
    <a href="../chapter2-job-analysis-and-personnel-products/chapter02.html" class="nav-btn primary">Next Chapter →</a>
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
    <p class="chapter-subtitle">{SUBTITLE}</p>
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
open(OUT, "w", encoding="utf-8").write(page)

# ───────────────────────── report ─────────────────────────
print("sections:", [s[1] for s in SECTIONS])
print("citations unused:", [k for k, v in CITE_USE.items() if v == 0])
print("references never cited:", [k for k, v in REF_USE.items() if v == 0])
print("glossary terms not bolded in body:", sorted(set(GLOSS) - USED_TERMS))
# any (….YYYY…) left in prose that is not inside a citation span
plain = re.sub(r'<span class="citation".*?</span></span>', "", page.split("<!-- ─── STUDY GUIDE")[0], flags=re.S)
plain = re.sub(r'<span class="key-term".*?</span></span>', "", plain, flags=re.S)
left = re.findall(r"\([^()<>]*\b(?:1[89]\d\d|20\d\d|n\.d\.)[^()<>]*\)", plain)
print("unlinked year parentheticals:", left)
print("figures:", page.count('<figure class="textbook-figure'), " mcqs:", page.count('class="question-block"'),
      " key terms:", page.count('class="key-term"'), " citations:", page.count('class="citation"'))
