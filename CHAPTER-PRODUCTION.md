# Chapter Production Guide — writing the prose

This is the brief for writing or revising a chapter of the **Industrial/Organizational
Psychology** textbook: voice, reading level, chapter anatomy, features, and the citation protocol.
It governs **writing a chapter's content**. `CLAUDE.md` governs **building the chapter's web page**
once the content exists. Read both.

It was written from Ross's finished Chapter 1 (`chapter1-what-is-i-o-psychology/drafts/`), which is
the model for every later chapter. It borrows the citation protocol and self-review checklist from
the Human Sexuality guide (`../Human Sexuality/CHAPTER-PRODUCTION.md`). **Ross writes these chapters
and makes every final editorial call.** Where this guide and a decision Ross makes disagree, Ross
wins, and this guide should be updated to match.

---

## 1. What a chapter is

A chapter is a self-contained reading for an undergraduate I/O psychology course (PSY170): one
`.docx` manuscript that is later converted into a styled web page. The manuscript is plain and
content-focused: real heading styles, bold key terms, simple callouts, and figure placeholders. It
does not try to reproduce the site's navy header bars, teal accents, or pop-ups; those are added at
the web stage.

Chapter 1 sets out the book's map: the early chapters lean toward the "I" side (job analysis,
recruitment and selection, employee evaluation, training) and the later chapters toward the "O"
side (motivation, engagement, stress, communication, persuasion, groups, leadership, culture).

