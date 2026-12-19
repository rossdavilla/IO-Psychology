# IMAGES.md: Making a Chapter's Figures

How Chapter 1's figures were made, so later chapters match. The short version: write one prompt
per figure in ChatGPT, in one conversation, in the house style below. Download each image as a PNG
into the chapter's `img/` folder, convert it to WebP with `tools/optimize_images.py`, write alt
text, and check that every image loads.

## 1. Where figures come from

The manuscript marks each figure with a placeholder and a caption written by Ross (see
`CHAPTER-PRODUCTION.md`). The caption goes on the page unchanged as the `figcaption`. The image is
generated to fit the caption, not the other way around. Every chapter also gets one uncaptioned
**hero banner** (`img/hero-banner.webp`) at the top of the page.

Figures can also be added that the manuscript doesn't mark. Chapter 1 gained four after the
manuscript was final (Figures 1.2, 1.3, 1.4 and 1.6 on the page). They go in the converter's
`EXTRA_FIGS` list (see `CLAUDE.md`), with captions written for the page for Ross to review. All
figures are numbered in page order, so Chapter 1's page numbers no longer match the manuscript's
placeholder numbers.

Prefer a generated illustration over a stock photo. Use a real photo only if it is public domain
or openly licensed and its source and license go in the caption. Never use a generated image that
could pass for a real historical photograph: when a figure shows a real event or person, it must
look clearly drawn (see Figure 1.5 below).

**Third-party images.** Don't use copyrighted comics, cartoons, or news and stock photos, even ones
that might be fair use in a classroom: the book is CC BY-NC-SA, which tells readers they may copy
and adapt everything in it. Make an original that makes the same point instead. Chapter 1's
call-center cartoon (Figure 1.6) replaced a Dilbert strip printed with "Redistribution in whole or
in part prohibited." A real organization's **logo** may be shown to identify that organization; credit it as the
organization's registered trademark (Figure 1.3, SIOP).

**Image Credits.** Every chapter ends with an Image Credits section after the References. It opens
with "All images within this textbook were created with ChatGPT unless stated otherwise." and lists
only the exceptions, such as a trademark credit for a logo. Captions stay free of credits. In the
converter these are `CREDITS_NOTE` and `CREDITS` (keyed by image file, so figure numbers fill in).


## 2. House style

Open every chapter's image conversation with the house style, then ask for the images one at a
time:

