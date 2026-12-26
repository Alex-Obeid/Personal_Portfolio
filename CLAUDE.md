# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A single-file, dependency-free personal portfolio. `index.html` (~200 KB) holds all markup,
CSS and JS. No build step, no framework, no package manager, no tests. The only external
dependency is Google Fonts.

`README.md` (~34 KB) and `DESIGN-SYSTEM.md` (~18 KB) are thorough. **Grep them for the
section you need rather than reading them whole** — the same goes for `index.html`, which is
~56k tokens.

## Commands

`file://` works for everything. For a server:

```bash
python -m http.server 5500
```

There is no build, lint or test command. Six optional generators:

```bash
python tools/build-icons.py           # → icons/ · 5 PNGs + favicon.ico
python tools/build-logo-masks.py      # → images/company-logos/masks/ + writes into index.html
python tools/build-design-system.py   # → design-system/ (23 preview cards + stylesheets)
python tools/build-banner.py          # → docs/banner.png + palette.png
python tools/build-resume-pdfs.py     # → cv/ · both CVs as PDF (needs Word)
python tools/build-wip-gif.py         # → images/under-construction.gif
```

**Edit the generator, never its output.** `build-logo-masks.py` is the one that writes *into*
`index.html`, replacing everything between the `══ masks: generated … ══` and `══ end masks ══`
comments. Hand edits there are silently discarded.

## Architecture

### Routing

A hash-routed SPA with no router library. Every `<section>` is a page; exactly one carries
`.active`, the rest are `display:none`. Sections: `home`, `projects`, `project-detail`,
`typing`,
`formula-student`,
`contact`, `cv`, `easter`.

`navigate()` plays the three-bar sweep, swaps the section at `SWEEP_SWAP` (380 ms) and
releases the entrance at `SWEEP_REVEAL` (620 ms). **The sweep is only opaque from 301 ms to
671 ms**, so the swap must stay inside that window; it was at 730 ms, which is 60 ms after
the cover opens, and the outgoing page was visible down the left fifth of the screen when
the swap landed. `routeFromHash()`
runs on load and `hashchange`.

The detail page carries its project in the hash — **`#project-detail/<idx>`** — so a reload or
a shared link restores the project page. A bare `#project-detail` has nothing to fill the
template with and falls back to `#projects`.

### Territories

Colour is applied as **territories** — full-bleed panels carrying `data-territory="ink"` or
`="vermillion"` that redefine semantic custom properties. Three brand colours only: `--paper`
`#f0ebe1`, `--ink` `#0a0a0a`, `--orange` `#f05a00`.

**Build against the semantic tokens (`--fg`, `--bg`, `--accent`, `--rule`), never the raw brand
colours.** A component using `var(--ink)` disappears on the Ink panel. On the vermillion ground
`--accent` resolves to ink, not orange.

### Momentum scrolling — the thing most likely to bite

Desktop scrolling is eased in JS: a rAF loop lerps the **real document scroll position**
(not a transformed wrapper, which would break the `position:sticky` three sections depend on).

> **Scroll-linked animation is driven from `ssApply()`, not the `scroll` event.** Programmatic
> scrolls fire `scroll` unreliably. `ssApply()` calls `updateCylinder`, `updateSoftwareReel`,
> `updateGallery`, `updateGfxScroll`, `updateNavTerritory`, `updateCanvasTerritory`. Anything
> new that tracks scroll position belongs there too.

Touch is excluded (`pointer:fine`) and the whole thing is off under `prefers-reduced-motion`.

### The pinned-stage pattern

Three home panels pin a stage and consume scroll from a tall wrapper. Same shape each time —
wrapper `height: 100vh + n × step`, a `position:sticky; top:0; height:100vh` child, and a JS
`update*()` that derives progress from `-wrapper.getBoundingClientRect().top / (offsetHeight - vh)`:

| Panel | Wrapper | Step |
| --- | --- | :-: |
| 02 Project gallery | `.px-wrap` | horizontal travel |
| 03 Skills | `.cyl-wrap` | `--cyl-step` 64vh |
| 04 Software reel | `.sw-sect` | `--sw-step` 40vh |

Each falls back to a static layout on touch / reduced motion, because pinning a multi-screen
stage would swallow vertical swipes.

