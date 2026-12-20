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

**Since December 20, 2026, every scene is a photo-real image of real-looking people** (section 3e).
Ross decided the anime look, while fun, distracted from the textbook. The anime versions are kept in
each chapter's `img-anime/` folder in case we ever go back to them. Diagrams still keep the flat
navy-and-teal look, and the call-center strip (Figure 1.6) is a drawn newspaper-style comic.

Open every chapter's image conversation with this paragraph (typed as one paragraph), attaching the
headshots each scene uses:

> I'm illustrating a free college textbook on Industrial/Organizational Psychology with a set of
> photographs. Every image must look like a real, unretouched documentary photograph taken by a
> photojournalist on assignment, not like AI art or stock photography: shot on a full-frame camera
> with a 35mm lens, natural available light, true-to-life muted color, realistic skin with pores,
> blemishes, wrinkles and uneven tone, naturally asymmetric faces, stray hairs, ordinary bodies of
> varied sizes, creased real clothing, everyday clutter, slightly imperfect framing, mild grain. No
> airbrushed or waxy skin, no glossy HDR look, no cinematic color grading, no perfect symmetry, no
> glowing rim light, no stock-photo posing, and nobody looking into the lens unless I say so. Wide
> landscape 3:2. No readable text, logos or brand names anywhere (including laptops, phones and
> clothing) unless I say otherwise. For each image I'll attach headshots of the people to use: match
> each person's face, skin tone, age and hair to their headshot exactly, and dress, pose and position
> them as I describe. Give each person the specific expression and body language I describe, so the
> people look varied and natural, not all smiling. Check that every person has exactly two arms and
> two hands, each attached to the correct shoulder, with five fingers.

- **Faces come from Ross's headshots** in `chapter2-job-analysis-and-personnel-products/img/Models/`
  (41 AI-generated faces, not real people; gitignored). Give each person in a prompt "PERSON A (first
  headshot, the South Asian woman about 35 with a black bob)": the short description stops ChatGPT
  from swapping faces in scenes with four or more people.
- **Describe each person fully:** job and clothing, a specific expression, and what each hand is doing.
- **Historical scenes** are "a carefully researched modern re-creation ... photographed like a still
  from a high-quality period film", and their captions say "Illustration: a modern re-creation, not
  a historical photograph."
- **Comic gags become staged editorial photos** ("a staged conceptual photo, like a real editorial
  photo shoot for a business magazine, built entirely from physical props"): the balance scale, the
  questionnaire that runs down the hallway, the floor-length pay stub.

### The anime style (December 18–19, 2026; now in `img-anime/`)

**From December 18 to 20, 2026, every scene was drawn in a hand-drawn Japanese animated-film style.** Ross
chose it from a reference sheet because the earlier flat vector look read as generic and AI-made. That
same day, every scene in Chapters 1 and 2 was redrawn in the new style (section 3c). **Diagrams keep
the flat navy-and-teal look**: flowcharts, infographics, the sample job description, rating scales
and timelines. They have to stay readable, and redrawing labeled graphics risks misspellings.

ChatGPT refuses prompts that name a living artist, so the style is described rather than named.
Open every chapter's image conversation with this paragraph (typed as one paragraph), then ask for
the images one at a time, ending each prompt with "Same style; no text, no words, no logos.":

> I'm illustrating a free college textbook on Industrial/Organizational Psychology, and I want a
> fresh, distinctive look for a set of illustrations. Please draw them all in one consistent style:
> a hand-drawn Japanese animated feature film look, like a single frame from a theatrical anime
> movie. Crisp, fine, dark linework; clean cel shading with soft painted gradients; expressive,
> natural characters with windswept hair and energetic, candid poses; richly detailed, lived-in
> backgrounds (city streets with power lines, offices full of real clutter); big atmospheric skies
> with towering cumulus clouds wherever sky shows. Palette: bone white, warm beige, charcoal and
> black, and muted cyan, with small vivid red accents. High contrast and cinematic framing. Not
> glossy, not 3D, not clip art, no thick sticker outlines, nothing that looks like generic stock
> illustration. Every image is wide landscape 3:2 with no text, no words, no numbers, and no logos
> unless I say otherwise.

- **Historical scenes** use the same linework with "a warm, faded sepia-and-amber flashback palette
  so it clearly reads as the 1920s; it must look clearly hand-drawn, not like a photograph"
  (Figure 1.5, the Hawthorne relay room).
- **Keep characters and places original.** Ask for "completely original, not resembling any existing
  character, mascot, or real theme park", and check the result: the first theme-park scene came back
  with a castle much like a famous park's, so it was redone with a Ferris wheel and carousel.
- **Recurring characters:** in one conversation, "the same raccoon character performer from Image 5"
  keeps a character consistent across figures (Figures 2.12 and 2.14).
- Banners sometimes come back 16:9 (1672×941) rather than 3:2, which suits a banner.
- **Always set ChatGPT's thinking effort to Medium, never Instant** (Ross's standing rule). It's the
  pill beside the microphone in the composer: click it and drag the slider to the middle stop. Check
  that it reads "Medium" before sending each prompt.
