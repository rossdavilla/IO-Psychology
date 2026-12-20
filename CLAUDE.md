# CLAUDE.md — Building New Chapters

Guidance for adding a chapter to this site without re-studying everything. Use
`chapter1-what-is-i-o-psychology/chapter01.html` as the source of truth for exact markup. The site
shares its shell (markup, CSS, JS) with the Human Sexuality textbook in `../Human Sexuality`, so that
repo's chapters are a second reference for any component Chapter 1 doesn't use yet (tables,
sensitive-image blur, video and app embeds, image guides).

## 1. Project overview

A static online textbook ("Industrial/Organizational Psychology" by Dr. Ross Avilla, for PSY170).
Plain HTML/CSS/JS: no build system, no framework, no package manager. Each chapter is a standalone
`.html` file that links a shared stylesheet and script. Content is licensed **CC BY-NC-SA 4.0**
(not traditional copyright); every page footer says so.

Published with GitHub Pages from `main` at https://rossdavilla.github.io/IO-Psychology/
(repo `rossdavilla/IO-Psychology`). It is listed in the site directory at
https://rossdavilla.github.io/ (`~/GitHub/rossdavilla.github.io/data/sites.json`, app id
`io-psychology-textbook`, tags `PSY170` and `textbook`). A new chapter is a new page of the same
app, not a new card. The entry's `covers: ["chapter*/**"]` glob already claims every chapter page,
so a new chapter needs no change to `sites.json`.

## 1b. Writing a chapter's content