Use `getBoundingClientRect()`, never `offsetTop` — `.terr` is `position:relative`, so
`offsetTop` is relative to the panel, not the document.

### Card badges

`numberProjects()` fills every `.brick-wm` in `#projects` from DOM order, the same way
`numberSections()` does the home slivers. **The numbers in the markup are a JS-off fallback
only** — at runtime they are overwritten, so reordering cards renumbers them and hand-editing
a badge alone changes nothing once the script runs.

It counts **every `.proj-brick`**, not only those carrying `[data-proj]`. Two kinds of card
have no project index behind them: the spotlight banner, which navigates to a programme
section, and an `.is-wip` card whose page does not exist yet. Keying off `[data-proj]`
skipped both and shifted every badge after them.

### Under-construction cards

A `.proj-brick` marked **`.is-wip`** keeps its place on the page before its project page
exists. It carries no `onclick` and no `data-proj`, shows the toolbox animation
(`.wip-icon`, `images/under-construction.gif`) in place of a photograph, and reads
`Under Construction` in the state line.

That animation is recoloured from `icons/construction.gif` by **`tools/build-wip-gif.py`**,
into greys rather than the brand colours: an orange toolbox shouted louder than a card
marked "not built yet" should. The box's white pockets are painted out there too. It keeps
an opaque `--paper` ground rather than going transparent, because its hammer
head is pure white and touches the white background with no outline between them: flood
filling the background deletes the head along with it. `.is-wip .brick-visual` is set to
`--paper` so that ground is invisible, which is also why **the card cannot take an ink or
vermillion colour class** the way the others can.

The whole hover contract is gated behind `.proj-brick:not(.is-wip)`, so a card that cannot
be opened does not invert, lift its CTA or wipe in its accent bar. Add the gate to any new
`.proj-brick:hover` or `:active` rule, or a dead card will start pretending to be live.

### Page headers

Every inner page opens with `.page-header`: a vermillion **mark** in the left column, the
title beside it, and **no rule above either** — the mark and the type carry the head on
their own, and a full-width hairline over every page read as a lid shut on it. The mark is the same icon the nav carries for that page, so the header
answers the link you clicked; the two easter eggs take the triangle and the square from
`.footer-eggs` for the same reason.

It used to be an `01`-`04` numeral. **Do not put numbers back.** The count existed only in
the markup, the home page never showed its own numbers at a legible size (`.spec-mark` is
`.54rem` in `--fg-2`), so the system never read as one, and every new page meant
renumbering the rest. A new page now adds its icon and nothing else moves.

The marks are far **heavier** than the nav's hairline outlines, because beside Archivo Black
at 4.4rem a thin icon reads as a smudge. **The three page marks are Alex's own artwork**,
not the nav paths reused: he supplied them as bitmaps, which were traced to paths and
inlined. The sources are in `images/icon-src/`. Every mark is one filled path under
`fill-rule:evenodd`, which is what lets the document's outline and its three rules fall out
of a single subpath list, so `.page-tag` can set the paint for all five. Box is
`clamp(2.4rem,5.4vw,4rem)`.

### Section slivers

The numbers are not in the markup. Each mark is an empty `<span class="spec-mark"
data-section="Name">`, and `numberSections()` walks `#home [data-section]` in DOM order filling
in `Name · NN`. Insert, remove or reorder a panel and the rest renumber themselves.

### Project pages

A `PROJECTS` entry carrying a **`story`** array renders the showcase template on the detail
page: one statement, a spec strip, captioned figures and clips, a symptom/fix log and
reserved `slot` placeholders. Entries without one keep the short body + gallery template.

**The page is a media run. It has no chapters and no body paragraphs.** Text that survives
is a caption, a spec value, a log row or a label, and if something needs a paragraph to
explain it the picture is wrong. Wheel Hub CNC Machining is the reference implementation.
Before writing a new one read the README's *Project pages: the showcase template*, which
sets the word budget, the voice and the block order.

This replaced a seven-chapter case-study arc. That version ran the Wheel Hub page to
12,959px, about seventeen screens, on 1,167 words, and it read as a blog rather than as
work being shown. **Do not reintroduce `ch`, `lede`, `p` or `ops` blocks**, nor the
contents rail in the sidebar, which existed only to navigate the chapters.

