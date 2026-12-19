# Industrial/Organizational Psychology — an open online textbook

A free, open textbook by **Dr. Ross Avilla**, written for an undergraduate industrial/organizational
(I/O) psychology course (PSY170). Each chapter is a standalone web page with pop-up definitions and
citations, embedded practice questions, a study guide, a key-terms glossary, and its own complete
reference list.

**Read it:** https://rossdavilla.github.io/IO-Psychology/

Licensed **CC BY-NC-SA 4.0**: free to read, share and adapt for non-commercial use with
attribution.

## Chapters

| | Chapter |
| --- | --- |
| 1 | [What Is I/O Psychology?](https://rossdavilla.github.io/IO-Psychology/chapter1-what-is-i-o-psychology/chapter01.html) |
| 2 | [Job Analysis and Personnel Products](https://rossdavilla.github.io/IO-Psychology/chapter2-job-analysis-and-personnel-products/chapter02.html) |

Also: the [table of contents](https://rossdavilla.github.io/IO-Psychology/toc.html) and the
[author bio](https://rossdavilla.github.io/IO-Psychology/author.html).

## How it is built

Plain HTML, CSS and JavaScript: no build system, no framework, no package manager. It uses the same
shell as the Human Sexuality textbook (`../Human Sexuality`), recolored navy and teal. Each chapter is
a standalone `.html` file in its own `chapterN-slug/` folder that links the shared
`assets/style.css` and `assets/textbook.js`; chapter images live in that chapter's own `img/`
folder. Each chapter folder also carries its source manuscript (`drafts/`) and its practice-question
key (`MCQ/`), which are not linked from the site.

`tools/build_chapter01.py` and `tools/build_chapter02.py` are the scripts that turned each chapter's `.docx` into its page. Once a
chapter is published, its HTML is the source of truth; the script is the starting point for
converting the next chapter (see `CLAUDE.md`).

To read it locally, serve the repository root:

```bash
python3 -m http.server 8000
```

Three documents cover working on it:

- [`CLAUDE.md`](CLAUDE.md) for building a chapter's page (markup, naming, navigation, the converter).
- [`CHAPTER-PRODUCTION.md`](CHAPTER-PRODUCTION.md) for writing a chapter's content (voice, reading
  level, chapter anatomy, and the citation protocol), modeled on Chapter 1.
- [`IMAGES.md`](IMAGES.md) for making a chapter's figures in ChatGPT and optimizing them for the web.