- **People came from Ross's character model sheets.** Twenty original characters live in
  `chapter2-job-analysis-and-personnel-products/img-anime/Models/` (Amina, Aurora, Ben, Charlie, Evelyn,
  Frankie, Gabriel, Gladys, Hank, Janelle, Kenji, Malik, Marisol, Mateo, Mina, Priya, Rowan, Samir,
  Teresa, Winston), so the book's cast doesn't all share one face. Assign them to roles at random
  (section 3d), keep a character in a recurring role, and attach each sheet to the prompt that uses it.
- **Vary the expressions.** Give every named person a specific, different expression (panicked,
  deadpan, yawning, skeptical, laughing) instead of letting ChatGPT default to the same pleasant smile.

The original flat style, used for the diagrams, opened like this:

> I'm illustrating a free college textbook on Industrial/Organizational (I/O) Psychology. Please
> create a set of images in one consistent house style: clean, modern flat editorial vector
> illustration, a deep navy (#1E3A6E) and teal (#14B8A6) palette with small warm amber accents,
> soft shadows, plenty of white space, and diverse, friendly-looking people.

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

## 3c. The film-style scenes (December 18, 2026)

All 17 came from one ChatGPT conversation (https://chatgpt.com/c/6b26059c-5ce0-83e8-ad64-3514dba3b1fd)
that began with the section 2 paragraph. Ten are new scenes added to Chapter 2 between the existing
figures, purely for visual interest; seven replace older flat-style scenes. These rows supersede the
earlier prompts for the same files in sections 3 and 3b. Figure numbers are the page's.

| File | Figure | Prompt (after the style paragraph) |
| --- | --- | --- |
| ch2 `peter-principle.webp` | 2.3 | A newly promoted manager, still wearing the sharp suit from their days as the company's star salesperson, sits at a big desk in a glass-walled office, buried under towering piles of paperwork, a ringing phone, a sea of sticky notes, and an overflowing wall calendar, hand in hair, looking overwhelmed. On a shelf behind them, gold sales trophies from the old job catch the light. Two team members wait in the doorway holding laptops and questions. Through the window, a city skyline under huge afternoon clouds. |
| ch2 `analyst-interview.webp` | 2.5 | In a sunny parking lot, a job analyst with a notepad sits at a small folding table interviewing a young brand ambassador in a red-and-yellow uniform, who gestures enthusiastically while describing the job. Behind them, a giant vehicle shaped like a hot dog in a bun is parked, and a second ambassador and a supervisor wait nearby holding coffee cups. Big summer clouds overhead. |
| ch2 `undercover-boss.webp` | 2.6 | A company executive working a shift undercover at a busy fast-food drive-through window, in an obvious disguise (a fake mustache, a cap pulled low, thick glasses), fumbling a crooked headset and a tipping tray of drinks, while a calm, experienced young employee patiently shows how it's done. A driver waits in a car outside the window. The corner of an expensive silk tie peeks out from under the uniform collar. Witty. |
| ch2 `onet-discovery.webp` | 2.7 | A college classroom in late afternoon light. An instructor stands beside a large projection screen showing a website made of a grid of occupation icons (a stethoscope, a hard hat, a paintbrush, a laptop, a chef's hat, a gavel, a wrench, a microscope, a guitar, an airplane). Students lean forward with wide eyes, some pointing at the screen, some already looking it up on their phones and laptops. |
| ch2 `character-performer.webp` | 2.12 | At a sunny amusement park with a Ferris wheel and a striped carousel tent in the background, a costumed performer dressed as an original, friendly, fuzzy raccoon character in a teal vest kneels to sign a little girl's autograph book with an oversized pen held in a big furry glove. A line of families waits behind a velvet rope; a blazing sun and heat shimmer show it's a very hot day. The raccoon must be completely original, not resembling any existing character or mascot. |
| ch2 `paq-scroll.webp` | 2.13 | An office worker sits at a desk, pencil in hand, staring in disbelief at an enormously long questionnaire that unrolls off the desk like a scroll, across the floor, out the open door, and far down a long hallway, covered in rows of tiny checkboxes and rating bubbles drawn as simple lines and boxes (no readable words). A wall clock and a window showing the sunset suggest the hours passing. Witty. |
| ch2 `critical-incident-hug.webp` | 2.14 | The same raccoon character performer from Image 5, at the same amusement park. A crowd of guests has gathered to meet the raccoon, who has waved them aside to walk to a little boy in a wheelchair at the very back of the crowd and kneel to give him a big, warm hug. The boy is beaming, his parent smiles with a hand over their heart, and a nearby guest wipes away a happy tear. Heartwarming. |
| ch2 `street-interview.webp` | 2.16 | On a busy city sidewalk with power lines and tall buildings, a friendly street interviewer (a generic character, not any real person) holds out a handheld microphone to a smiling passerby in hospital scrubs, while a camera operator films over the interviewer's shoulder. People in all kinds of work outfits (a chef's jacket, a hard hat and safety vest, business casual, a delivery uniform) stroll past, a few turning to look. |
| ch2 `ballplayer-vs-surgeon.webp` | 2.18 | A giant old-fashioned brass balance scale standing on a city plaza under a dramatic sky. On the low side, a grinning professional baseball player in a plain generic uniform (no team names, numbers, or logos) holds a bat while sitting on a towering heap of money bags, so heavy that the pan has sunk to the ground. On the high side, lifted into the air, a neurosurgeon in scrubs, a surgical cap, and magnifying surgical loupes holds a much smaller stack of money bags and looks down, puzzled. Witty. |
| ch2 `equal-pay.webp` | 2.19 | At a construction site with a crane and a half-built building frame under big clouds, two coworkers, a man and a woman, stand side by side in identical hard hats and safety vests holding the same tablets, clearly doing exactly the same job. Each holds up their paycheck: the man's unrolls much longer, curling to the ground, while the woman's is noticeably shorter. She raises an eyebrow at the difference with a wry look, and he glances over, surprised. |
| ch2 `hero-banner.webp` | banner | A chapter banner for a chapter on job analysis, composed like a film's key art: in the center, a curious job analyst holding a clipboard and a magnifying glass, and around them four workers mid-task: a young driver in a polo shirt standing beside a giant vehicle shaped like a hot dog in a bun, a theme park performer in a fuzzy brown bear costume with the bear head tucked under one arm, a video game tester at a monitor with a controller and a notepad, and a barista steaming milk. Behind them, a city skyline under towering clouds. |
| ch2 `wienermobile.webp` | 2.2 | A giant 27-foot vehicle shaped like a hot dog in a bun is parked at a sunny outdoor community fair with striped tents and string lights. In front of it, a smiling young brand ambassador in the red-and-yellow uniform from Image 2 hands small toy whistles shaped like hot dogs to a line of delighted visitors of all ages, kids reaching up excitedly. Festive mood, big summer clouds. |
| ch1 `hero-banner.webp` | banner | A chapter banner for an opening chapter, "What Is I/O Psychology?", composed like a film's key art: a lively side-by-side cross-section of different workplaces flowing into one another: an office worker typing at a laptop by a sunny window, a warehouse worker scanning a package among tall shelves, a barista behind a busy coffee counter, and a small team brainstorming at a whiteboard covered in simple doodled charts (no writing). Subtle hints of measuring work woven in: a stopwatch on a wall, a clipboard, a bar chart on a monitor. City skyline and towering clouds visible through the windows. |
| ch1 `hawthorne-relay-room.webp` | 1.5 | A historical scene from the late 1920s Hawthorne studies at an electrical factory near Chicago. Same linework and style, but with a warm, faded sepia-and-amber flashback palette so it clearly reads as the 1920s; it must look clearly hand-drawn, not like a photograph. Five women in late-1920s work dresses and bobbed hair sit in a row at a long wooden workbench, each assembling small telephone relays from trays of tiny metal parts, in a bright factory test room with tall industrial windows and dust motes in the slanting light. A man in a 1920s three-piece suit stands to one side with a clipboard, watching and taking notes. Calm, focused mood. |
| ch1 `hanoi-rat-bounty.webp` | 1.7 | Back to the normal palette, as a witty scene: a smug, self-satisfied rat with no tail (just a tiny bandage where the tail used to be) strolls confidently down a street in early-1900s French colonial Hanoi, with shuttered colonial buildings, balconies, and tropical trees under towering clouds. On the wall beside it hangs a bounty poster that reads exactly "1 CENT PER RAT TAIL" above a simple drawing of a rat tail. Friendly, witty tone, nothing gross. The poster text is the only text in the image, spelled exactly. |
| ch1 `call-time-cartoon.webp` | 1.6 | (Replaced the single-panel version, which didn't land the joke.) Please redo Image 16 as a four-panel comic strip in the same style, laid out as a 2-by-2 grid of panels with thin white gutters (reading order: top left, top right, bottom left, bottom right), wide landscape 3:2 overall. Panel 1: at home, a frustrated customer sits by a blinking internet router, phone to their ear, calling tech support; speech bubble: "Hi, my internet keeps cutting out..." Panel 2: in a busy call center, the agent with the headset from Image 16 cuts the caller off, yelling into the headset; speech bubble: "Unplug it and plug it back in!" Panel 3: the agent cheerfully slams the hang-up button on the desk phone, no words. Panel 4: the beaming manager from Image 16 stands proudly in front of a big wall screen showing a line chart of call times plunging downward, with an arm around the agent; speech bubble: "This new call script is really increasing efficiency!" The only words in the image are the three speech bubbles, spelled exactly as written. Panel 3's hand came out backward (a left hand on her right arm) twice, through vague fixes like "correctly oriented hand" and "move the thumb to the other side". What worked was spelling out the anatomy: "she reaches with her RIGHT arm toward the phone, which sits on her right side (the viewer's left), so the hand must be a RIGHT hand. In your drawing the thumb is on the far side and the curled fingers face the viewer, which makes it a LEFT hand. Draw a right hand seen from the back, palm down: the THUMB on the NEAR side (closest to the viewer, next to the index finger), the PINKY on the FAR side; the index finger presses the button and the other fingers curl under." Zoom in on hands in every result (crop and enlarge with Pillow). |
| ch1 `target-greeting.webp` | 1.4 | Inside a bright big-box department store, two retail employees in plain red shirts, khaki pants, and lanyards with blank name badges stand at a checkout lane, beaming and waving a warm hello at a shopper who approaches with a cart full of household goods. A coworker restocks a shelf in the background, also smiling. The question the image should raise: genuinely friendly, or just following the rules? No store branding anywhere. |

Every word in the images with text (the rat poster and the call-center strip's three speech bubbles)
was proofread. ChatGPT's viewer crashed again for the strip, so it was saved from the chat page with a
script that fetches the image and downloads it as a blob (`fetch(img.src)`, then an `<a download>` link). The `optimize_images.py` mappings used ChatGPT's file names, for example
`"Overwhelmed Executive in a Busy Office.png=peter-principle"` and
`"Collaborative Workspaces in Action.png=hero-banner"`. The film-style images run 250–450 KB each as WebP.

## 3d. The cast redraw (December 18, 2026)

Ross pointed out that most characters looked alike and wore the same smile, and supplied twenty
character sheets (`chapter2-job-analysis-and-personnel-products/img/Models/`, 1536×1024 PNGs, not
committed). Every scene with people was then redrawn in one conversation
(https://chatgpt.com/c/6b261edb-389c-83e8-9530-c9477242bb3e), at Medium effort. The Hawthorne relay
room (a 1920s historical scene) and the rat scene (no people) were left alone.

**Assignment.** Roles were drawn at random with a fixed seed (20261218), skipping impossible fits
(older characters weren't given "young" roles, Gabriel, a wheelchair user, got seated roles, and the
equal-pay scene needed a man and a woman), and balanced so each character appears two or three times.
Recurring roles stay with one character: Amina is the Hotdogger in Figures 2.2 and 2.5 and the
Chapter 2 banner, Mateo is the job analyst in Figure 2.5 and the banner, and Mina and Ben are the
agent and manager in every panel of the call-center strip.

| File | Cast (expression) |
| --- | --- |
| ch2 `hero-banner.webp` | Mateo, analyst (squinting through the magnifier); Amina, driver (waving, laughing); Priya, bear performer (sweaty, fanning); Janelle, game tester (tongue out, concentrating); Frankie, barista (sly half-smile) |
| ch2 `wienermobile.webp` | Amina, ambassador (laughing); Aurora, visitor (openmouthed delight) |
| ch2 `peter-principle.webp` | Teresa, new manager (eyes squeezed shut, gritted teeth); Hank (impatient, eyebrow raised); Mina (anxious, biting lip) |
| ch2 `analyst-interview.webp` | Mateo, analyst (furrowed focus); Amina (mid-sentence, gesturing); Samir (yawning); Rowan, supervisor (checking watch, skeptical) |
| ch2 `undercover-boss.webp` | Evelyn, undercover executive (panicked grimace, no fake mustache); Malik, employee (amused smirk); Gladys, driver (deadpan) |
| ch2 `character-performer.webp` | Ben (grumpy, mopping brow); Frankie (resigned squint, with prosthetic leg) |
| ch2 `critical-incident-hug.webp` | Malik, the boy's parent (tearful, hand on chest); Gladys (stern face crumpling, dabbing a tear) |
| ch2 `paq-scroll.webp` | Gabriel, in an ordinary office chair (stunned, pencil slipping) |
| ch2 `street-interview.webp` | Mateo, interviewer (eager grin); Janelle, nurse (sheepish laugh); Evelyn, camera (squinting); Mina, chef (annoyed); Samir, hard hat (nosy) |
| ch2 `ballplayer-vs-surgeon.webp` | Marisol, ballplayer (smug, blowing a bubble); Charlie, surgeon (bewildered) |
| ch2 `equal-pay.webp` | Hank (guilty grimace); Teresa (deadpan side-eye) |
| ch1 `hero-banner.webp` | Ben (baffled at laptop); Amina, warehouse (determined); Rowan, barista (flustered); Winston (laughing); Priya (doubtful); Kenji (eureka) |
| ch1 `target-greeting.webp` | Aurora (rigid forced grin); Marisol (genuine laugh); Hank, shopper (taken aback); Rowan, restocker (bored) |
| ch1 `call-time-cartoon.webp` | Gabriel, customer (exasperated); Mina, agent (yelling, then smug); Ben, manager (beaming) |

**What worked.** The first message set out the method once: "For each request I'll attach the
current illustration first, then the character sheets. Keep the current illustration's composition,
setting, camera angle and story, but replace each person with the character I name, matching that
character's face, hair, skin tone, build, age, glasses and other features from their sheet exactly
(clothing can change to fit the role)… Do not give everyone the same pleasant smile; use the specific
expression I give each person." Each later prompt attached the current `.webp` plus the sheets in
order, named each person in capitals with a few identifying features in parentheses ("MATEO (second
attachment: curly black hair, thin mustache)"), and gave each one an expression. The short
descriptions matter: with four or more people, ChatGPT twice swapped faces between characters (Figure
2.5 and the Chapter 2 banner) until a follow-up listed each character's features again. Other fixes:
an Apple logo on a laptop (painted out locally with Pillow), three-stripe cleats (asked for plain
black), and Hank's sheet shows a branded beanie, so say "plain beanie with no logo". The strip's
panel-3 hand came out right the first time once the anatomy wording from section 3c was included.
Rejected versions are kept in `img/Original/` with the reason in the file name.

**Ross's review (December 19).** Three fixes and one cut: Teresa in Figure 2.3 had two arms coming
from one shoulder (fixed by naming which arm goes where: "Teresa's RIGHT arm, on the viewer's LEFT,
bends up so the RIGHT hand clutches the hair; the LEFT arm extends to the viewer's right holding the
phone"); Evelyn's fake mustache in the drive-through scene looked bizarre and was removed; Gabriel
was put in an ordinary office chair in the PAQ scene; and the O*NET classroom scene was dropped from
Chapter 2 altogether, so scene figures after 2.6 are one number lower than in section 3c. Check every
person for arm count and which shoulder each arm leaves from, not just the hands. Fix files are
`Cast2 <web-name>.png` in `img/Original/`.

## 3e. The photo-real switch (December 20, 2026)

Ross: "the anime idea is cute and fun, [but] it probably distracts from the textbook." All sixteen
scenes were remade as photo-real images in one ChatGPT conversation (Chat mode, effort Medium),
with Ross's 41 headshots assigned at random (seed 20261220) and the same person kept in a recurring
role (the analyst and the driver across Figures 2.2, 2.5 and the banner; the raccoon performer in
2.11 and 2.13). Ross's choices: AI-generated faces (not real people), historical scenes as labeled
re-creations, the call-center strip as a traditional newspaper comic with original characters, and
diagrams left alone. The anime files were copied first to `chapter1-.../img-anime/` and
`chapter2-.../img-anime/`. Originals are `Photo <web-name>.png` in `img/Original/`.

What needed fixing:

- **Leftovers from the previous image.** The Chapter 1 banner came back with the warehouse worker
  wearing the bear-costume legs from the Chapter 2 banner. Say "no costumes or leftovers from earlier
  images" when the next scene changes setting.
- **Extra hands** still happen (a stray hand behind the whiteboard presenter). Fixed by naming what
  each of that person's two hands does.
- **A costume worn, not standing beside him:** "he is clearly wearing the costume himself from the
  waist down ... the separate bear head, empty, tucked under his left arm."
- **Logos slip in on gear:** a swoosh-like mark on a cleat and a badge on a camera were painted out
  with Pillow (sample the dark color just beside the mark and fill only the light pixels).
- **Made-up writing:** the Hanoi poster's small print came back as fake Asian characters; asking for
  "small, faded French-style printed text, as a 1902 colonial notice would have" fixed it.
- **ChatGPT sometimes errors on a generation** ("The image generator encountered an error").
  "Retry Image N" works without resending anything.

## 4. Downloading

Download from ChatGPT in a normal browser (Chrome): click an image to open ChatGPT's full-screen
viewer, then click the download arrow at the top right. Chrome saves a PNG named after ChatGPT's
title for the image (for example `Proud Rat on Colonial Hanoi Street.png`), to `~/Desktop` on Ross's
machine. The viewer's left strip has a thumbnail for every image in the conversation (buttons named
"Generated image 1", "Generated image 2", and so on), so one open viewer can download them all in
turn. Move the PNGs into the chapter's `img/` folder.

Claude Code note: the Claude desktop app's built-in browser pane can generate images in ChatGPT
but cannot save them (its save dialog writes no file, and copying the image is blocked). Generate
and download through Claude in Chrome instead, then move the files from wherever Chrome saved
them. Two more things learned there:

- Type each prompt as one paragraph. A line break in typed text presses Enter, which sends the
  first line to ChatGPT on its own.
- To attach an image (to have ChatGPT correct it), upload the file to ChatGPT's "Attach photos"
  file input with Claude in Chrome's file-upload tool rather than clicking the button.
- In the full-screen viewer, arrow keys don't change images: click the thumbnail buttons (found by
  name with Claude in Chrome's `find` tool), then the download arrow. Chapter 2's first batch could
  not be downloaded this way because the viewer crashed; by December 18 it worked.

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