The spec strip is deliberately the same component as **`.fs-spec`** on the programme page:
same column counts, same breakpoint, same label-over-value type. Change one and change the
other, or the site grows two spec strips. It carries what the sidebar does not, so do not
repeat Year, Role or Project State in it.

Reserved `slot`s go at the end, together. One opening the media run made the page lead on
an absence.

`stSync()` runs the clips that are on screen, recomputing from positions on each
IntersectionObserver callback rather than trusting the entry that fired.

### Programme sections

**Formula Student is a programme, not a project**: multi-year, several sub-projects,
ongoing. It is its own `<section id="formula-student">` rather than a `project-detail`
render, because that template is built around one hero and one body. The spotlight banner
on `#projects` navigates there instead of calling `openProject()`.

Seasons are full-bleed `.terr` panels and alternate ground (01 ink, 02 paper), so the
division uses the territory system rather than invented chrome. Sub-projects inside a
season are ordinary `.proj-brick` cards in a fixed `.fs-grid`, so the whole inversion
contract comes for free, and each is a real `PROJECTS` entry so it opens the normal detail
page. They deliberately have **no card on `#projects`** — listing them twice would bury the
rest of the work.

A sub-project entry carries **`parent:'formula-student'`**, which points the detail page's
back button at the programme instead of the projects list. It lives on the entry rather
than being passed into `openProject()` so that a reload straight onto `#project-detail/<n>`
still comes back to the right place. `RETURN_LABELS` maps the parent id to the button's
wording.

### The CV page

