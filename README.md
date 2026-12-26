# Alex Obeid — Personal Portfolio

**A single-file, dependency-free portfolio for a mechanical engineering student.**
No build step, no framework, no package manager. Open `index.html` and it runs.

The design language is Swiss / International Typographic Style: heavy neo-grotesque type
at poster scale, flat colour blocking, hairline rules, and no depth effects anywhere.

<table>
<tr>
<td><b>Stack</b></td><td>One HTML file — markup, CSS and JS</td>
<td><b>Dependencies</b></td><td>Google Fonts. That is the entire list.</td>
</tr>
<tr>
<td><b>Pages</b></td><td>6 sections, hash-routed, no router library</td>
<td><b>Build</b></td><td>None. Six optional Python asset scripts.</td>
</tr>
</table>

### Contents

[Running it](#running-it-locally) ·
[Deploying](#deploying) ·
[Design system](#design-system) ·
[How the site works](#how-the-site-works) ·
[Adding a project](#adding-a-project) ·
[Project pages](#project-pages-the-showcase-template) ·
[Gotchas](#gotchas)

---

## The palette

Three colours. No blue, no green, no second accent, no success/warning set.

| Token | Hex | Role |
| --- | --- | --- |
| `--paper` | `#f0ebe1` | Warm cream. The default ground — never pure white. |
| `--ink` | `#0a0a0a` | Near-black — never pure `#000`. |
| `--orange` | `#f05a00` | Vermillion. The only chromatic colour. |

Applied as **territories** — full-bleed panels that redefine a set of semantic custom
properties, so a component adapts wherever it sits:

| Territory | Ground | Type | Accent |
| --- | --- | --- | --- |
| **Paper** (`:root` default) | cream | ink | vermillion |
| **Vermillion** | vermillion | ink | **ink** |
| **Ink** | ink | cream | vermillion |

> On the orange ground the accent is **ink, not orange**. Orange-on-orange does not exist.
> The accent is always whatever contrasts hardest with the ground.

Apply with `data-territory="vermillion"` or `="ink"` on any element.

**Build against the semantic tokens, never the raw brand colours.** A component using
`var(--fg)` works on all three grounds; one using `var(--ink)` disappears on the Ink panel.

> [!TIP]
> The full design language — tokens, type scale, graphics rules, measured contrast — lives
> in **[DESIGN-SYSTEM.md](DESIGN-SYSTEM.md)**, written so it can be handed to a designer or
> pasted into Claude as standalone context.

---

## Repository

| Path | What it is |
| --- | --- |
| **`index.html`** | The entire site: markup, CSS and JS in one file |
| **`DESIGN-SYSTEM.md`** | The design language as a portable spec |
| `design-system/` | Generated Claude Design bundle — 23 preview cards, `tokens.css`, `system.css` |
| `design-system-components/` | Delivered component library — 17 graphics + `GRAPHICS-SPEC.md` |
| `icons/` | Every app icon. `favicon.svg` is the hand-drawn source — AO monogram, A over O, vermillion dot in the counter. The rest (`favicon.ico`, `apple-touch-icon.png`, `icon-512.png`, `favicon-{16,32,48}.png`) are generated from the mark's geometry. |
| `images/` | Headshot, Planetary Gearbox photography, `blurred-resume.png` (the CV page's download cover), `under-construction.gif` (recoloured from `icons/construction.gif`), `icon-src/` (the page-header marks as standalone SVGs), and the company logos + generated `masks/` (inlined into the page — the files are the inspectable copy) |
| `docs/` | This README's banner and palette strip, and `Resume/` — the two CV sources as Word documents |
| `cv/` | The two CVs as PDFs, general and motorsport, generated from `docs/Resume/`. What the CV page's download picker serves |
| `tools/` | Six generators — see below |
| `.claude/launch.json` | Local dev-server config (git-ignored) |

Everything except the fonts — icons, paper grain, loading animation, all artwork, the
Snake game — is inline SVG, CSS or vanilla JS.

### Generators

**Edit the generator, never its output.** The next build silently discards hand edits.
`build-logo-masks.py` is the one that writes *into* `index.html` — it replaces
everything between the `══ masks: generated … ══` and `══ end masks ══` comments.

```bash
python tools/build-design-system.py   # → design-system/   (23 cards + stylesheets)
python tools/build-icons.py           # → icons/ · 5 PNGs + favicon.ico
python tools/build-banner.py          # → docs/banner.png + palette.png
python tools/build-logo-masks.py      # → images/company-logos/masks/ + the .lg-* block
python tools/build-resume-pdfs.py     # → cv/ · both CVs as PDF (needs Word)
python tools/build-wip-gif.py         # → images/under-construction.gif
```

---

## Running it locally

`file://` works for everything; nothing here needs a server. If you prefer one:

```bash
python -m http.server 5500
```

Then open `http://localhost:5500/index.html`.

## Deploying

Served from `main`. Any static host works — GitHub Pages, Netlify, Cloudflare Pages, plain
FTP. Upload `index.html`, `icons/`, `images/` and `cv/`, preserving folder structure **and
file-name casing** ([why](#gotchas)).

> [!NOTE]
> The icons live in `icons/`, not the repo root, so there is nothing at `/favicon.ico`.
> Every browser that parses the page uses the `<link rel="icon">` tags instead; the root
> path is only a fallback for clients that never see the HTML, so the cost is the odd 404
> in a server log.

> [!WARNING]
> **GitHub Pages is not enabled yet.** Repo → Settings → Pages → Source: *Deploy from a
> branch* → `main` / `/ (root)`. The site will then be at
> `https://alex-obeid.github.io/Personal_Portfolio/`.

<details>
<summary><b>Shipping the design system to Claude Design</b></summary>

<br>

`design-system/` is a ready-to-push Claude Design project: 23 self-contained preview
pages, each opening with a `<!-- @dsCard group="…" name="…" subtitle="…" viewport="…" -->`
marker that the app compiles into its card index. Cards are grouped **Foundations ·
Brand · Components · Patterns · Graphics**.

Tokens are inlined into every preview rather than linked, so a card renders correctly
regardless of how the host resolves relative paths. `tokens.css` and `system.css` ship
alongside as the canonical copies, and the bundle's `README.md` is a copy of
[DESIGN-SYSTEM.md](DESIGN-SYSTEM.md).

Pushing needs design-system authorization, which only an **interactive** Claude Code
session can grant. Once, on this machine:

```
/design-login
```

Then, from an interactive session in this directory:

```
/design-sync
```

That skill lists your writable projects (or creates one), diffs `design-system/` against
the remote, shows the exact write/delete plan for approval, and uploads. Headless and SDK
runs reuse the authorization afterwards.

**This project is synced as a manual CSS-only bundle** — no `_ds_bundle.js`, no props.
`/design-sync` will resist the repo because it looks for a compiled JS component library
and this site is deliberately one static file; its *Manual CSS-only bundle* option is the
right answer. The pin and a note live in `.design-sync/config.json`.

</details>

---

## Design system

> This section is how the system is *implemented here*. For the language itself, see
> [DESIGN-SYSTEM.md](DESIGN-SYSTEM.md).

### Type

| Face | Use | Setting |
| --- | --- | --- |
| **Archivo Black** | Display, titles, numerals | Uppercase, tight (`-0.03em`) |
| **Archivo** | Body and UI | Normal tracking |
| **DM Mono** | Labels, spec tags, index numbers | Uppercase, `0.2em` tracking |

Helper classes `.t-display` · `.t-title` · `.t-numeral` · `.t-label`. The scale is
deliberately polarised — huge or tiny, nothing in between.

### Interaction: colour inversion

There are **no shadows anywhere**. Hover and press invert colour instead:

```css
.thing        { border:1px solid var(--rule-strong); background:transparent; color:var(--fg); }
.thing:hover  { background:var(--accent); color:var(--on-accent); border-color:var(--accent); }
.thing:active { background:var(--fg);     color:var(--bg);        border-color:var(--fg); }
```

`--snap` (`.16s cubic-bezier(.4,0,.2,1)`) is the standard transition.

### Adding artwork

`.gfx` is a positioning hook for hand-authored SVG. Drop it inside any `.terr` and place
it with inline offsets:

```html
<svg class="gfx" style="left:-80px; bottom:-60px; width:clamp(160px,20vw,320px);">…</svg>
```

It sits behind content and is cropped by the panel edge (`.terr` uses `overflow:clip`).
Use `fill="currentColor"` and the artwork picks up each territory's foreground, so one
file works on all three grounds.

---

## How the site works

The home page is **five stacked territories**, in this order:

| # | Sliver | Territory | What it is |
| :-: | --- | --- | --- |
| 01 | Portfolio | Paper | Hero — name, bio, portrait |
| 02 | Project Gallery | Ink | Single horizontal carousel |
| 03 | Skills | Vermillion | Scroll-pinned 3D carousel |
| 04 | Softwares / Programs | Paper | Scroll-pinned reel, snapping logo to logo |
| 05 | Data | Ink | Count-up stat figures, full-height |

The fixed nav reads whichever territory is beneath it and adopts its palette. It carries
three links — Personal Projects, Contact, CV. **There is no Home link**: the AO mark
carries `data-target="home"` and routes there like any other link, so a fourth one was
redundant. `applySection()` resolves `[data-target="home"]` to the mark now, and
`.nav-links a.active` does not match it, so nothing in the bar lights up on home.

### Routing

A single-page app with no router library. Every `<section>` is a page; exactly one carries
`.active`, the rest are `display:none`. Sections: `home`, `projects`, `project-detail`,
`typing`,
`formula-student`,
`contact`, `cv`, `easter`.

| Function | Does |
| --- | --- |
| `navigate(target)` | Plays the three-bar sweep. Swaps the section at `SWEEP_SWAP` **380 ms**, releases the entrance at `SWEEP_REVEAL` **620 ms**, drops the bars and the lock at `SWEEP_END` **1180 ms**. Sweep is `900 ms` linear per layer, staggered `140 ms`. |

> [!IMPORTANT]
> **The sweep is only opaque between 301 ms and 671 ms, and the swap has to happen inside
> that window.** Each layer is `width:130%` at `left:-130%` animating `translateX(0 -> 230%)`,
> and a `translateX` percentage resolves against the element's *own* width, so the travel is
> `2.30 x 1.30 = 2.99` viewports. A layer covers the screen from the moment its right edge
> passes 100% (local `301 ms`) until its left edge passes 0 (local `391 ms`); staggered
> `140 ms` apart, the union of the three is opaque from `301 ms` to `671 ms`.
>
> The swap used to be at `730 ms`, documented here as "when the last layer fully covers the
> viewport". That was wrong by 60 ms in the worst direction: at `730 ms` the leftmost
> **19.5%** of the screen is already uncovered, so the swap landed in plain sight and read
> as a stutter.
>
> It now runs at `380 ms`, early inside the opaque window, so the incoming section is
> displayed, laid out and fetching its images with ~270 ms of cover still to run. The
> entrance is held back separately (`holdFade` / `playPendingFade`) until `620 ms`, so the
> `.fade-in` plays as the cover opens instead of being spent behind it.
| `applySection(target)` | Swaps `.active`, restarts `.fade-in`, updates the hash, closes the mobile menu, resets scroll and the momentum scroller. |
| `routeFromHash()` | Runs on load and `hashchange`; unknown hashes fall back to `home`. |

**The detail page carries its project in the hash: `#project-detail/<idx>`.** `applySection()`
appends the open index and `routeFromHash()` reads it back, so a reload, a bookmark or a
shared link reopens the same project page. Without it a reload on a project landed on the
static template — a "Project Title" heading over empty panels — because nothing had called
`openProject()`. A bare `#project-detail`, or an index that is not in `PROJECTS`, falls back
to `#projects`.

### Momentum scrolling

Desktop scrolling is eased in JS: `ssTarget` accumulates wheel delta and a rAF loop lerps
`ssCurrent` toward it at `SS_EASE` (`0.082`) — lower is a longer glide.

It eases the **real document scroll position** rather than transforming a wrapper. That
matters: the wrapper-transform approach most smooth-scroll libraries use would break
`position:sticky`, which three sections depend on.

> [!IMPORTANT]
> **Scroll-linked animation is driven from `ssApply()`, not the `scroll` event.**
> Programmatic scrolls fire `scroll` unreliably, which left the carousel a frame or more
> behind. Anything tracking scroll position belongs there — the carousel, the software
> reel, the parallax gallery, the canvas colour and the `--sp` graphics driver all are.

`html { scroll-behavior: auto }` is deliberate; native smooth scrolling fights the loop.
Touch is excluded (`pointer:fine`) — phones already have native momentum — and the whole
thing is off under `prefers-reduced-motion`.

### Page headers

Every inner page opens with `.page-header` — a two-column grid holding a vermillion **mark**
and the page title, with **no rule above it**. There was one, a 2px `--rule-strong` border,
and across five pages it read as a lid shut over each head rather than as structure; the
mark and the display type already announce a page opening. The mark is an `<svg class="page-tag">` carrying **the same icon the nav
uses for that page**: the wrench for Personal Projects, the handset for Contact, the document
for Curriculum Vitae. The two easter eggs take the triangle and the square from
`.footer-eggs`, which are the marks you pressed to get there.

> [!IMPORTANT]
> **It used to be an `01`-`04` numeral, and numbers are not to go back.** Three things were
> wrong with the count: it only ever existed in the markup, so nothing verified it; the home
> page's own numbering is `.spec-mark` at `.54rem` in `--fg-2`, far too small to read, so the
> series never announced itself as a series; and adding a page meant renumbering every page
> after it. The icon has none of those problems — a new page brings its own mark and nothing
> else moves.

**The marks are much heavier than the nav's hairline outlines.** That is the one place the
two diverge, and deliberately: set beside Archivo Black at 4.4rem a thin icon reads as a
smudge. So each is its own drawing rather than the nav path reused at a thicker stroke.

**The wrench, the handset and the document are Alex's own artwork**, not the nav paths
reused. He supplied them as bitmaps, so they were traced to vector and inlined; the traced
sources are kept in **`images/icon-src/`** as the inspectable copy, the same arrangement as
the company logo masks.

> [!NOTE]
> Icons cannot reach a chat as SVG — attachments are flattened to a bitmap on the way in, so
> what arrives is pixels with no path data in them. These were therefore recovered by
> tracing: threshold the artwork to ink coverage, upsample and blur so the boundary falls
> between pixels rather than stepping along the grid, follow each contour with the ink kept
> on its left so the edges chain into closed loops, then simplify with Ramer-Douglas-Peucker.
> Each came out at 300 to 500 characters of path. **If the original `.svg` files ever turn
> up, prefer them** — a trace approximates curves with straight segments, where the original
> has the real ones.

Every mark is **one filled path under `fill-rule="evenodd"`**, which is what lets the
document's page outline, its folded corner and its three rules all fall out of a single
subpath list rather than needing separate stroked elements. Because they are uniform, the
`.page-tag` rule can set `fill`, `fill-rule` and `stroke` once for all five.

The box is **`clamp(2.4rem,5.4vw,4rem)`**, tuned so the artwork lands at about the title's
cap height. The easter eggs' triangle and square are drawn smaller inside that box than the
rest, since plain solid geometry carries more optical mass than a wrench or a handset does.

`color:var(--accent)` with `currentColor` is what carries them across grounds: on the ink
territory of Contact and the easter eggs the accent is still vermillion, and on a vermillion
panel it would resolve to ink without the markup changing.

### Section slivers

Each panel carries a mono sliver in its top corner. **The numbers are not in the markup.**
Each mark is an empty `<span class="spec-mark" data-section="Name">`, and
`numberSections()` walks `#home [data-section]` in DOM order filling in `Name · NN`.
Insert, remove or reorder a panel and the rest renumber themselves.

- `data-bars="after"` puts the three-bar cluster on the right, for right-aligned marks.
  Nothing uses it now — every sliver sits on the left, because the artwork on these
  panels bleeds in from the right.
- A panel can echo its own number inside itself with `[data-section-num]`. The Data panel
  used to, as an `NN — Index` line; nothing does now. The hook in `numberSections()` is
  guarded, so it costs nothing until something wants it again.

<details>
<summary><b>02 · Project gallery — horizontal travel</b></summary>

<br>

Scroll-pinned, adapted from [Codrops' horizontal parallax
gallery](https://tympanus.net/codrops/2026/02/19/creating-a-smooth-horizontal-parallax-gallery-from-dom-to-webgl/)
and rebuilt with no dependencies (the original is Vite + TypeScript with a Three.js path).
The demo's per-plate parallax has since been removed; see *Parallax, removed* below.

**One row, one direction.** The track translates `-p × travel`, and the pin is exactly the
row's overhang past the viewport, so the plates move 1:1 with the scroll.

It was two rows travelling against each other — row A left, row B right — which put two
projects on screen at once with nothing to say which to read first, and splitting the stage
between them capped the plates at `24vh`. One row gets the whole stage, and the plates are
`clamp(200px, 48vh, 470px)`.

| | Projects, in order |
| --- | --- |
| The row | Wheel Hub CNC Machining, Formula Student, Generic SUV CFD, Custom CNC Machine Design |

Strongest first: Wheel Hub is the only entry with real photography, and the unbuilt machine
goes last.

**Two plates per project** (`PX_PLATES`), not the whole gallery. At `48vh` a group of three
is about 1570px wide — wider than a 1600px window, so no project is ever wholly on screen,
which is the two-row problem turned on its side. Two make a group about 1140px: one project
at a time, and a pin of roughly 3.3 screens rather than 5.2.

Membership lives in `SHOWCASE_ROW`, **not** `PROJECTS` — the gallery is a curated subset
and Planetary Gearbox is deliberately excluded. Custom CNC Machine Design is the only
entry left with no `PROJECTS` record, so its gallery is still written inline. Galleries for projects that *do* exist in
`PROJECTS` are referenced rather than copied, so image lists stay single-sourced.

**The group numbers are not stored.** `pxBadgeNum()` reads each project's badge off its card
in `#projects`, matching on `data-proj` or, for the Formula Student banner and the
under-construction card which have none, on the card's title. They were hardcoded once and
all four had drifted out of step with the cards by the time anyone checked.

#### Parallax, removed

**The per-plate parallax is gone.** The plates are `clamp(140px, 24vh, 256px)` tall, and at
that size the drift was never legible enough to earn the zoom it needed: to give the image
somewhere to travel it had to be scaled 1.563×, which cropped every photograph by a third
to buy an effect you could not really see. The images now sit at their natural crop and the
rows simply travel.

It was later rebuilt at a larger plate size for a Formula Student work gallery, and that was
dropped too — the effect is not currently used anywhere. The derivation is kept here rather
than as dead code in case it earns a place later. To reinstate: restore the three tunables,
scale `.px-plate img` by `PX_ZOOM`, and run the per-plate loop inside `updateGallery()` after
the row transforms. Working versions are in git history, before *Remove the per-plate
parallax from the project gallery*, and under the tag `archive/fs-parallax-gallery`.

| Constant | Here | Demo |
| --- | :-: | :-: |
| `PX_INTENSITY` | `1.15` | `0.4` |
| `PX_SHADER_MULT` | `1.75` | `1.0` |
| `PX_UV_SCALE` | `0.64` | `0.85` |

Per plate: `n = (plateCentre − vw/2) / vw`, so **n spans about ±0.5 — the full viewport,
not half**. Drift is `n × intensity × multiplier` as a **fraction of plate width**, so wide
plates travel further. The image is scaled `1/PX_UV_SCALE` (1.563×) — the DOM equivalent
of the shader's `uv -= .5; uv *= uUvScale; uv += .5`, and that zoom is the buffer the
drift moves through. Max drift is **28% of plate width**. Raising intensity means lowering
`PX_UV_SCALE` to match, at the cost of a tighter crop.

Drift is eased into the buffer with `tanh` rather than clipping at it, bounded at
`(1 − uvScale) / (2 × uvScale)` — exactly the headroom the zoom provides — so an image
edge can never appear.

Sizing is the lesson: pick the plate height first, then decide whether a drift of a few
percent of that width is something anyone will notice.

**If it scrolls by hand instead of pinning**, the `.is-strip` fallback is active. Call
`pxWhy()` in the console; it prints which trigger fired. There is **no width gate** — a
narrow desktop window still pins. Only `hover:none` (touch) and `prefers-reduced-motion`
fall back, touch on purpose: the track is several screens wide, so pinning would capture
vertical swipes for a long stretch. Note devtools device emulation also sets `hover:none`
below 768px, so a narrow *emulated* window falls back where a real one would not.

`.px-sticky` carries padding reserving the absolute head and progress bands, so flex
centring cannot push the rows under them; a `max-height:680px` query tightens both.

> Gallery entries ending in an image extension render as photos, anything else as a
> labelled drawing-sheet tile. Row A's Wheel Hub entry is photographed; the rest are
> still tiles. Drop files into `images/<project>/` and swap the strings.

</details>

<details>
<summary><b>03 · Skills carousel — scroll-pinned 3D cylinder</b></summary>

<br>

CSS transforms and `position:sticky`, no library. Skills live in `SKILL_REEL`.

Each is a layer at `rotateX(-i × CYL_ANGLE) translateZ(radius)` inside a `preserve-3d`
container under `perspective`; scroll progress drives the container's `rotateX`. The
negative sign on the item and the positive one on the cage are what set the direction of
travel — flip both to reverse it.

- `CYL_ANGLE` is **32°**, not `360/n`. It is an arc, not a closed circle: tighter spacing
  keeps ~5 copies inside the visible ±90°, which is what creates the stacked cascade.
- Opacity falls off as `cos³·⁴` of the angle from front, so the lead copy reads solid and
  the rest recede. `cos` is even, so reversing direction leaves the falloff untouched.
- `layoutCylinder()` sets **one uniform size for every skill**, scaled up until the longest
  line fills 92% of the stage. The longest string therefore caps the size for all of them.
- `CYL_TIGHTNESS` (`2.15`) multiplies that size to get the radius — it controls overlap.

> [!NOTE]
> **Radius is not independent of type size**, and the two pull against each other. A bigger
> radius brings the front copy closer to the camera, so the fitting pass shrinks the type
> to keep it inside the stage. At 1280px, raising it from 1.45 opened the copies from 67px
> to 99px apart while costing 1px of type. Push much further and the outer copies reach
> past the stage — `.cyl-viewport` has no `overflow`, so they spill over the label and dots.

The wrapper's height (`100vh + 6 × --cyl-step`) is the scroll distance the pinned stage
consumes. Add or remove skills and that `6` must change to match `n − 1`.

</details>

<details>
<summary><b>04 · Software reel — pinned, snapping logo to logo</b></summary>

<br>

Adapted from jh3y's sticky scroll-highlight list: a **viewport-fixed gradient** is painted
through each item, so whichever one crosses the focal band lights up.

**The stage is pinned and the list steps**, the same shape as the skills cylinder —
`.sw-sect` is `100vh + count × --sw-step` tall, `.sw-sticky` pins at `top:0`, and
`updateSoftwareReel()` moves the list one logo at a time from `ssApply()`.

> [!NOTE]
> **It used to be the list that scrolled, 1:1 with the page — and that welded the scroll
> distance per logo to the gap between logos.** One number could not be small for spacing
> and large for pacing, so the whole reel went past in ~600px while the skills cylinder
> above it spends 64vh on each item. `--sw-step` (`40vh`, so ~320px per logo) is now
> independent of `line-height`.

The step is **eased into, not jumped to** — `SW_EASE` (`.19` per 60Hz frame) against the
page's `.082`. That matters for more than feel: the highlight is a viewport-fixed
gradient, so the glide is what sweeps it through the shapes. Landing instantly would flip
the colour with no sweep at all.

Two details in the driver:

- **The list moves on `top`, not a `transform`.** A transform would make it a containing
  block for its children, and `background-attachment:fixed` on the items — the entire
  highlight mechanic — would collapse to `scroll`.
- **The ease is on elapsed time, not per call**, unlike the frame-based easing everywhere
  else here. This runs from `ssApply()` *and* from its own frame request, so it can be
  called twice in one frame, and a 120Hz display would otherwise snap in half the time.

The items are **company logos, painted as alpha masks**. `mask-image` is to an arbitrary
shape what `background-clip:text` was to the glyphs, so the mechanic is identical — only
the stencil changed. Each `<li>` is `height:1lh` (one line, so the scroll timing is
untouched) and `calc(var(--ar) * var(--logo-h))` wide, the width baked per logo.

`tools/build-logo-masks.py` trims each supplied logo to its ink, scales it to a common
180px height, discards everything but the alpha channel, and writes the `.lg-*` rules
straight into `index.html`. Four details worth knowing:

- **The masks are inlined as `data:` URIs, not linked.** `mask-image` is a CORS-restricted
  resource, and Chrome gives every `file://` document its own opaque origin — so a mask
  loaded from disk is cross-origin to a page opened from disk. Chrome drops it, and an
  element whose mask failed to load paints **nothing at all**, which is why the entire reel
  was invisible on `file://` while working perfectly over `http://`. A `data:` URI cannot
  be cross-origin. The payload is kept to ~60 KB by storing greyscale + alpha instead of
  RGBA and quantising alpha to `ALPHA_BITS` (64 levels — invisible on an anti-aliased
  silhouette, 36% smaller).

- **Only the alpha is kept**, so the logos pick up the panel's own dim → accent ramp
  instead of introducing six brand colours into a three-colour system.
- **`--logo-h` is per logo, not shared.** These are all icon + wordmark lockups, and the
  wordmark — the part being read, standing in for a word in the lead's sentence — runs
  from 31% of AutoCAD's lockup to 44% of MATLAB's. One shared height therefore set the
  *type* at five different sizes, all of them roughly half the lead's cap height, which
  is what made the reel look empty. `wordmark_fraction()` splits each lockup at its
  widest internal column gap, measures the wordmark's x-height band off the peak ink row
  (full extent would count Python's `py` descenders as 81% of its lockup against a 38%
  x-height), and scales every logo toward matching bands. Only **`XBLEND`** of the way
  there, though — `0.6`. A solid icon tile carries far more optical mass than a thin
  wordmark, so correcting the full distance let Fusion's `F` and AutoCAD's `A` (the two
  smallest wordmarks, therefore the two biggest tiles) dominate the reel. `LOGO_H_MAX`
  then caps the tallest at `1.15em`, leaving `.55em` of air in the 1.70em rhythm.
- **Fusion's and AutoCAD's icons are ~97% opaque tiles** with a white glyph sitting on
  top, so their alpha alone silhouettes to a featureless slab. `knockout_light` removes
  the near-white pixels and recovers the letterform. It is deliberately *not* set for
  Python, where 41% of opaque pixels read as light — that is the yellow snake, and
  knocking it out would delete half the mark.

The band's ramp is soft (`±1.05lh` out to dim, `±0.28lh` of solid accent) rather than the
hard edge the text version used. Across thin glyphs a hard edge read as a clean sweep;
across a solid logo tile it split the shape into two flat tones.

Three things that will break it if you edit them:

- **Line height is the reel's visual rhythm** — items are `1lh` tall and the band's ramp is
  in `lh`, so it moves both together. `1.70` gives ~120px between logos. It no longer sets
  the pace: that is `--sw-step`.
- `--sw-count` on the panel must match the number of items — the runway height is
  `100vh + count × --sw-step`.
- **The sliver lives inside `.sw-sticky`, not the panel**, absolute, exactly like the
  Skills mark inside `.cyl-sticky`. It rides the pinned stage, so it holds the corner for
  as long as the stage owns the screen and then leaves with it. It was `position:sticky`
  on the panel back when the panel was ~1200px; once the panel became 300vh that meant it
  stayed glued to the viewport long after the stage had scrolled away, floating alone over
  the panel's tail. Being absolute also keeps it out of `.sw-sticky`'s flex row.

The highlight uses full-strength `--accent`. On cream that is **2.87:1**, just under the
3:1 large-text floor — a deliberate choice to keep the palette to its three colours.

That ceiling also pins the other end. `--sw-dim` was `.17` ink for the text version,
where Archivo Black is a solid slab at any opacity; logo wordmarks are thin, and 17%
(**1.45:1** on cream) left them as smudges. It is now `.30` — **2.01:1**. It cannot go
much past `.42`, where the dim matches the accent's own luminance and the highlight
stops reading as one.

iOS Safari ignores `background-attachment:fixed`, so touch and `prefers-reduced-motion`
get a solid static list instead — and with no highlight to sweep there is nothing for the
stepping to do either, so **the fallback drops the runway and the pin entirely** and the
panel becomes a plain stack: `height:auto; min-height:100vh`, `.sw-sticky` static, and the
driver bails early. That also puts the sliver back at the panel's own corner, since
`.sw-sticky` stops being its containing block. On a phone this is what you want anyway;
pinning a stage for 200vh would swallow vertical swipes for the length of the reel, the
same reason the parallax gallery falls back on touch.

</details>

<details>
<summary><b>05 · Data panel — count-up stat</b></summary>

<br>

The panel is **`.terr-min`**, so it holds a full viewport. It was the only one that did
not — at `.79vh` it never had the screen to itself the way 01–04 do, and always shared it
with the reel above or the footer below.

`.terr-min` is a flex column, and each `.stat-row` is `flex:1 0 auto`, so the three rows
split whatever height is left over: three evenly spaced rules down a full screen instead
of the content bunched under the head with a quarter of the panel empty beneath it. Grow
only — `auto` basis and no shrink — so a row whose copy runs taller than its share keeps
its own height and pushes the panel past `100vh` rather than being squashed.

The three figures use **`gfx-count` (16 · Count-up stat)** from
`design-system-components/handoff/`. Each numeral counts to its target the first time it
enters the viewport and the accent rule draws out beneath it. As the component's manifest
intends, it feeds the existing `.stat-row` pattern rather than replacing it — the grid and
`.stat-meta` column are untouched.

- The shipped file animates on **CSS only**, because the component catalogue previews it
  inside an iframe whose document is `visibilityState:"hidden"`, where rAF and timers are
  throttled dead. That demo block is deliberately **not** copied here; the driver from
  `GRAPHICS-SPEC.md` runs it instead.
- One addition to that driver: the value is padded back to the width it was authored at,
  so `data-gfx-count-to="03"` renders `03` rather than `3`.
- The counting target is an inner `<span data-gfx-count-to>` so the year's `'` unit is a
  sibling and survives the `textContent` writes.
- Resting values are in the markup, so figures are correct with JS off, and the observer
  unobserves on first hit — it never replays on scroll back.

</details>

<details>
<summary><b>Placed graphics — split disc & stripe fan</b></summary>

<br>

| Component | Where | Notes |
| --- | --- | --- |
| **05 · Plate — split disc** | Softwares | Turned portrait and inverted: cream ground, orange discs, the lens intersection and the slash knocked out in the ground. Centres transposed from `(112,100)/(208,100)` on the 320×200 board to `(100,112)/(100,208)` on a 200×320 one, so the arcs stay axis-aligned. No keyline — the ground is the panel's own, so it reads as artwork rather than a plate laid over it. **Hidden below 768px**: the lead and list already use 349px of a 375px viewport. |
| **02 · Stripe fan** | Skills | Its `color:var(--accent)` resolves to ink on the vermillion ground, so it is **already black there** with no override. Shears with scroll via `--sp`. Bleeds off the **top-right** corner (`right:-6%; top:-14%`), which is why the Skills sliver sits left like the others — right-aligned, the fan covered it. |

`--sp` comes from one shared driver for all `[data-gfx-scroll]` elements, called from
`ssApply()` as well as the `scroll` event. Reduced motion pins it to `1`, which is each
component's *finished* state, not its starting one.

</details>

<details>
<summary><b>Loading animation, contact form, easter egg</b></summary>

<br>

**Loading animation.** Ink panel. A rule draws, the **AO mark** rises from behind it as a
mask reveal, then a mono spec line fades in. On close the mark drops back below the rule
and the panel slides up to wipe the hero into view.

The stack is a fixed measure with the mark centred over it — rule 10 permits centring a
single mark. The rise is `translateY(130%)`, a percentage of the mark's own height, so it
tracks the `clamp()` size. Mark colours are local custom properties on `.startup-intro`
rather than `data-territory="ink"`: the intro is `position:fixed` over the whole viewport,
and the canvas prober would otherwise read it as the territory on screen.

Timings live in JS — `closing` `1620 ms`, `done` `2080 ms`, `hidden` `2780 ms`. Skipped
under `prefers-reduced-motion`.

**Contact form.** `handleForm()` validates the three fields, then **POSTs to Web3Forms**
(`https://api.web3forms.com/submit`) and reports what happened in `#form-status`.

The access key is a hidden input in the markup. It is public by design — it names the inbox
to deliver to and cannot read past submissions — which is what makes the service usable from
a static page with no secrets mechanism. **While that input still holds
`PASTE-WEB3FORMS-ACCESS-KEY-HERE`, the POST is skipped** and the form hands the message to the
visitor's mail client instead, so a fresh clone works rather than posting into a void.

Four states, all written by `setFormStatus(state, tag, msg)` as a mono tag over a sentence in
Archivo, and told apart by weight rather than by a fourth colour:

| State | Reads | Treatment |
| --- | --- | --- |
| `sending` | POST in flight; button disabled | muted, hairline above |
| `sent` | Web3Forms returned `success` | accent, hairline above; fields reset |
| `error` | POST threw, or `success` was false | **filled vermillion panel** — it asks for an action, so it is the loud one |
| `manual` | no access key yet | `--fg`, hairline above |

**A failure never loses the message.** `contactMailtoHref()` builds a `mailto:` carrying the
whole thing, and the error panel offers it as a link; the typed fields are left alone, so the
visitor can also just press send again. Every interpolation into that panel's `innerHTML` goes
through `encodeURIComponent` first, which is what keeps a visitor's own text out of the markup.

A honeypot checkbox (`.form-trap`, `name="botcheck"`) sits off screen, out of the tab order and
out of the a11y tree — positioned away rather than `display:none`, which some bots skip.

The two email rows are real `mailto:` anchors, like the footer's. `.contact-item:focus-within`
inverts the icon so the keyboard gets the feedback the mouse already had.

**Easter eggs.** Two keylined marks sit together at the footer's right, in `.footer-eggs`.

The **square** opens `#typing`, a typing test on monkeytype's model: words rendered as
characters, a caret between them, space commits a word, and the clock starts on the first
keystroke rather than on load. Time mode at 15 / 30 / 60 seconds; `Tab` restarts; best WPM in
`localStorage` (`typeBest`).

Backspace walks back into **previous** words, not just the live one. The input only ever holds
the current word, so an empty-value backspace produces no `input` event at all and has to be
caught on `keydown`; it steps the index back, reloads that word's typed text and marks it
already counted so retyping it does not charge accuracy twice.

The summary is its own view, swapped in behind a three-bar sweep that runs **inside the game
box** rather than borrowing the site's full-viewport `.page-sweep`. It reuses the same
keyframes, stagger and `SWEEP_SWAP` timing: the travel is expressed in percentages of each
layer's own width, so the opaque window stays 301—671 ms at any box size and the swap still
lands behind the cover. It keeps its own lock, so an in-game sweep neither blocks page
navigation nor is blocked by it.

The numbers use monkeytype's definitions so they are comparable: a word is five characters,
**wpm** counts only correct characters (including the space after a correct word), **raw**
counts everything typed, and **accuracy** is correct keypresses over total. Verified against
a hand calculation: 87 correct characters on a 30-second test gives `(87/5) / (30/60)` = 35.

Text is real sentences chained from common English rather than shuffled word soup, lowercase
and unpunctuated on purpose — capitals and punctuation change the keystroke set and make a
WPM mean something different. Three colours carry every state: untyped `--fg-2`, correct
`--fg`, wrong `--accent` under a hairline, extra characters the same at half opacity.

All input comes through **one hidden full-bleed `<input>`** whose value mirrors the live
word, diffed on `input`. On a phone that is what summons the keyboard and survives the IME;
on desktop it is also why space does not scroll the page. Tapping anywhere on the stage
focuses it, and losing focus dims the stage rather than silently dropping keystrokes.

> **Mobile is a compromise, deliberately.** `autocorrect`, `autocapitalize`, `autocomplete`
> and `spellcheck` are all off and the stage drops to two lines, but some Android keyboards
> will still offer predictions, and tapping one inserts a whole word. It is good, not
> bulletproof. Monkeytype itself is no better here.

The **triangle** opens `#easter`, a Snake
game on a 420×420 board. Fixed 130 ms timestep with interpolated rendering, WebAudio
blips, and `localStorage` for the best score (`snakeBest`).
50 points wins. Keyboard input is only captured while `#easter` is active.

The board is drawn as a drafting sheet: hairline cell dots, a heavier rule every seven
cells (21 divides by 7), and a registration crosshair on the target. The snake is paper,
tapering from a 1 px inset at the head to 4 px at the tail so **direction reads by shape,
not by a fourth colour** — the only vermillion on the board is the food.

- **The canvas is DPR-scaled.** `sizeCanvas()` sets the backing store to `420 × dpr` and
  transforms the context, so all drawing is still in 420-unit CSS space. Draw in CSS
  units; never assume `canvas.width` is 420.
- **Turns are queued, not overwritten.** `dirQueue` buffers up to two, each validated
  against the previous queued turn rather than the current heading. Overwriting meant two
  presses inside one 130 ms tick collapsed into the last one and silently dropped a dodge.
- **The tail is not a collision.** It vacates on the same tick unless the snake grows, so
  `stepGame()` tests against `snake.slice(0, -1)` when it hasn't eaten.
- **`AudioContext` is lazy.** Constructing it at page load leaves it suspended and logs a
  warning; `audio()` builds it on the first gesture.
- **Touch is swipe-to-steer, tap to start/pause**, which needs `touch-action:none` on the
  canvas. `TOUCH` also swaps the overlay and hint copy from "Press Space" to "Tap".

</details>

<details>
<summary><b>CV page — two CVs, and the picker that chooses between them</b></summary>

<br>

The page transcribes **`docs/Resume/Alex_Obeid_Resume_General.docx`**, section for section:
the summary, Projects, Work Experience, Education, Skills, Software and Additional. Edit the
`.docx` first and bring the copy across, rather than the other way round — the file is what
gets sent to people, and a page that has drifted from it is worse than one that is a week
behind.

Two structures carry the nesting the CV has and the original page did not:

| Hook | Is |
| --- | --- |
| `.cv-key` | The left column again, but for a label rather than a date. Shares `.cv-year`'s rule and only adds the uppercasing, so the two columns line up at the same 170px |
| `.cv-nest` | A sub-engagement inside an entry: a Formula Student season, or one client's job inside a single post. Hairline on the left, its own dates or client stacked beneath the title, because the year column belongs to the parent |

**There are two CVs**, and which one a visitor wants depends on why they came: a motorsport
team should leave with the motorsport version, anyone else with the general one. Rather than
guess from a referrer, **the cover asks**. The page ends on `.cv-cover`, a button whose face
is `images/blurred-resume.png` — the first page of the CV itself, blurred, so it says what is
behind the click without giving the document away. The file is **cropped to the sheet** — it
was supplied with a wide `--paper` border that left the page floating small in a band of
empty ground.

**Past 1180px it lives in the right-hand gutter.** The measure is 700px and the page is far
wider, so `.cv-layout` becomes a two-column grid and the cover moves into the space it was
leaving empty, as a `.cv-aside` pinned with `position:sticky` at `top:104px` — clear of the
68px bar. It follows the reader down and releases at the foot of the text column. With a
column to itself the whole portrait sheet fits, so it drops the 2:1 window, and **the bar
turns with it**: a 46px stripe down the sheet's right edge, set in `writing-mode:vertical-rl`.
That mode also flips the flex axes, so a flex *row* already runs top to bottom and the three
spans keep their order without being rewritten.

Under 1180px there is no gutter to use. The aside stacks back beneath the text at the
measure, and the base rules return the wide band: a 2:1 window showing the sheet's top 35%
with the bar horizontal across its foot. 1180 is just the sum of the parts — 700 measure, 56
gap, 320 minimum column, and the section's own 2×48 padding.

Either way the bar carries `--accent` from the start, being the page's call to action, and
inverts to ink on hover and press. Its download arrow bobs on a 1.9s loop, which the
reduced-motion block turns off.

> [!WARNING]
> **The wide rules have to come after the base `.cv-cover` rules in the stylesheet.** A media
> query contributes nothing to specificity, so with the block placed above them the base
> declarations won on source order alone: the sheet kept `aspect-ratio:2/1`, and `left:0`
> beat the `right:0` that was meant to move the stripe, leaving a 46px bar pinned to the
> wrong edge. Nothing about the query looks wrong when that happens — only its position.
>
> The sheet is also capped at `max-height:calc(100vh - 150px)`. A sticky element taller than
> the viewport sticks by its top edge and the reader can never scroll down to the rest of it.

> [!NOTE]
> **`.cv-cover` is the only rounded corner on the site**, and it belongs to the artwork
> rather than to the design language: the sheet was drawn with roughly 8px corners. The
> block is clipped at `border-radius:10px` — slightly wider than the baked rounding, so the
> clip swallows the cream left in the image's own corners. **The radius is on the picture
> and nowhere else** — the bar keeps the square corners every other control here has, so the
> block reads as a rounded photograph with a control laid across its foot rather than as one
> rounded slab. There is deliberately **no keyline** on the picture either: a 1px border cuts
> straight across a rounded corner.

`openCvPicker()` shows `#cv-picker`, a
modal whose panel takes `data-territory="ink"` — it reads as a layer because it is a
different ground, not because of a shadow.

Both options are ordinary `<a download>` pointing at real PDFs in `cv/`, so the file is saved
rather than handed to the browser's PDF viewer, and the name that lands in the visitor's
downloads folder (`Alex-Obeid-CV-General.pdf`) comes from the `download` attribute, not from
the lowercase kebab-case name on disk.

Three things about it are deliberate:

- **The markup lives at body level, not inside `#cv`.** The dialog is `position:fixed` and
  the section's `.fade-in` animates a transform; an animating ancestor becomes a containing
  block, which would pin the overlay to the panel instead of the viewport.
- **The wheel is caught on the dialog and `stopPropagation`ed**, which is what keeps the
  page from gliding along behind it: the momentum scroller eases the document position from
  its own `window` listener, so cancelling the default alone would not have been enough.
  Inside the panel the wheel is left alone, for a viewport too short to show it whole, and
  `overscroll-behavior:contain` stops that from chaining out to the page at either end.
- **Escape closes it, Tab cycles inside it, and focus returns to the button.** The dialog
  covers the page, so a tab that reached the nav behind it would move focus somewhere
  invisible.

`applySection()` closes the picker on any navigation, the same line as `setNavOpen(false)`.

> [!IMPORTANT]
> **The PDFs are generated, not hand-made.** `python tools/build-resume-pdfs.py` drives
> Microsoft Word over COM and exports both `.docx` sources into `cv/`, so the download is
> exactly what Word's own *Save as PDF* produces. Rerun it after editing a `.docx` or the
> site will keep serving the old one. It is Windows + Word only; without them, export the
> two by hand under the same names.

</details>


---

## Projects

Content lives in the `PROJECTS` array. Cards in `#projects` are hand-written HTML; clicking
one calls `openProject(idx)`, which fills `#project-detail`.

The page opens with a **Spotlight** group holding a single full-width banner (Formula
Student), then two discipline groups as masonry: Machining & Manufacturing, and Design &
Simulation. Grouping is by discipline rather than by Main / Minor tier, because the tier
said how much work a project was and a visitor wants to know what kind of engineer made
it. Relative weight sits in each card's own size class instead. The banner is a
`.proj-brick.proj-banner`: it keeps `.proj-brick` so the whole inversion contract — the
border, the accent bar that wipes in, the flip to accent on hover and to fg on press, and
every `.brick-*` child rule — comes for free, and only overrides the layout and the type
scale. The picture leads, full width across the top, with the copy beneath it; the visual
is **a fixed `aspect-ratio:3/1`**, floored at `min-height:210px` and capped at
`max-height:560px`. The ratio is exact from roughly 700px to 1780px of viewport, which
covers every laptop, so a cover image authored at 3:1 lands with no crop at all. Below the
floor, on a phone, the box goes wider than 3:1 and `background-size:cover` zooms in instead
of collapsing the band to a ~110px sliver; above the cap, on a wide monitor, it crops top
and bottom again rather than growing without bound.

> It was `height:clamp(210px,30vw,430px)` until the render landed. That tracked the
> viewport to 1433px and then capped, so the band kept widening: 3.07 at 1280 through 4.23
> at 1920 to 5.72 at 2560. No single image could be authored to fit it.

The cover is an inline `background:url(...) center/cover` on `.brick-visual`, the way the
Planetary Gearbox card does it. The colour class is **`cb`, not `cc`**: with a photograph
over the whole block the class only decides the colour of the watermark, kicker and corner
mark, and `cc` makes those ink, which vanishes on a dark render. Unlike the masonry cards it is a
real `<button>`, so its children are `<span>`s — a button may only contain phrasing
content, and `.proj-banner` blockifies the ones that need it.

> [!CAUTION]
> **`idx` is a raw array index and does not match the number on the card.** The card
> The badges run in reading order down the page; the indices are the order the entries
> were appended in, and the two have nothing to do with each other:
>
> | Card badge | Project | Call |
> | :-: | --- | :-: |
> | `01` | Formula Student (spotlight banner) | `navigate('formula-student')` |
> | `02` | Wheel Hub CNC Machining | `openProject(1)` |
> | `03` | Generic SUV CFD | `openProject(2)` |
> | `04` | Planetary Gearbox | `openProject(0)` |
> | `05` | General CNC Lathe & 3-Axis Mill | `openProject(4)` |
>
> Check the array, not the badge — and **append** new entries rather than inserting them,
> or every existing handler repoints.

### Adding a project

> [!IMPORTANT]
> This is the **short** template. If the project is a major one, the entry needs a
> `story` array as well and the steps below are only half the job: see
> [Project pages](#project-pages-the-showcase-template), which is the
> standard for every major project.

**1.** Add an entry to `PROJECTS`:

```js
{
  num: '04',
  badge: 'Category · Discipline',            // shown top-left of the detail hero
  heroImage: 'images/my-project/hero.png',   // optional; omit for a plain panel
  title: 'My Project',
  tags: ['SolidWorks', 'FEA'],
  meta: [{ k: 'Year', v: '2026' }, { k: 'Role', v: 'Design' }],
  body: `<p>Paragraphs of HTML.</p>`,
  gallery: [
    'images/my-project/photo-1.jpg',   // image paths render as photos
    'Caption Only Tile',               // any other string renders as a labelled tile
  ],
}
```

`gallery` entries ending `.png/.jpg/.jpeg/.gif/.webp/.svg` render as `<img>`; anything else
becomes a labelled placeholder tile. Same convention for `heroImage` — omit it and the hero
shows the panel ground with the `num` watermark.

**2.** Copy an existing `.proj-brick` inside the right `.projects-group` and point its
`onclick` at the new index.

> **The badge is not yours to set.** `numberProjects()` overwrites every `.brick-wm` in
> `#projects` from DOM order at runtime, exactly as `numberSections()` does the home
> slivers; the number in the markup is a JS-off fallback. It counts every `.proj-brick`,
> including the spotlight banner and any `.is-wip` card, both of which have no
> `[data-proj]`.

**Not ready to write the page yet?** Give the card **`.is-wip`** and leave off `onclick`
and `data-proj`. It keeps its slot and its badge, shows the toolbox animation instead of a
photograph, and reads `Under Construction`.

> [!NOTE]
> The animation is `images/under-construction.gif`, recoloured from the supplied
> `icons/construction.gif` by `tools/build-wip-gif.py`. It is **grey, not vermillion**: a
> bright orange toolbox pulled far more attention than a card marked "not built yet" wants,
> so the source's orange, yellow and navy map onto a ramp off `--paper`, with the box's
> shaded left edge one step darker than its face. The two white pockets on the box are
> painted out, which the same flood fill gets for free: they are white like the background
> but enclosed by the box, so whatever the fill cannot reach is a pocket. It keeps an
> **opaque
> `--paper` ground** instead of going transparent, and that is forced rather than chosen:
> the hammer head is pure white and touches the white background with no outline between
> them, so the two are one connected region and flood-filling the background takes the
> head with it. `.is-wip .brick-visual` is therefore pinned to `--paper` so the rectangle
> disappears into the panel — which also means **this card cannot take an ink or
> vermillion colour class**. The lavender shading that models the head maps to
> `--paper-shade`, and is the only reason it reads at all. The hover inversion is gated behind
`:not(.is-wip)` so it does not pretend to open — extend that gate to any new
`.proj-brick:hover` rule.

**3.** Pick a size class — `tall` (3:4), `wide` (16:9), `sq` (1:1), `short` (4:3), `mini`
(3:2) — and a colour class `ca`–`ch`. These are **flat panels, not gradients**: `cb/ce/ch`
are ink, `cc/cf` are orange, the rest paper-shade. Each sets `--v-bg` and `--v-fg`, so the
badge and corner marks adapt automatically.

Masonry is CSS `columns: 3`, dropping to 2 at 1000px and 1 at 580px.

To add a project to the **home gallery** instead, add it to `SHOWCASE_ROW` — that list is
separate on purpose. Give it a `card` title so `pxBadgeNum()` can find its badge, and
remember only the first `PX_PLATES` of its gallery are shown.

### Programme sections

**Formula Student is a programme, not a project**, so it is its own
`<section id="formula-student">` and the spotlight banner navigates there rather than
opening a detail page. Use this shape for anything multi-year with sub-projects under it.

| Layer | Is | Why |
| --- | --- | --- |
| Programme | The section | Multi-year, ongoing, several sub-projects. One identity, one door |
| Season | A full-bleed `.terr` panel | An FS car is season-bound, so time is the primary axis. Grounds alternate (01 ink, 02 paper): rhythm, not category |
| Sub-project | A `.proj-brick` in `.fs-grid` | A real `PROJECTS` entry, so it opens the normal detail page and can graduate to a `story` |

A season adds by appending a panel; nothing renumbers. A sub-project adds by appending to
`PROJECTS` and dropping a brick in the season's grid.

Three things that matter:

- **Sub-projects get `parent:'formula-student'`.** It points the detail page's back button
  at the programme instead of the projects list. It is on the entry rather than passed into
  `openProject()`, so a reload straight onto `#project-detail/<n>` still returns correctly.
  `RETURN_LABELS` maps the parent id to the wording.
- **They have no card on `#projects`,** on purpose. They are reached through the season
  panels; listing them twice would bury the standalone work on a page meant to show range.
- **Each season states `MY SCOPE` explicitly.** This is the failure mode of every team
  project in a portfolio: a reader who cannot tell what you personally did will assume the
  least. The mono line under the season head is not decoration.

`.fs-grid` is a fixed grid, not `.masonry`: three equal siblings read as a set, and CSS
columns would order them down-then-across.

### Project pages: the showcase template

**Every major project from here on is built this way.** Wheel Hub CNC Machining is the
reference implementation. A project carrying a **`story`** array renders the showcase
template instead of the plain body + gallery; everything without one keeps the short one.

| Tier | Template | Why |
| --- | --- | --- |
| **Major** | Showcase (`story`) | Enough media to carry a page on its own |
| **Minor** | Short (`body` + `gallery`) | Two paragraphs and a few photographs |
| **Formula Student** | Neither | Has its own programme section, `#formula-student`. Do not fold it into this template |

#### What this replaced, and why not to put it back

The first version of this template was a seven-chapter case study: part, plan, failure,
diagnosis, second attempt, next scale, what is still open, each chapter opening with prose.
It ran the Wheel Hub page to **12,959px, about seventeen screens, on 1,167 words**, and it
read as a blog rather than as a project being shown. The arc was the problem, not the
sentence count, so trimming inside it would not have fixed it.

The same page on the showcase template is **about nine screens and 440 words**, and almost
all of the height is now media.

**The `ch`, `lede`, `p` and `ops` blocks are gone, along with the sidebar contents rail that
existed only to navigate the chapters. Do not reintroduce them.**

#### The shape

A page is a media run with a head on it. In order:

| | Block | Budget |
| :-: | --- | --- |
| 1 | **Statement** | One paragraph, hard cap ~45 words. What it is and what was hard. The only paragraph on the page |
| 2 | **Spec strip** | 4 to 8 label/value pairs. The numbers, with no sentence built around them |
| 3 | **Media run** | `fig`, `duo` and `grid`, back to back. Captions do the talking |
| 4 | **Fault log** | Symptom against what was done about it. Optional, but it is the densest block on the page |
| 5 | **Reserved slots** | At the end, together |
| 6 | **Close** | One mono line of state |

The order is not rigid past the statement and the spec strip, and a log can sit mid-run
where the faults belong to what is above it. What is rigid is that **no prose goes between
the pictures**.

#### The voice

- **Pictures do the talking, text backs them up.** Every line has to earn its place against
  a visitor who is scrolling.
- **Captions cap at about 12 words.** Set the picture up or name what it shows; never both.
- **Say the number.** `0.3–0.4 mm out` beats "significantly out of tolerance"; `$55` beats
  "expensive"; `120 mm` beats "large". The spec strip exists so the numbers have somewhere
  to go that is not a sentence.
- **Name the cause, then the fix.** That pairing is the whole point of the fault log, and a
  fix runs to a line or two, not a paragraph.
- **No em-dash joining phrases.** Use a full stop, a comma or a colon. Ranges such as
  `2024 — 2029` keep theirs; that is a different construction.
- **No adjective doing a measurement's job.**
- **End true rather than triumphant.** The Wheel Hub page closes on `7075 run still to cut.
  One billet, no second attempt.`

#### The rhythm

- **Media runs to 860px, the statement caps at 62ch.** That asymmetry is the page's
  structure. Do not widen the statement to match the pictures.
- **A run of the same kind of step is one `grid`, not five `fig`s**, with one tiny mono
  label per cell. It is the cheapest block per screen on the page.
- **Pair portrait media into a `duo`** rather than stacking two `narrow` figures. A 3:4
  photograph at the full measure comes out over a thousand pixels tall; two of them in a
  duo come out 565px.
- **Problems go in a `log`, never in prose.** Six faults in a paragraph are unreadable; six
  rows are scannable, and the shape itself says "these were dealt with one by one".
- **Media that does not exist yet gets a `slot`** — never a placeholder tile, never a silent
  omission, and never at the top. The crossed field reads as reserved rather than broken,
  and it is a standing note of what the page is still missing.

| Block | Fields | Renders |
| --- | --- | --- |
| `statement` | `text` | The page's one paragraph, set one step up |
| `spec` | `items[{k,v}]` | Label-over-value strip, 4 columns, 2 under 760px |
| `fig` | `src`, `cap`, `ar`, `narrow`, `alt` | One figure + caption |
| `duo` | `items[{src,cap,alt}]`, `ar`, `narrow` | Two side by side, each captioned |
| `grid` | `label`, `items[{src,label}]` | Contact sheet, one tiny mono label per cell |
| `log` | `label`, `rows[{s,f}]` | Symptom against what was done about it |
| `slot` | `tag`, `note`, `ar` | Crossed field reserving space for media still to come |
| `close` | `text` | One mono line, below the media run |

`src` is typed by extension, the same convention as `gallery`: `.mp4` becomes a muted
looping clip, an image extension an `<img>`.

Aspect classes are `ar-c` 21:9, `ar-w` 16:10, `ar-l` 4:3, `ar-s` 1:1, `ar-t` 3:4,
`ar-p` 9:16. A solo portrait figure wants `narrow:true` as well; a portrait `duo` does not,
because the two cells already halve the measure.

**The spec strip is the same component as `.fs-spec`** on the programme page — same column
counts, same 760px breakpoint, same label-over-value type. Change one and change the other,
or the site grows two spec strips. It carries what the sidebar does not, so do not repeat
Year, Role or Project State in it.

Three things worth knowing before you write one:

- **`gallery` still matters on a story project, but only the home page reads it.**
  `SHOWCASE_ROW` references `PROJECTS[n].gallery` directly and `pxGroup()` has no video
  branch, so an `.mp4` left in that array prints its own file path as a tile label on the
  home page. Keep `gallery` to stills and put the clips in `story`. Only the first
  `PX_PLATES` entries reach the home row, so an `.mp4` past that cut hides until the count
  changes.
- **Clips are `preload="none"` and play only while on screen.** `stSync()` recomputes which
  are in view from their positions on every observer callback. Nine clips come to ~6 MB;
  eager loading would fetch all of them to show the first.
- **Photography is in colour, here and everywhere else.** The only graded image on the
  site is the portrait on the home hero. Figures, renders and process shots all keep their
  colour: on a machining page the material is the subject, so aluminium against nylon, an
  oxidised insert or the colour of a chip is evidence, not decoration. These were built in
  grayscale first and changed on purpose, so leave them alone.

On a two-column layout the sidebar is sticky and capped to the viewport: Project Info,
Technologies and the CTA ride along so the button stays reachable however far down the
media run you are.

---

## Gotchas

> [!CAUTION]
> **Image paths are case-sensitive on the deploy target.** Windows and macOS don't care if
> `images/Main-Render.png` is referenced as `images/main-render.png`; GitHub Pages
> (Linux-backed) does, and a mismatch 404s in production with no error locally.
>
> Everything under `images/` and `icons/` is therefore **lowercase kebab-case, no spaces**
> — folders and files both. That is not a style preference: it means a reference can only
> be wrong in a way you would also see locally. Keep new files to it.

| | |
| --- | --- |
| **Text fitting must wait for fonts** | `layoutCylinder()` measures rendered text width. Against fallback metrics it oversizes every line by ~13%, so it re-runs on `document.fonts.ready`. Any new measure-then-size code needs the same treatment. |
| **`overflow:hidden` breaks pinning** | It creates a scroll container and kills `position:sticky`. `.terr` uses `overflow:clip`, which clips without that side effect — but note `clip` opens no block formatting context, so margins still collapse through it. |
| **Placeholders are not real work** | Most home-gallery entries and several project galleries are labelled tiles awaiting photos and CFD/CAD screenshots. Wheel Hub CNC Machining is the one worked through end to end. |
| **The contact form needs its access key** | It POSTs to Web3Forms, but the key in the markup is still `PASTE-WEB3FORMS-ACCESS-KEY-HERE`. Until that is a real key the form falls back to `mailto:` instead of sending. Nothing breaks — it just hands off to the mail client. |
| **The home bio is `contenteditable`** | Visitors can type over it; edits save nowhere. A leftover from the original template. |
| **Project cards are `<div onclick>`** | Not keyboard-reachable, not announced as interactive. The home gallery's titles and the spotlight banner are real `<button>`s for this reason; the masonry cards still need it. |
| **No print stylesheet** | Nothing calls `window.print()` any more — the CV page offers the two PDFs instead — but a visitor who prints the page from the browser still gets the screen styles. |
| **Images are unoptimised** | `main-render.png` alone is ~595 KB; `images/` is ~1.1 MB. WebP at sensible dimensions would cut that substantially. |

---

<div align="center">

**[DESIGN-SYSTEM.md](DESIGN-SYSTEM.md)** · Swiss / International Typographic Style · No build step

</div>