**Each chapter must stand on its own** as a reading. A brief forward pointer is fine ("discussed in
more detail in later chapters"), but a reader should never need another chapter to follow this one.

---

## 2. Voice, style, and reading level

Match Chapter 1:

- **Reading level about 9th grade** (Flesch–Kincaid 8–9). Short-to-medium sentences, short
  paragraphs, common words, concrete examples. It must still read as a professional college
  textbook: accurate and substantive, never childish.
- **A real author is talking.** The book uses "we" for the shared journey ("In this chapter, we'll
  find out…"), "you" to pull the reader in ("What's the worst job you've ever had?"), and an
  occasional first-person "I" for Ross's own experience (the fast-food ticket-time screen; "As a
  professor myself…"). Use "I" sparingly and only for Ross's real experiences; never invent one.
- **Dry, warm humor.** A wry aside per section or so ("a manager who communicates exclusively
  through passive-aggressive sticky notes"). Humor serves the point; it never replaces it.
- **Stories and cases over abstractions.** Each idea gets a vivid case: a historical study
  (Hawthorne), a story with a twist (the Hanoi rat bounty), a recent corporate example (Target's
  "10-4" program, Wells Fargo), a field experiment (the UK four-day week), or a recurring fictional
  example (the Grounds for Concern coffee shop). Prefer recent, checkable examples, and cite them.
- **Define as you go.** When a key term first appears, bold it and work its meaning into the
  sentence.
- **Lean on the scientist-practitioner theme.** Chapter 1 makes "how do you know?" and "how do you
  measure it?" the book's through-line. Later chapters should keep asking what the evidence says
  and how a practice would be measured.
- **Register.** No emojis, no current slang. Use exclamation points rarely, if at all. Avoid
  *genuinely*, *honestly*, and *actually* as filler.

---

## 3. Length

Chapter 1 runs about **6,100 words** of body text. Aim for **5,500–7,500**; longer is fine when the
material needs it. Key Terms, Review Questions, and References are on top of that.

---

## 4. Chapter anatomy

In this order (as in Chapter 1):

1. **Chapter number and title** (the `.docx` file name carries it: `Chapter 1 - What Is IO
   Psychology (Final).docx`).
2. **An opening hook** of a few short paragraphs, usually a question to the reader or a story, that
   frames why the chapter matters and ends by previewing the chapter. No "Learning Objectives" list.
3. **Numbered sections** (`# 1 Title`, `# 2 Title`, …) with numbered subsections
   (`## 1.1 Title`). Chapter 1 has five content sections plus a short **Conclusion** that calls back
   to the opening hook. The web page renumbers these as chapter.section (Chapter 3's section 2
   becomes 3.2) and drops the subsection numbers; write them the way Chapter 1 does.
4. **Key Terms**: every bolded term, alphabetized, `**Term:** Definition.`
5. **Review Questions**: about 10 open-ended questions, numbered, roughly in section order. **No
   answers.** They become the web page's Study Guide.
6. **References**: APA 7th edition, alphabetized.

Woven into the body:

- **Figure placeholders**, written as a block quote so the converter can find them:

  ```
  > **Figure 1.3 (placeholder):** A cartoon of a rat without a tail, smugly walking past a
  > "1 cent per rat tail" bounty poster.
  >
  > *Caption:* The city of Hanoi wanted fewer rats. It measured rat tails. Guess which one it got.
  ```

  The description is what the image should show (it becomes the image prompt and the alt text);
  the caption is what readers see. Captions can be playful. Number figures sequentially within the
  chapter. Chapter 1 has five; aim for one per section or so. See `IMAGES.md` for making them.
- **Callouts**: a short boxed aside, also a block quote:
  `> **Callout: Be your own scientist-practitioner.** The next time…`. Use them for practical
  takeaways the reader can try. One or two per chapter is plenty.

**Embedded practice questions** are not part of the manuscript. At the web stage, Claude drafts 10
applied multiple-choice questions from the chapter text, spaced one or two per section, and saves
them with an answer key in the chapter's `MCQ/` folder for Ross to review (see `CLAUDE.md`). They
must not overlap the Review Questions.

---

## 5. Key terms

- **Bold each key term the first time it appears**, right where it is defined.
- Every bolded term appears in Key Terms, and every Key Terms entry is bolded in the body (the web
  converter checks this and links each one to its glossary entry).
- Definitions: one or two plain sentences at the same reading level.
- Bold only key terms in running prose. Bold run-in labels (`**Employee selection.**`,
  `**Step 1: Identify the problem.**`, `**The 1970s:**`) are fine in lists and step-by-step
  passages; the converter leaves those as plain bold.

---

## 6. Citations, references, and fact-checking

Citation accuracy is non-negotiable. **Never invent a citation.**

- Cite every factual claim, study, and statistic in **APA author–date** form: parenthetical
  `(Judge & Watanabe, 1993)`, narrative `Campbell and Wilmot (2018)`, or with a page number for a
  quotation `(Strathern, 1997, p. 308)`. Introduce an abbreviation in the first citation, then use
  it: `(Society for Industrial and Organizational Psychology [SIOP], 2016)`, then `(SIOP, n.d.)`.
- **Two passes when drafting.** Pass 1: write, and drop a highlighted `[CITATION NEEDED — claim]`
  flag wherever support is needed, including every statistic. Pass 2: find a real, fitting source
  for each flag (a primary study, an official report, or a reputable news story for a recent
  event), verify the numbers against it, and add the full APA reference. If a claim can't be
  sourced, keep it flagged or cut it. Do not fabricate an author, year, title, or DOI.
- **References list:** one per chapter, alphabetized by first author, APA 7th edition, with DOIs or
  URLs where they exist and a "Retrieved … from" date for web pages that change. Every in-text
  citation has a reference and every reference is cited (the converter reports any mismatch).
- Recent examples date quickly. When a chapter cites events from the last year or two, re-check
  them before each new term.

---

## 7. Self-review before handing a chapter over

- **Coverage:** the chapter covers its topic at the depth of Chapter 1.
- **Accuracy:** claims are correct; statistics verified or flagged; nothing overstated.
- **Reading level and voice:** about 9th grade; "we" and "you", with "I" only for Ross's real
  experiences; dry humor; no slang or emojis.
- **Features:** opening hook, numbered sections and subsections, a conclusion that calls back to
  the hook, figure placeholders with captions, one or two callouts, Key Terms (complete, matching
  the bold terms), about 10 Review Questions with no answers, and a complete APA reference list
  matched one-to-one with the in-text citations.
- **Self-contained:** no dependence on other chapters.