`#cv` transcribes **`docs/Resume/Alex_Obeid_Resume_General.docx`**, section for section.
The `.docx` is the source: edit it, then bring the copy across. `.cv-key` is the left
column used for a label instead of a date (it shares `.cv-year`'s rule), and `.cv-nest`
is a sub-engagement inside an entry — an FS season, one client's job inside a post —
hairline on the left, its own dates or client stacked under the title. **Stacked, not
right-aligned**: on one line the meta only stayed right while the pair fitted the column,
so the single overlong title wrapped and its client jumped left while the others did not.

**There are two CVs and the cover asks which.** The page ends on `.cv-cover`, a button
faced with `images/blurred-resume.png` — the CV's own first page, blurred. That image's
file is cropped to the sheet. **From 1180px it rides the right-hand gutter**: `.cv-layout`
becomes a grid of the 700px measure plus a `.cv-aside`, which is `position:sticky` at
`top:104px`, so the download stays in reach however far down the CV you read. There the
whole portrait sheet shows and the bar runs **vertically** down its right edge
(`writing-mode:vertical-rl`; in that mode a flex row already flows top to bottom, so the
spans keep their order). Below 1180px there is no gutter, the aside stacks back under the
text at the measure, and the base rules give it the old wide band with a 2:1 window and a
horizontal bar. Either way the bar carries `--accent` from the start and inverts to ink; its
arrow bobs on a loop that reduced motion switches off.

Two traps in that media query. Its rules **must sit after the base `.cv-cover` ones** — a
media query adds no specificity, so placed above them the page kept `aspect-ratio:2/1` and,
with `left:0` still winning, pinned the stripe to the wrong edge. And the sheet is capped at
`max-height:calc(100vh - 150px)`: a sticky element taller than the viewport pins its top and
you can never scroll to the rest of it. `.cv-cover` is the **only rounded
corner on the site** — `border-radius:10px` on the `img`, set a little wider than the ~8px
corners baked into the artwork so it hides the cream they leave behind. **On the picture
only**: the bar stays square like every other control. No keyline either, since a border
cuts across the rounding. `openCvPicker()` shows
`#cv-picker`, a body-level modal; both choices are `<a download>` pointing at real PDFs
in `cv/`, written by `tools/build-resume-pdfs.py` from the two `.docx` sources. **Rerun
that script after editing a resume** or the site keeps serving the old PDF.

The dialog's markup is at body level, not inside `#cv`, because it is `position:fixed`
and the section's `.fade-in` animates a transform — an animating ancestor would become
its containing block. It catches `wheel` and calls `stopPropagation()`: the momentum
scroller eases the document from its own `window` listener, so cancelling the default
alone would still have let the page glide behind the modal.

### Easter eggs

Two, both reached from keylined 34px marks in `.footer-eggs` at the footer's right: the
triangle opens Snake at `#easter`, the square opens the typing test at `#typing`.

**Both guard their keyboard handling on their own section being `.active`.** There are two
global `keydown` listeners now, and without the guard Snake would eat keys on the typing
page and the typing test's Tab-to-restart would fire everywhere on the site.

The typing test takes all its text from **one hidden full-bleed `<input>`** rather than
from `keydown`. The input's value mirrors the live word, so typing, backspace and space all
arrive as a single value change, and the whole thing is diffed on `input`. That is what
makes a phone work, where `keydown` is unreliable under an IME. It is also why space does
not scroll the page: focus is inside an input, not on the body.

`ttPlaceCaret()` measures rendered text to position the caret and to break lines, so it
re-runs on `document.fonts.ready` for the same reason `layoutCylinder()` does.

## Invariants

- **`overflow:clip`, never `overflow:hidden`** on panels. `hidden` creates a scroll container
  and kills `position:sticky`. Note `clip` opens no block formatting context, so margins still
  collapse through it.
- **No shadows anywhere.** Hover and press invert colour instead. `--snap`
  (`.16s cubic-bezier(.4,0,.2,1)`) is the standard transition.
- **Hairlines, not borders** — `1px`. Weight comes from type, not from thicker rules.
- **Content stops at `--shell` (1260px); the panel behind it does not.** `section` grows
  its inline padding past ~1356px instead of letting the content spread. Do not cap a
  panel's own width to achieve this — the full-bleed colour blocking is the design.
  `#home` and `#formula-student` opt out with `padding:0` because their `.terr` panels
  pad themselves. **`#home` reapplies it internally** as `--home-gutter`, the same
  expression, set on `#home` and used by the static content only: `.terr-min`'s padding
  (panels 01 and 05), the slivers, the gallery's head band and progress rule, and the
  reel's row. The three pinned stages keep the whole viewport — travel, the
  viewport-fixed highlight gradient and `layoutCylinder()`'s measuring all read the
  stage's own width, so narrowing one changes the mechanic rather than the margin.
  `#formula-student` has not been brought across yet and is the one page still off the
  shell axis.
- **Square corners everywhere except the CV cover's picture**, whose radius belongs to
  that artwork rather than to the design language. Not even its own button takes it.
- **`openProject(idx)` takes a raw array index that does not match the card badge.** Append to
  `PROJECTS`, never insert, or every existing handler repoints.
- **Everything under `images/` and `icons/` is lowercase kebab-case, no spaces.** Deploy is
  Linux-backed and case-sensitive; Windows is not, so a mismatch 404s only in production.
- **`mask-image` is CORS-restricted** and Chrome gives every `file://` document an opaque
  origin. Masks must be inlined as `data:` URIs or the element paints *nothing* when the page
  is opened from disk.
- **Never put a `transform` on an ancestor of `.sw-list li`** — it would make that element a
  containing block and collapse `background-attachment:fixed` to `scroll`, killing the reel's
  highlight. Move things with `top` instead.
- **Text fitting must wait for fonts.** `layoutCylinder()` measures rendered text width and
  re-runs on `document.fonts.ready`; fallback metrics oversize by ~13%.
- **Never use a bare `<nav>` outside the site header.** The header is styled through an
  element selector — `nav{position:fixed;top:0;left:0;right:0;height:68px}` — so any other
  `<nav>` inherits the whole bar and pins itself to the top-left of the viewport, leaving
  the flow and collapsing its parent. This already happened to the case-study contents
  rail. Use `<div role="navigation">`. `nav` and `section` are the only bare element
  selectors in the stylesheet.
- **On a story project, `gallery` is read only by the home showcase.** `SHOWCASE_ROW`
  references `PROJECTS[n].gallery` directly and `pxGroup()` has no video branch, so an
  `.mp4` left in that array renders on the home page as a tile labelled with its own file
  path. Stills go in `gallery`, clips go in `story`. Only the first `PX_PLATES` entries
  reach the home row, so an `.mp4` can hide beyond that cut and surface later.
- **The home row's numbers are read from the project cards, never written down.**
  `pxBadgeNum()` looks up each showcase entry's `.brick-wm` on `#projects` — by `data-proj`
  where the card has one, else by the card's title. Hardcoding them is how all four came to
  disagree with the cards: the numbers come from DOM order, and the projects page has been
  regrouped more than once since they were written.

## Editing this file safely

`index.html` is one very large file, so edits are usually scripted. Two mistakes have already
cost real damage here:

- **Never `.replace()` a single letter as a placeholder.** A `.replace('D', '—')` turned
  `'DM Mono'` into `'—M Mono'` and `Design` into `—esign`.
- **Anchor slices on text you have just verified is unique.** A slice anchored on
  `/* Was a .62rem mono label` matched a *different* rule's comment and deleted ten rules
  between it and the next anchor.

After a scripted edit, verify: the file still decodes as UTF-8, `{` and `}` balance, and
`grep` finds the new text exactly once.

## Known debt

Documented in the README's Gotchas, but worth knowing before you touch related code: the
contact form POSTs to Web3Forms but still carries a placeholder access key, so until that is
filled in it falls back to `mailto:`; project cards are `<div onclick>` and
not keyboard-reachable; the home bio is `contenteditable` and edits save nowhere; there is no
print stylesheet; images are unoptimised; most project galleries are labelled placeholder
tiles, not real photography.

## Where things stand

Everything described here is on `main` and has been checked in a browser.
**Nothing has been pushed** — `origin/main` is a long way behind local.

### Built
- Five project cards and a Formula Student programme section
- **Wheel Hub CNC Machining** is the one full project page, and the reference for the format
- Two easter eggs behind the footer marks: Snake (triangle), typing test (square)
- The CV page, transcribed from the general resume, with a picker that downloads either
  CV as a PDF

### Waiting on content, not on code

| Where | Needs |
| --- | --- |
| Wheel Hub page | two reserved `slot`s: the dimensioned drawing, the final 7075 part. The two CamWorks simulation slots were dropped when the page moved to the showcase template |
| Formula Student Season 02 | reserved panel, no sub-projects yet |
| FS sub-projects | all three are on the short template; each should graduate to a showcase `story` |
| Custom CNC Machine Design | `.is-wip` card with no `PROJECTS` entry behind it |
| Generic SUV CFD | the only card still without a photograph |
| Several galleries | labelled placeholder tiles rather than real images |

### Decisions already taken, do not quietly reverse

- **Case-study photography stays in colour.** Only the home hero portrait is graded. The
  design system's grayscale rule is a stated exception there, not an oversight.
- **No em-dashes joining phrases in visible copy.** Ranges and the Snake HUD placeholder
  keep theirs; those are a different construction.
- **The per-plate parallax is not used anywhere.** It was removed from the home gallery,
  rebuilt larger for a Formula Student gallery, and that was dropped too. See the README.
- **Formula Student is a programme section**, not a `project-detail` render.
- **Season 01 is a two-student proof of concept**, not the university's first car.
- **Page headers carry the nav's icon, not a number.** The `01`-`04` numerals were
  removed on purpose; see *Page headers*.
- **Project pages are a showcase, not a case study.** The seven-chapter arc was removed on
  purpose; see *Project pages*. Pictures carry the page and text backs them up.
- **`#projects` groups by discipline, not by Main / Minor tier.** Machining &
  Manufacturing and Design & Simulation, with the spotlight above them. Relative weight
  sits in each card's own size class rather than in a separate smaller grid, which is what
  the removed `.masonry-sm` used to do. A third Automotive Design group splits out of
  Design & Simulation once there is a second car-side project to put beside the SUV; one
  entry would read as an oversight.

### Git hygiene

**Stage explicit paths.** `git add -A` has three times swept Alex's own working-tree edits
into commits whose messages describe something else: a replaced render, deletions under
`docs/`, and two resume files. He edits the repo while work is in progress. Run
`git status --short` before committing and say what is being staged.

`archive/fs-parallax-gallery` tags the discarded Formula Student gallery, should any of it
ever be wanted back.

## Other agent configs

A Codex config exists at `~/.codex`. To bring any of it across (MCP servers, slash commands,
subagents, skills, instructions), reply `/import` to scan and list what's importable, then
`/import --yes=<digest>` using the digest the scan prints. If `/import` isn't available on this
surface, run `claude import` from a terminal instead.