This file is about **building the page**. The brief for **writing the prose** (voice, reading level,
chapter anatomy, figure placeholders, callouts, Key Terms, Review Questions, and the "never invent a
citation" protocol) is [`CHAPTER-PRODUCTION.md`](CHAPTER-PRODUCTION.md). Making the figures is
[`IMAGES.md`](IMAGES.md).

## 2. Directory structure

```
/                               project root (the git repo)
  index.html                    splash page (chapter cards)
  toc.html                      full table of contents
  author.html                   author bio
  assets/
    style.css                   shared styles (navy/teal tokens at the top)
    textbook.js                 shared script (popups, nav, MCQs, lightbox, PDF)
    img/favicon/                favicons referenced by every page <head>
    img/author.jpg              author photo
    img/enhance-img.png         icon for the figure "enlarge" button (style.css)
  chapterN-slug/                one folder per chapter
    chapterNN.html              the chapter page
    img/                        that chapter's images (relative: img/name.webp)
    drafts/                     source manuscript (.docx), not linked from the site
    MCQ/                        embedded-MCQ data (.json) + answer key (.md/.docx)
  tools/build_chapter01.py      the .docx -> page converter used for Chapter 1
  Writing Folder                Finder alias to Ross's Google Drive folder (gitignored)
```

Chapter images live in the chapter's own `img/` folder, not in `assets/img/`.

## 3. Naming conventions

These follow the folder Ross set up for Chapter 1, which differs from Human Sexuality's
`ChapterN-Slug/`:

- Chapter folder: `chapterN-slug`, all lowercase, N unpadded, slug from the title
  (`chapter1-what-is-i-o-psychology`).
- Chapter file: `chapterNN.html`, zero-padded (`chapter01.html`).
- Top-level section IDs: `section1`, `section2`, …; subsection IDs `sN-slug` (`s3-goodhart`).
- **Section numbers:** the manuscript numbers sections `1, 2, 3…` and subsections `1.1, 2.1…`. On
  the page, top-level sections become **chapter.section** (`<span class="section-num">1.3</span>`
  for Chapter 1's section 3) and subsection numbers are dropped, as in Human Sexuality. The
  Conclusion keeps its number (Chapter 1's is 1.6).
- Figures numbered `Figure N.M.` in page order. Chapter 1's page has nine: the manuscript's five
  placeholders plus four figures added later. Chapter 2's has eighteen: the manuscript's nine plus nine
  scenes added for visual interest. So page numbers no longer match the manuscript's.
- Image files: lowercase kebab-case `.webp` (`hanoi-rat-bounty.webp`); see `IMAGES.md`.

## 4. Chapter HTML structure

Shared boilerplate (copy from `chapter01.html` and change the chapter number, title, subtitle,
prev/next hrefs, and the in-chapter TOC list). Points specific to this book:

- `<title>Chapter N — Title · Industrial/Organizational Psychology</title>`
- `.nav-book-title` is the full book title; `.nav-chapter-label` is `Ch. N · Title`.
- The title bar carries both a full and a short title (the short one shows on phones):
  `<div class="title-bar"><span class="tb-full">Industrial/<wbr>Organizational Psychology</span><span class="tb-short">I/O Psychology</span></div>`
- The hero: `.hero-chapter-num` "Chapter N", `h1.chapter-title`, and a one-sentence
  `.chapter-subtitle` (the manuscript has none, so write one from the opening hook and flag it).
- Quick-link bar right after `</header>`, then the uncaptioned hero banner figure
  (`img/hero-banner.webp`), then the intro paragraphs, then the sections.

Section with a subsection:

```html
<section id="section3">
  <h1><span class="section-num">1.3</span> The Hardest Part of I/O: Measurement</h1>
  <p>Lead paragraph…</p>

  <section id="s3-hawthorne">
    <h2>The Hawthorne Studies</h2>
    <p>…</p>
  </section>
</section>
```

Figure (from a manuscript placeholder; the placeholder's caption becomes the `figcaption`):

```html
<figure class="textbook-figure">
  <img src="img/hanoi-rat-bounty.webp" alt="Descriptive alt text.">
  <figcaption><strong>Figure 1.7.</strong> Caption text.</figcaption>
</figure>
```

Two figure variants: `textbook-figure figure-right` floats a small image (40% wide) beside the
text, as for Chapter 1's SIOP logo; place it just before the paragraph it belongs beside.
`textbook-figure figure-portrait` caps a tall infographic at 560 px wide (`io-vs-hr.webp`). Both go
full width on phones.

Callout (`> **Callout: Title.** text` in the manuscript):

```html
<aside class="fact-box">
  <p><strong class="fact-label">Be your own scientist-practitioner.</strong> Text…</p>
</aside>
```

Key-term and citation popups are driven by `togglePopup(this)` in `textbook.js`. Copy the exact
`<span class="key-term">…` and `<span class="citation">…` markup from `chapter01.html`. Rules:

- Each key term's popup shows the glossary term as its label, the glossary definition, and a
  "View in glossary" link to the term's `<dt id>` (`term-` + the term lowercased and hyphenated, with
  punctuation dropped and `/` treated as a space: `Goodhart's law` → `term-goodharts-law`).
- A citation wraps the whole parenthetical `(Author, Year)` or the whole narrative citation
  `Campbell and Wilmot (2018)`. Its popup label is `Reference` with the full APA entry (DOI dropped).
  A multi-source parenthetical uses one span labeled `References`, entries separated by ` | `.
  When a parenthetical mixes other text with the citation, wrap only the citation part:
  `(SIOP; <span class="citation">Vinchur &amp; Koppes, 2011)…</span>`.

Embedded MCQs (10 per chapter, applied/scenario stems, four options, spaced one or two per
section, placed at the end of a subsection): copy the `.question-block` markup from `chapter01.html`.
The explanation is a JavaScript string inside an HTML attribute, so escape `'` as `\'` and `"` as
`&quot;` (the converter does this). Keep the questions in `MCQ/chapterNN-mcqs.json` with an answer
key (`Chapter0N_MCQs_Answer_Key.md` and `.docx`) for Ross to review.

Back matter, in this order (same as Human Sexuality):

1. **Study Guide** (`id="study-guide"`) from the manuscript's Review Questions, grouped under
   `<h3><span class="section-num">1.1</span> Section title</h3>` by the section each question
   covers, numbered continuously with `start="N"`. **Never include answers.**
2. **Key Terms** (`id="glossary"`), alphabetized `<dl class="glossary-list">` with `g-term` rows.
3. **References**, alphabetized `<ol class="references-list">`, APA 7th, italics via `<em>`, DOIs
   and URLs as plain text.
4. **Image Credits** (`id="image-credits"`): the line "All images within this textbook were created
   with ChatGPT unless stated otherwise." then a list of only the exceptions (Chapter 1: the SIOP
   logo as SIOP's registered trademark). Credits go here, not in captions.

The nav-panel `tocList` lists every section and subsection and ends with Study Guide and Key Terms.

## 5. The converter (`tools/build_chapter01.py`, `tools/build_chapter02.py`)

Chapter 1's page was generated from its final `.docx` so that the prose is carried over word for
word. For a new chapter:

1. `pandoc "drafts/Chapter N - ….docx" -t markdown --wrap=none -o /tmp/chN.md` (never read a
   `.docx` into context directly).
2. Copy the script to `tools/build_chapterNN.py` and update its per-chapter tables: `CH`,
   `CH_TITLE`, `SUBTITLE`, `REF_PREFIX` (a unique opening of each reference → a key), `CITES` (each
   citation exactly as written in the text → its reference keys), `SUBIDS` (subsection title → id),
   `FIGS` and `HERO` (image paths and alt text), `EXTRA_FIGS` (figures the manuscript doesn't mark,
   each anchored to the opening words of a paragraph and placed before or after it, with a class,
   alt text and caption), and `GROUPS` (which Review Questions go under which section). Figure
   numbers are assigned in page order.
3. Write `MCQ/chapterNN-mcqs.json` (fields: `n`, `after` = subsection id, `stem`, `options`,
   `answer`, `explanation`).
4. Run `python3 tools/build_chapterNN.py /tmp/chN.md chapterN-slug/chapterNN.html chapterN-slug/MCQ/chapterNN-mcqs.json`.
   It stops if a reference prefix is ambiguous or a reference has no key, and it reports citations
   that never matched, references never cited, glossary terms never bolded, and any `(… year …)`
   left unlinked. All of those lists should be empty (years inside MCQ stems are expected).
5. Check fidelity: strip the page back to text and diff it word for word against the Markdown body.

**Start from `build_chapter02.py`** for Chapter 3 on. It handles what Chapter 1 didn't have:

- **Tables.** Pandoc's simple/multiline tables become `<div class="table-wrap"><table>` with a
  `<caption>Table N.M. Title</caption>`, and a following `*Note:*`/`*Source:*` line becomes
  `<p class="table-note">`. The wrapper scrolls sideways on phones (styles in `style.css`). Pandoc
  puts blank lines between table rows; the script closes them up before splitting into blocks.
- **Bulleted and numbered lists**, one level of nesting.
- **Images already in the `.docx`** (`![](media/…)` followed by `**Figure N.M:** description`): extract
  them with `pandoc --extract-media`, save the originals in `img/Original/`, convert to `.webp`, and
  list them in `FIGS` like any other figure. `figure-narrow` (420 px) suits small screenshots.
- **Literal asterisks** (O*NET) are held as a private-use character during conversion so the
  bold/italic regexes can't eat them, then restored.
- **`linkify()`** turns bare URLs named in the text (YouTube, O*NET OnLine and its sister sites) into
  links that open in a new tab. Add new domains to it as chapters cite them.
- **`CREDITS`** lists the chapter's image-credit exceptions (Chapter 2: the O*NET screenshots, CC BY 4.0).
- **`EXTRA_FIGS`** places figures the manuscript doesn't mark, before or after the paragraph that opens
  with the given words. Every figure first gets a marker. Once the page is built, the markers become
  page-order numbers, and the prose's references to manuscript numbers ("Figure 2.4", "Figures 2.4–2.7",
  including those in `CREDITS`) are rewritten to match. So write manuscript numbers in `FIGS` and
  `CREDITS`, and the page still comes out right.

Fix typos in the manuscript, not in the generated page, then rebuild. Once Ross starts editing a
chapter's HTML by hand, the HTML is the source of truth and the script should not be re-run on it.
Chapter 1's script fixes one typo in place (a doubled period after "really good feeling."); see the
comment in the script.

## 6. Navigation — files to edit when adding a chapter

1. `index.html`: add a `.chapter-item` card inside `.chapter-list`.
2. `toc.html`: add a `.toc-chapter` block (update `id="chN"`, the `toggleChapter('chN')` calls,
   number, title, Read → href, and one `.toc-section-link` per section).
3. The previous chapter's nav panel: change its "Next Chapter →" href from `#` to the new chapter.
   The new chapter's "← Prev Chapter" points back; its "Next Chapter →" stays `#`.
4. `README.md`: add the chapter to the table.
5. The site directory (`~/GitHub/rossdavilla.github.io/data/sites.json`): nothing to do; the
   `io-psychology-textbook` entry's `covers` glob already includes every `chapter*/` page.

## 7. Images

See [`IMAGES.md`](IMAGES.md): figures are generated in ChatGPT in one house style, saved as
originals in `img/Original/` (gitignored), and converted to `.webp` (longest edge 1600 px) with
Python/Pillow. Since December 20, 2026, scenes are photo-real, with faces from Ross's AI-generated
headshots in `chapter2-job-analysis-and-personnel-products/img/Models/` (gitignored), varied expressions,
and ChatGPT's effort always set to Medium (`IMAGES.md` sections 2 and 3e). The earlier anime versions
are kept in each chapter's `img-anime/` folder; historical scenes are captioned as re-creations. Confirm every `src` in the chapter exists
before publishing:

```bash
python3 - <<'PY'
import re, os
h = open("chapter1-what-is-i-o-psychology/chapter01.html", encoding="utf-8").read()
for p in sorted(set(re.findall(r'src="(img/[^"]+)"', h))):
    print("OK  " if os.path.exists("chapter1-what-is-i-o-psychology/" + p) else "MISS", p)
PY
```

## 8. Verify before pushing

Serve the root (`python3 -m http.server 8124 --bind 127.0.0.1`) and check, on desktop and at
375 px wide: 0 broken images, every nav/TOC anchor and glossary link resolves, popups open and
close, every MCQ grades correctly (each submit handler parses), and the console is clean. Chapter 1's
checks were run with a short script in the browser console; reuse it from the git history if handy.