> I'm illustrating a free college textbook on Industrial/Organizational (I/O) Psychology. Please
> create a set of images in one consistent house style: clean, modern flat editorial vector
> illustration, a deep navy (#1E3A6E) and teal (#14B8A6) palette with small warm amber accents,
> soft shadows, plenty of white space, and diverse, friendly-looking people. I'll ask for six
> images one at a time.

These rules held up in Chapter 1:

- **Wide landscape, 3:2.** ChatGPT returns 1536×1024, which fills the figure column without being
  too tall on a phone.
- **Say what text you want, word for word, or say "No text."** For infographics, list every label
  in quotes, add "Use exactly these words, spelled exactly as written, and no other text", and
  then proofread every word in the result. Ask ChatGPT to regenerate if any word is wrong.
- **Keep labels short.** Long labels come back misspelled or crowded. A timeline with 13 short
  labels worked; full sentences would not have.
- **Historical scenes** get a vintage look in place of the flat style ("a hand-drawn illustration
  in sepia ink and soft watercolor wash, like a 1920s magazine illustration. It must look clearly
  drawn, not like a photograph").
- **Humor is welcome** where the prose is funny (the rat in Figure 1.3), as long as it is "witty,
  nothing gross."

## 3. Chapter 1's prompts

Images 1 to 8 came from a single ChatGPT conversation that began with the house-style paragraph
above. They are kept here as models for later chapters. Figure numbers are the page's.
Ross supplied three more: `siop-logo.webp` (a clean copy of SIOP's wordmark, trimmed of white space
and saved at quality 90, 800 px wide), `target-greeting.webp` (an AI-generated image), and the
original of `io-vs-hr.webp`, which Image 7 corrected.

| File | Figure | Prompt (after the house-style opener) |
| --- | --- | --- |
| `hero-banner.webp` | banner | Image 1 (wide landscape, 3:2): the chapter banner for Chapter 1, "What Is I/O Psychology?" Show a lively side-by-side cross-section of different workplaces: an office worker at a laptop, a warehouse worker scanning a package, a barista behind a coffee counter, and a small team meeting at a whiteboard. Floating above them: a stopwatch, a bar chart, a clipboard with a checklist, and a magnifying glass, hinting at measuring work. No text, no words, no logos anywhere in the image. |
| `i-and-o.webp` | 1.1 | Image 2 (wide landscape, 3:2): a clean two-column infographic in the same style on a white background. Title across the top: "The I and the O". Left column, with a navy header bar reading "Industrial (Personnel)", lists three items, each with a simple icon: "Selection" (magnifying glass over a resume), "Training" (presentation board), "Performance evaluation" (clipboard with star rating). Right column, with a teal header bar reading "Organizational", lists five items, each with a simple icon: "Motivation" (rocket), "Satisfaction" (smiling face), "Leadership" (person holding a flag), "Teams" (three people), "Decision making" (branching arrows). Use exactly these words, spelled exactly as written, and no other text. |
| `hawthorne-relay-room.webp` | 1.5 | Image 3 (wide landscape, 3:2) is for a section on the 1920s Hawthorne studies at Western Electric's Hawthorne Works near Chicago. For this one only, switch to a vintage look: a hand-drawn illustration in sepia ink and soft watercolor wash, like a 1920s magazine illustration. It must look clearly drawn, not like a photograph. Show five women in late-1920s work dresses seated in a row at a long wooden workbench, each assembling small telephone relays from trays of tiny metal parts, in a bright factory test room with tall windows. A man in a 1920s suit stands to one side with a clipboard, watching and taking notes. Calm, focused mood. No text anywhere in the image. |
| `hanoi-rat-bounty.webp` | 1.7 | Image 4 (wide landscape, 3:2): back to the original flat navy-and-teal house style, as a humorous cartoon. A smug, self-satisfied rat with no tail (just a tiny bandage where the tail used to be) strolls confidently along a street in early-1900s French colonial Hanoi, with shuttered colonial buildings in the background. On the wall beside it hangs a bounty poster that reads exactly "1 CENT PER RAT TAIL" above a simple drawing of a rat tail. Friendly, witty tone, nothing gross. The poster text is the only text in the image, spelled exactly. |
| `five-step-process.webp` | 1.8 | Image 5 (wide landscape, 3:2): a clean flowchart infographic in the flat navy-and-teal house style on a white background. Five rounded boxes connected left to right by arrows. Each box has a number badge, a simple icon, and a label, spelled exactly: box 1 "Identify the problem" (magnifying glass); box 2 "Collect data" (bar chart); box 3 "Develop solutions" with a smaller second line "with an implementation plan" (lightbulb); box 4 "Implement and collect more data" (gear with a chart); box 5 "Present to the company" (presentation screen). A large curved arrow loops from box 5 back around to box 1 to show the cycle repeats. No title and no other text. |
| `io-timeline.webp` | 1.9 | Image 6 (wide landscape, 3:2), the last one: a horizontal timeline infographic in the flat navy-and-teal house style on a white background. Title at the top: "A Century of I/O Psychology". A navy timeline runs left to right with 13 teal dots. Each dot has a short label, alternating above and below the line, with the date in bold and a tiny icon. Use exactly these 13 labels, in this order, spelled exactly, and no other text: 1911: Taylor's Principles of Scientific Management / 1917-1918: Army Alpha and Beta tests / 1921: Edison's questionnaire / 1924-1932: Hawthorne studies / 1940s: OSS spy assessment / 1945: APA industrial psychology division / 1964: Civil Rights Act / 1971: Griggs v. Duke Power / 1978: Uniform Guidelines / 1982: SIOP named / 2000s: Online testing and e-learning / 2020: COVID-19 and remote work / 2023: NYC AI hiring law (one label per line in the actual prompt) |
| `io-vs-hr.webp` | 1.2 | (Ross's infographic attached) Image 7: I've attached an infographic comparing I-O psychology and human resources. Please recreate it as a new portrait image with the same layout, the same blue and orange color scheme, the same icons, and the same wording, with only these two fixes: 1. Write "I/O" with a slash instead of "I-O": the top-left banner reads "I/O PSYCHOLOGY" and the bottom-left box reads "I/O PSYCHOLOGIST". 2. Remove the two column header bars that currently read "FOCUS" and "HR". Instead, label the first row with a small centered navy badge reading "FOCUS", exactly like the "ROLE", "SKILLS", and "GOAL" badges on the other rows. Keep every other word exactly as it is in the original, spelled exactly, and add no other text. |
| `call-time-cartoon.webp` | 1.6 | Image 8 (wide landscape, 3:2): back to the original flat navy-and-teal house style, as a single-panel humorous cartoon. In a busy call center, a cheerful agent wearing a headset presses the hang-up button on her desk phone while a caller's speech bubble coming from the phone gets cut off mid-sentence: "Hi, my internet keeps...". On the wall behind her, a big dashboard screen shows a line chart plunging downward under the heading "AVG CALL TIME". A beaming manager stands beside her cubicle giving a thumbs-up and pinning up a gold ribbon that reads "TOP PERFORMER". Friendly, witty tone. The only words in the image are "Hi, my internet keeps...", "AVG CALL TIME", and "TOP PERFORMER", spelled exactly. |

## 3b. Chapter 2's prompts

Chapter 2 continued the same ChatGPT conversation as Chapter 1, so the house style carried over.
Figures 2.4 to 2.7 are O*NET screenshots that came with the manuscript (extracted from the `.docx`
with `pandoc --extract-media` and converted at quality 90); they are credited in the chapter's
Image Credits as USDOL/ETA, CC BY 4.0. Figure 2.2's manuscript placeholder asked for a photo of the
Wienermobile; a flat illustration was made instead so that no one's photo had to be used. Figure 2.9
plots the chapter's Table 2.8 data, so it was drawn locally with code rather than by ChatGPT.

Downloading changed for Chapter 2: ChatGPT's full-screen image viewer crashed ("ChatGPT hit a snag")
and its share-dialog download saved nothing from an automated click, so Ross downloaded the five
images by hand (ChatGPT names them after the image, e.g. `Preemployment Planning Flowchart.png`)
into `img/Original/`. The `optimize_images.py` mappings were:
`"Job Analysis Career Vignettes.png=hero-banner"`, `"Preemployment Planning Flowchart.png=preemployment-planning"`,
`"Festive Hot Dog Whistle Fair.png=wienermobile"`, `"Hotdogger Role Infographic.png=job-description-anatomy"`,
`"Written Comprehension Rating Scale.png=fjas-written-comprehension"`.

| File | Figure | Prompt |
| --- | --- | --- |
| `hero-banner.webp` | banner | Image 1 (wide landscape, 3:2): the chapter banner for Chapter 2, "Job Analysis and Personnel Products." In the center, a friendly job analyst with a clipboard and a magnifying glass studies four workers arranged around her: a young driver in a polo shirt standing beside a giant hot dog on wheels, a theme park performer in a fuzzy brown bear costume with the head tucked under one arm, a video game tester at a monitor with a game controller and a notepad, and a barista steaming milk. Floating above them: a checklist, a one-page document, and a price tag, hinting at describing a job and deciding what it's worth. No text, no words, no logos, and no real brand names anywhere in the image. |
| `preemployment-planning.webp` | 2.1 | Image 2 (wide landscape, 3:2): a clean horizontal flowchart in the flat navy-and-teal house style on a white background. Title across the top: "Preemployment Planning". Four rounded boxes connected left to right by arrows, each with a simple icon and a label: "Job Analysis" (magnifying glass over a clipboard), "Job Valuation" (price tag), "Recruitment" (megaphone), "Selection" (handshake). Under the first box, two small teal tags read "Job description" and "Job specification". Under the second box, one small teal tag reads "Pay ranges". Use exactly these words, spelled exactly as written, and no other text. |
| `wienermobile.webp` | 2.2 | Image 3 (wide landscape, 3:2): a flat illustration in the house style (not a photograph). A giant hot dog on wheels, a 27-foot vehicle shaped like a hot dog in a bun, is parked at a sunny outdoor community event. In front of it, a smiling young brand ambassador in a red-and-yellow uniform hands small toy whistles shaped like hot dogs to a line of delighted visitors of all ages. Festive, friendly mood. No text, no words, and no logos anywhere in the image. |
| `job-description-anatomy.webp` | 2.3 | Image 4 (portrait, 2:3): an annotated sample job description in the flat navy-and-teal house style. A single clean white page with a navy header reading "Hotdogger (Wienermobile Brand Ambassador)". Below it, eight short sections, each with a bold heading and two or three short gray lines of placeholder text (lines, not readable words). The headings, in order: "Job Title", "Summary", "Work Activities", "Tools and Equipment", "Work Context", "Performance Standards", "Compensation", "Qualifications". To the right of the page, a teal callout label with a thin leader line points to each section, repeating its heading. Use exactly these words, spelled exactly as written, and no other text. |
| `fjas-written-comprehension.webp` | 2.8 | Image 5 (portrait, 2:3): an original rating-scale infographic in the flat navy-and-teal house style on a white background. Title at the top, in two lines: "Written Comprehension" and, smaller, "How much of this ability is needed to perform the job?" A tall vertical scale runs from 1 at the bottom to 7 at the top, with each number marked. Beside the scale, three example anchors, each with a small icon and a thin line pointing to its spot: at about 1.5, "Read a highway sign" (road sign icon); at about 4.5, "Understand an apartment lease" (document with a house icon); at about 6.5, "Follow a repair manual for a missile guidance system" (thick technical manual icon). Use exactly these words and numbers, spelled exactly as written, and no other text. |
| `wage-trend-line.webp` | 2.9 | Not from ChatGPT. Drawn with `tools/make_wage_trend.py` (matplotlib) from Table 2.8's numbers, so every point is exact, in the house navy/teal with the coder in amber. It is credited in Image Credits. matplotlib isn't installed system-wide; run the script from a throwaway venv (`python3 -m venv env && env/bin/pip install matplotlib numpy`). |

## 4. Downloading

Download from ChatGPT in a normal browser (Chrome): open the image, click its download button,
and it saves a PNG to `~/Downloads` (or `~/Desktop`, depending on Chrome's settings) named after
ChatGPT's title for the image, such as `Smug Rat’s Hanoi Street Stroll.png`. Move the PNGs into the
chapter's `img/` folder.

Claude Code note: the Claude desktop app's built-in browser pane can generate images in ChatGPT
but cannot save them (its save dialog writes no file, and copying the image is blocked). Generate
and download through Claude in Chrome instead, then move the files from wherever Chrome saved
them. Two more things learned there:

- Type each prompt as one paragraph. A line break in typed text presses Enter, which sends the
  first line to ChatGPT on its own.
- To attach an image (to have ChatGPT correct it), upload the file to ChatGPT's "Attach photos"
  file input with Claude in Chrome's file-upload tool rather than clicking the button.

## 5. Converting to WebP

```bash
python3 tools/optimize_images.py chapter1-what-is-i-o-psychology/img \
  "Modern Workplaces in Harmony.png=hero-banner" \
  "The I and the O Infographic.png=i-and-o" \
  "1920s Electrical Assembly Workshop.png=hawthorne-relay-room" \
  "Smug Rat’s Hanoi Street Stroll.png=hanoi-rat-bounty" \
  "Five-Step Problem-Solving Cycle.png=five-step-process" \
  "A Century of Workplace Psychology.png=io-timeline"
```

Each argument maps an original file name to a web name. The script moves the original into
`img/Original/`, which is gitignored, so the large PNGs stay on Ross's machine and out of the repo.
It then writes `img/<web-name>.webp`: longest edge capped at 1600 px (never upscaled), quality 85.
Add `:photo` after a web name (`=hawthorne-photo:photo`) for photo-like images, which get quality
82. It is safe to re-run: an original already in `img/Original/` is read from there.

Name web files in lowercase kebab-case after what the image shows (`hanoi-rat-bounty`), not after
the figure number, so renumbering figures never means renaming files. Chapter 1's ten images come
to about 1.4 MB in all; the sepia Hawthorne illustration is the largest at about 400 KB.

Images added later were converted the same way:
`"I_O Psychology vs Human Resources Infographic.png=io-vs-hr"`,
`"Top Performer_ The Quickest Call.png=call-time-cartoon"`, and
`"target employee smiling.webp=target-greeting:photo"`.

## 6. Alt text

Write alt text from the finished image, not from the prompt: describe what is actually there,
including any words in an infographic (screen readers can't read text inside an image), in one
to three sentences. Don't repeat the caption, which is read anyway. For the converter, alt text
lives in the `FIGS` and `HERO` tables in `tools/build_chapterNN.py`; after a chapter's HTML is
hand-edited, edit the `alt` attribute directly.

## 7. Check before publishing

1. Proofread every word inside every generated image.
2. Confirm every `src` in the chapter exists (the snippet in `CLAUDE.md`, section 7).
3. Serve the site and check in the browser console that no image is broken:
   `[...document.querySelectorAll('main img')].filter(i => !i.complete || i.naturalWidth === 0)`
   should return `[]`. Click a figure's enlarge button to check the lightbox, and look at the page
   at 375 px wide.
