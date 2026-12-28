<div align="center">

<a href="https://dylantarre.github.io/taste-test/"><img src="assets/cover.webp" alt="Taste Test. One banana cut into slices, each drawn in a different design style" width="100%"></a>

# Taste Test

### The best design skills for coding agents, in one place.

Design skills from Anthropic, OpenAI, Google, Vercel, HeyGen, GreenSock, Remotion, and LottieFiles sit next to ones by Paul Bakaus, Emil Kowalski, Addy Osmani, Jakub Krehel, and Meng To, plus small projects with a few dozen stars that deserve far more. Every one was read, scored, and pinned. Tell your agent what you're designing, and Taste Test runs the ones that fit side by side, so you pick by eye instead of by star count.

[![GitHub stars](https://img.shields.io/github/stars/dylantarre/taste-test?style=flat&color=f5b544&label=stars)](https://github.com/dylantarre/taste-test/stargazers)
[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-d97757)](#install)
[![Codex skill](https://img.shields.io/badge/Codex-skill-10a37f)](#install)
[![Checks](https://github.com/dylantarre/taste-test/actions/workflows/check.yml/badge.svg)](https://github.com/dylantarre/taste-test/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-3b82f6)](LICENSE)

**[Browse the library](#the-library)** &nbsp;·&nbsp; [See them side by side](#see-them-side-by-side) &nbsp;·&nbsp; [Install](#install) &nbsp;·&nbsp; [Safety](#safety)

</div>

## What's in the library

**Websites and apps.** Impeccable, Taste Skill, Hallmark, Anthropic's frontend-design, Google's Gemini frontend design, Meng To's skills, scroll-craft, and huashu-design, with smaller finds like auteur, hue, and Diego Fernandes's craft.

**Motion and video.** Emil Kowalski's design engineering, HeyGen's HyperFrames, cinetic, video-shotcraft, GreenSock's GSAP skills, Remotion, LottieFiles motion-design, and transitions.dev.

**Slides, charts, and documents.** guizang-ppt, frontend-slides, PPT Master, diagram-design, Kami, Anatomy, Evident Charts, and Tufte Data Visualization.

**Logos, posters, and brand.** logo-design-skill, Anthropic's canvas-design, Kubai Icons, Guizang Social Cards, Mondo poster design, and Brand Identity.

**Illustration, 3D, and pixel art.** pixelfx, Papercraft, Pixelcore, Anidoodle, World Taste, Stageshow, and Plotter.

**Terminal apps.** Steve Francia's CLI Style, TUI Design Craft, and Awesome TUI Design.

**Reviews and fixes.** unslop, Vercel's Web Interface Guidelines, Jakub Krehel's make-interfaces-feel-better, UI UX Pro Max, awesome-design-md, and Gridlines.

**[See every skill, who made it, and what its work looks like →](#the-library)**

## Why a library

Each design skill has a strong opinion about type, color, layout, and what "AI slop" looks like, and the only way to know which opinion fits your project is to see it. Finding the good ones, checking they're safe, and trying them one at a time takes days. Taste Test does that part.

- **Big names and hidden gems.** Popular skills sit next to small projects that scored just as well in review, so the router can surprise you.
- **Matched to the job.** Ask for a dashboard and you get dashboard specialists, plus a wildcard or two from a neighboring discipline.
- **Each skill on its own model.** Every pick runs in its own subagent on the newest Claude, GPT, or Gemini model, whichever the skill was written for.
- **A control.** Your agent also designs with no skill at all, so you can see what each skill actually adds.
- **Blind mode.** The gallery hides the names until you pick. Famous names stop doing the choosing.
- **Reviewed and pinned.** Every skill was read and scored, risky files were dropped, and every file is checked against a pinned upstream commit before it reaches your disk.

## See them side by side

Each example is one brief, sent to the skills that fit it. Click a grid to see it full size or try it live.

### A website

A landing page for a fictional two-person coffee roastery.

<a href="https://dylantarre.github.io/taste-test/?blind=0"><img src="assets/hero.webp" alt="Twelve landing pages for the same coffee subscription, each labeled with the skill that designed it" width="100%"></a>

**[Take this one as a blind test](https://dylantarre.github.io/taste-test/?blind=1)** before you look at the names, or [browse the live pages](https://dylantarre.github.io/taste-test/?blind=0).

### A logo animation

A five-second logo reveal for a fictional company that delivers parcels by river. Every one ran on Claude Opus 5.6 and is drawn in code. [Read the brief](examples/otterpost/BRIEF.md).

<a href="https://dylantarre.github.io/taste-test/motion/"><img src="assets/example-motion.webp" alt="Twelve looping logo animations for Otterpost, from a pixel otter curling into the letter O to a river that spells the name from above, each labeled with the skill that designed it" width="100%"></a>

**[Take this one as a blind test](https://dylantarre.github.io/taste-test/motion/)**: pick a favorite, then see which skill made it.

### A dashboard

An operations screen for a fictional ferry line. One boat is late, 212 people are waiting, and the manager has to decide what to do. Every one ran on Claude. [Read the brief](examples/pelican-ferries/BRIEF.md).

<a href="assets/example-dashboard.webp"><img src="assets/example-dashboard.webp" alt="Twelve dashboards for the same ferry line, from a cut-paper harbor to a black and amber departure board, each labeled with the skill that designed it" width="100%"></a>

### A data table

The boring one: a 48-person team list for a fictional library's shared inbox, with an expired invite, two people named Andrew Lee, and a save that fails. Every one ran on Claude Opus 5.6, eleven with a skill and one without. All twelve passed the same 41 checks on a laptop and a phone, and six had a small flaw on a phone, such as filters that run off the side. [Read the brief](examples/nettlebay/BRIEF.md).

<a href="assets/example-table.webp"><img src="assets/example-table.webp" alt="Twelve team lists with the same 48 people, from bright paper slips on a blue field to a ballpoint ledger with tally marks, each labeled with the skill that designed it" width="100%"></a>

Here is the save that fails, on a phone:

<a href="assets/example-table-failed.webp"><img src="assets/example-table-failed.webp" alt="Twelve versions of the same error under Amir Haddad's name, each saying the change to Viewer wasn't saved and offering to try again" width="100%"></a>

### A settings screen

A night nurse at a fictional hospital wants swap requests to stop during sleep, and on-call pages to still get through. There are fifteen notification choices, two of them locked on by the hospital, and a save that gets refused. Every one ran on Claude Opus 5.6, six with a skill and one without. All seven passed the same 33 checks on a laptop and a phone, and one had an error message that ran off the side of a very narrow phone. [Read the brief](examples/wardlark/BRIEF.md).

<a href="assets/example-settings.webp"><img src="assets/example-settings.webp" alt="Seven settings screens with the same notification choices, from a black screen with a dot-matrix clock to a green one with a small brown bird, each labeled with the skill that designed it" width="100%"></a>

Here is the same screen with notifications paused, on a phone:

<a href="assets/example-settings-paused.webp"><img src="assets/example-settings-paused.webp" alt="Seven versions of the paused screen, each keeping on-call push and text on while the other choices are struck through, dimmed, or covered by a hospital curtain" width="100%"></a>

### A pitch slide

One slide for a fictional company that grows packing foam from mushroom roots. Every one ran on Claude. [Read the brief](examples/mosswork/BRIEF.md).

<a href="assets/example-slide.webp"><img src="assets/example-slide.webp" alt="Twelve pitch slides with the same headline, Packing foam that's gone in 45 days, each labeled with the skill that designed it" width="100%"></a>

### A poster

The search for this project's own cover. Seven came from skills and five from agents working without one, including the banana that won.

<a href="assets/example-poster.webp"><img src="assets/example-poster.webp" alt="Twelve Taste Test cover posters, including a sliced banana, a blindfolded octopus, pixel hearts, and a sushi cat, each labeled with the skill or model that designed it" width="100%"></a>

### Blind mode

<a href="https://dylantarre.github.io/taste-test/?blind=1"><img src="assets/blind-test.webp" alt="The Taste Test gallery in blind mode: designs labeled Design A, Design B, and so on, with a Pick button under each" width="100%"></a>

The gallery hides every name until you pick a favorite.

## Install

**Claude Code**, as a plugin:

```text
/plugin marketplace add dylantarre/taste-test
/plugin install taste-test@taste-test
```

**Codex, Claude Code, and other agents that read SKILL.md**, with [skills](https://github.com/vercel-labs/skills):

```sh
npx skills add dylantarre/taste-test
```

**By hand:**

```sh
git clone https://github.com/dylantarre/taste-test
cp -R taste-test/skills/taste-test ~/.claude/skills/   # Claude Code
cp -R taste-test/skills/taste-test ~/.codex/skills/    # Codex
```

On first use, the skill downloads the library (about 124 MB, into `~/.taste-test`). To do that ahead of time, run `python3 -I fetch.py` from the skill's folder. It needs `git` and Python 3.9 or newer.

**Optional:** set `OPENROUTER_API_KEY` and the router asks [Jev](https://openrouter.ai/typesafe/jev-1.13) to classify each brief, for a fraction of a cent. Without a key, it uses keywords.

## Use it

Ask in plain words:

```text
Use Taste Test to design a landing page for a two-person coffee roastery's subscription.
Give me design options for a usage dashboard in our billing app.
Taste-test a pitch deck for a seed round, bold and a bit weird.
Design a terminal app for following a deploy, with logs and keyboard shortcuts.
Show me three directions for an illustrated report cover.
Try Impeccable and Hallmark on our pricing page.
```

Your agent writes one brief, routes it, runs the designs in parallel, adds its own, and opens the gallery. You pick a direction, and it builds that one in your project.

The router also works on its own:

```console
$ python3 compare.py route --ask "a landing page for a small coffee subscription" --seed 37 --no-jev
Job: landing 0.90 · existing 0.10 · boldness 3.0/5 · keywords · seed 37
 1. impeccable             Best fit  Claude  Impeccable — fits landing; scored 5/5
 2. hallmark               Best fit  Claude  Hallmark — fits landing; scored 5/5
 3. frontend-design        Best fit  Claude  frontend-design — fits landing; scored 4/5
 4. scroll-craft           Best fit  Claude  scroll-craft — fits landing; scored 5/5
 5. awesome-design-md      Best fit  Gemini  awesome-design-md — fits landing; scored 4/5; model swap: trying Gemini for a different result
 6. taste-skill            Best fit  Claude  taste-skill — fits landing; scored 4/5
 7. charles                Modern    Claude  charles-skills design — new since 2026-11-07; fits landing
 8. unslop-anything        Modern    Claude  unslop-anything — new since 2026-11-09; fits landing
 9. auteur                 Gem       Claude  auteur — 943 stars, scored 5/5; fits landing
10. world-taste            Gem       Claude  World Taste — 451 stars, scored 5/5; fits landing
11. motion-video-kit       Wildcard  Claude  motion-video-kit — unexpected: a video/motion skill on this job
12. emil-apple             Wildcard  Claude  apple-design (Emil) — unexpected: a motion/product skill on this job
12 skills plus 1-3 independent designs, about 1.1-1.8M tokens; models: Claude, Gemini. Run each on the newest model in its family unless the skill names one.
```

`list` ranks the catalog (`--job slides`, `--sort quality`), and `show <slug>` prints a skill's entry files, run instructions, license, and safety note.

For a terminal app, try `python3 compare.py route --job tui`. The seven dedicated skills cover everything from command output to full-screen, keyboard-driven apps. These comparisons stay on a character grid and skip web wildcards.

## How it works

```mermaid
flowchart LR
    brief["Your brief"] --> router{"Router"}
    router -->|"best fits for the job"| fits["about 6 skills"]
    router -->|"created in the last 120 days"| modern["2 modern"]
    router -->|"under 1,000 stars, rated 4 or 5"| gems["2 gems"]
    router -->|"from a neighbouring job"| wild["1 to 3 wildcards"]
    fits & modern & gems & wild --> agents["One subagent per skill,<br/>newest Claude, GPT, or Gemini"]
    brief --> own["1 to 3 designs<br/>with no skill"]
    agents & own --> gallery["Gallery with blind mode"]
    gallery --> pick["You pick"] --> build["Your agent builds it"]
```

1. **One brief.** Every option gets the same content, sizes, and interaction states, so the comparison is fair.
2. **Route.** The router scores which jobs the brief is, whether it changes something that exists, and how bold it should be. It never picks two skills that overlap (same author or derived work), and niche jobs such as logos get fewer, better picks.
3. **Design in parallel.** Each subagent reads its skill's own files and follows its method, under shared safety rules. Each page starts with a note on what it prioritizes and what it skipped.
4. **Compare.** `compare.py build` checks every page and writes the gallery. Press <kbd>B</kbd> for blind mode, use the arrow keys to browse, and press <kbd>P</kbd> to pick.

A routed run of 12 costs about 1.1 to 1.8 million tokens and takes a few minutes in parallel. `--size 6` halves it.

## The library

Every skill below was read in full and scored from 2 (generic advice) to 5 (distinctive, well-executed guidance). The library holds 165 of them from 160 repositories. Each one appears once, under its primary use, ranked by popularity, with a line on what its work looks like.

Run `python3 compare.py list` for one combined ranking. Popularity uses repository stars and recorded installs, giving installs more weight when many skills share a repository. Use `--sort stars` for a straight star count, or filter by job with `--job social`, `--job 3d`, `--job chart`, `--job document`, `--job pixel`, `--job illustration` or `--job tui`.

<!-- skills:start -->
<details open>
<summary><b>Page and product builders</b> (46) · Landing pages, websites, app screens, dashboards and components.</summary>

| | Skill | By | Stars | Score | Made for | Look |
|--:|---|---|--:|:-:|---|---|
| 1 | [frontend-design](https://github.com/anthropics/skills/tree/HEAD/skills/frontend-design) | Anthropic | 213.1K† | 4/5 | landing, website, product | Subject-grounded tokens dodging named AI clusters |
| 2 | [taste-skill](https://github.com/Leonxlnx/taste-skill/tree/HEAD/skills/taste-skill) | Leonxlnx | 134.5K | 4/5 | landing, website, product | Dealt studied-site openings, plain copy, hard bans |
| 3 | [Impeccable](https://github.com/pbakaus/impeccable/tree/HEAD/.claude/skills/impeccable) | Paul Bakaus | 132.1K | 5/5 | landing, website, product | Own-world direction contract, strict craft floor |
| 4 | [frontend-ui-engineering](https://github.com/addyosmani/agent-skills/tree/HEAD/skills/frontend-ui-engineering) | Addy Osmani | 127.1K† | 2/5 | product, dashboard, component | Clean accessible defaults minus AI tells |
| 5 | [Hallmark](https://github.com/Nutlope/hallmark/tree/HEAD/skills/hallmark) | Nutlope | 73.4K | 5/5 | landing, website, product | Dealt named themes under a 16-point floor |
| 6 | [BMAD UX designer](https://github.com/bmad-code-org/BMAD-METHOD/tree/HEAD/skills/method/bmad-agent-ux-designer) | BMAD Code | 57.5K† | 3/5 | product, website, landing | Token-contract-first, state-switchable interactive prototypes |
| 7 | [agency-agents design team](https://github.com/msitarzewski/agency-agents) | msitarzewski | 178.6K† | 2/5 | product, dashboard, website | Stock token-first SaaS plus a specificity gate |
| 8 | [huashu-design](https://github.com/alchaincyf/huashu-design) | alchaincyf | 33K | 4/5 | landing, website, product | Three real directions, product-first hi-fi prototypes |
| 9 | [landing-page-design](https://github.com/elayadesign/ai-design-skills/tree/HEAD/skills/landing-page-design) | elayadesign | 18K | 4/5 | landing, website | Geist, gray-gradient hero, scroll-lit tagline |
| 10 | [top-design + refactoring-ui](https://github.com/wondelai/skills) | wondelai | 4.4K† | 3/5 | landing, website, product | Awwwards-style dramatic type, choreographed reveals |
| 11 | [Gemini frontend design](https://github.com/google-gemini/demolab/tree/HEAD/skills/gemini-frontend-design) | Google | 11.6K† | 4/5 | landing, website, product | Oversized display type, zero decorative chrome |
| 12 | [web-design-engineer](https://github.com/ConardLi/garden-skills/tree/HEAD/skills/web-design-engineer) | ConardLi | 17.2K† | 4/5 | landing, website, product | Named-studio style recipes, tokens declared first |
| 13 | [Meng To skills](https://github.com/MengTo/Skills) | Meng To | 14.5K† | 4/5 | landing, website, motion | Art-directed GSAP choreography behind a slop gate |
| 14 | [scroll-craft](https://github.com/nateherkai/scroll-craft/tree/HEAD/plugins/nateherk-design/skills/scroll-craft) | nateherkai | 6.8K | 5/5 | landing, website, motion | Cinematic layered scroll worlds, varied page grammars |
| 15 | [Appllama app design](https://github.com/Appllama/appllama-skills/tree/HEAD/skills/appllama-app-design-skill) | Appllama | 6.5K | 4/5 | mobile, product, component | Native iOS fidelity, one locked accent |
| 16 | [interface-design](https://github.com/Dammyjay93/interface-design/tree/HEAD/.claude/skills/interface-design) | Dammyjay93 | 6.3K | 4/5 | product, dashboard, component | Domain-derived tokens, whisper-quiet layered surfaces |
| 17 | [Waza ui](https://github.com/tw93/Waza/tree/HEAD/skills/ui) | tw93 | 7.8K† | 4/5 | landing, website, product | Locked visual thesis, banned reflex fonts |
| 18 | [oil-ui](https://github.com/oil-oil/oil-ui) | oil-oil | 4.9K | 4/5 | landing, website, product | One-line north star, skeleton before copy |
| 19 | [TypeUI design skills (67 looks)](https://github.com/bergside/awesome-design-skills/tree/HEAD/skills) | bergside (TypeUI) | 4.2K | 3/5 | landing, website, product | Named style presets: palette, fonts, and scale per look |
| 20 | [frontend-dev](https://github.com/MiniMax-AI/skills/tree/HEAD/skills/frontend-dev) | MiniMax | 14K† | 3/5 | landing, website, product | Asymmetric bento, Geist, liquid glass, perpetual motion |
| 21 | [ux-ui-agent-skills (XIAS)](https://github.com/plugin87/ux-ui-agent-skills/tree/HEAD/.claude/skills) | plugin87 | 3.4K | 3/5 | landing, website, product | Token-strict doctrine, eight states, one focal lead |
| 22 | [Nothing design](https://github.com/dominikmartn/nothing-design-skill/tree/HEAD/nothing-design) | dominikmartn | 3K | 4/5 | dashboard, mobile, product | Nothing brand: OLED monochrome, dot-matrix, red signal |
| 23 | [ibelick Skills](https://github.com/ibelick/skills/tree/HEAD/skills) | ibelick | 3.9K† | 4/5 | product, component, 3d | Realistic product photography of screens, true-to-size device frames, and restrained interfaces |
| 24 | [Build Web Apps + Product Design](https://github.com/openai/plugins) | OpenAI | 13.4K† | 4/5 | landing, website, product | Image-first concept, then faithful code |
| 25 | [design-dna](https://github.com/zanwei/design-dna) | zanwei | 2.4K | 3/5 | landing, website, brand | Reference-to-token JSON pipeline, measured palettes |
| 26 | [dashboard-design](https://github.com/abdiraimov-otabek/dashboard-design-skill/tree/HEAD/skills/dashboard-design) | abdiraimov-otabek | 1.7K | 5/5 | dashboard, product, mobile | Calm wordless dashboards, honest numbers |
| 27 | [Finesse](https://github.com/mouse-lin/finesse-skill/tree/HEAD/skills/finesse-ui) | mouse-lin | 1.1K | 4/5 | product, dashboard, landing | Tinted neutrals, one accent, one signature visual effect |
| 28 | [StyleSeed](https://github.com/bitjaru/styleseed/tree/HEAD/skills/styleseed) | bitjaru | 1.1K | 3/5 | product, dashboard, mobile | Calm, coherent product UI by job grammar |
| 29 | [genjutsu](https://github.com/AThevon/genjutsu) | AThevon | 1.1K | 4/5 | landing, website, product | No house look: thesis-first, tell-scrubbed, exact motion |
| 30 | [Animal Island UI](https://github.com/guokaigdg/animal-island-ui/tree/HEAD/skills/animal-island-ui-style) | guokaigdg | 5.3K† | 4/5 | website, landing, component | Warm cream and mint, chunky rounded controls, cozy-game feel |
| 31 | [hue](https://github.com/dominikmartn/hue) 💎 | dominikmartn | 998 | 4/5 | landing, website, product | Brand-derived tokens, composed hero stages |
| 32 | [auteur](https://github.com/agiwhitelist/auteur) 💎 | agiwhitelist | 944 | 5/5 | landing, website, product | Film-directed scroll storytelling, one committed peak |
| 33 | [qiaomu-design](https://github.com/joeseesun/qiaomu-design) 💎 | joeseesun | 712 | 4/5 | landing, website, product | Brand-DNA borrowing, dense craft details, CJK-correct type |
| 34 | [tastemaker](https://github.com/codeswithroh/tastemaker/tree/HEAD/skills/tastemaker) 💎 | codeswithroh | 677 | 4/5 | landing, website, product | Mood-preset SaaS polish, grounded copy, scroll reveals |
| 35 | [taste-skill (site DNA)](https://github.com/senlindesign/taste-skill) 💎 | senlindesign | 618 | 4/5 | landing, website, brand | Measured design DNA from a reference URL |
| 36 | [craft](https://github.com/diego3g/craft/tree/HEAD/skills) 💎 | Diego Fernandes | 600 | 4/5 | product, dashboard, mobile | State-complete product screens, role-named tokens |
| 37 | [ui-craft](https://github.com/educlopez/ui-craft) 💎 | educlopez | 540 | 4/5 | dashboard, product, component | Measured product-first SaaS craft |
| 38 | [designtaste](https://github.com/ethanplusai/designtaste/tree/HEAD/skills/design-taste) 💎 | ethanplusai | 402 | 4/5 | landing, website, product | Product-at-work hero from studied references |
| 39 | [Immersive Section](https://github.com/DanteboIz420/immersive-section-skill/tree/HEAD/skills/immersive-section) 💎 | Oversight Supply | 320 | 4/5 | landing, 3d, website | One real-time 3D scroll scene built around a physical move |
| 40 | [NERV UI](https://github.com/TheGreatGildo/nerv-ui) 💎 | TheGreatGildo | 243 | 4/5 | dashboard, landing, poster | Black command-center screen with orange labels, green data, and scanlines |
| 41 | [OJO design skills](https://github.com/touchine-ojo/OJO-Design-Skills/tree/HEAD/skills) 💎 | touchine-ojo | 235 | 4/5 | landing, website, product | Register dials, hero tiers, pixel-sticker paper |
| 42 | [charles-skills design](https://github.com/LemonFace0309/charles-skills/tree/HEAD/skills/design) 💎 | LemonFace0309 | 724† | 5/5 | landing, website, product | Product-world direction, one earned moment |
| 43 | [Better Design](https://github.com/moddingflow/better-design/tree/HEAD/skills/better-design) 💎 | Moddingflow | 134 | 4/5 | landing, website, product | Varies by deal, with a concrete material and careful press and hover feedback |
| 44 | [Tactile Design](https://github.com/kosta4a/tactile-design/tree/HEAD/skills/tactile-design) 💎 | kosta4a | 119 | 5/5 | product, dashboard, component | Quiet product UI that feels physical: sand neutrals, crisp 1px rings, controls that squeeze |
| 45 | [UI Taste](https://github.com/rob1-alt/ui-taste/tree/HEAD/skills/ui-taste) 💎 | rob1-alt | 83 | 4/5 | landing, website, product | Poster-scale landing page built on one bold bet |
| 46 | [GradientDeck](https://github.com/VenoM9078/gradientdeck-skill/tree/HEAD/skills/gradientdeck) 💎 | VenoM9078 | 52 | 4/5 | landing, website, product | A page built from one world the subject's audience knows |

</details>

<details>
<summary><b>Terminal apps</b> (7) · Command lines, keyboard controls and layouts on a character grid.</summary>

| | Skill | By | Stars | Score | Made for | Look |
|--:|---|---|--:|:-:|---|---|
| 1 | [TUI Design](https://github.com/gfargo/tui-design-skill/tree/HEAD/plugins/tui-design/skills/tui-design) 💎 | gfargo | 54 | 4/5 | tui | Terminal app with aligned panes, box-drawing borders, and a key-hint footer |
| 2 | [Awesome TUI Design](https://github.com/cola-runner/awesome-tui-design) 💎 | cola-runner | 53 | 4/5 | tui | Sixteen terminal styles from amber phosphor to dense live monitors |
| 3 | [CLI Style](https://github.com/spf13/cli-style/tree/HEAD/cli-style) 💎 | Steve Francia (spf13) and spf13 labs LLC | 38 | 4/5 | tui | Spare command transcripts with concrete previews and terse responses |
| 4 | [TUI Design Craft](https://github.com/diegomarino/tui-design/tree/HEAD/skills/tui-design) 💎 | diegomarino | 28 | 5/5 | tui | Keyboard-driven terminal layouts with one distinctive visual element |
| 5 | [Monospace Design TUI](https://github.com/coreyt/monospace-design-tui) 💎 | coreyt | 13 | 4/5 | tui | Classic text windows, shaded dialogs, and a function-key strip |
| 6 | [Responsive Terminal Layouts](https://github.com/tachyon-beep/skillpacks) 💎 | tachyon-beep | 16† | 4/5 | tui | Compact lists with aligned numeric columns and a preview that follows selection |
| 7 | [CLI Design](https://github.com/tleguede-works/cli-design/tree/HEAD/skills/cli-design) 💎 | tleguede-works | — | 4/5 | tui | Aligned command output, compact status marks, and indented hints |

</details>

<details>
<summary><b>Charts, documents and presentations</b> (25) · Data visualization, diagrams, reports and slide decks.</summary>

| | Skill | By | Stars | Score | Made for | Look |
|--:|---|---|--:|:-:|---|---|
| 1 | [archify](https://github.com/tt-a1i/archify) | tt-a1i | 114.9K† | 3/5 | diagram | Evidence-first semantic-typed system maps |
| 2 | [theme-factory](https://github.com/anthropics/skills/tree/HEAD/skills/theme-factory) | Anthropic | 213.1K† | 2/5 | slides, brand | Four-color palettes, system font pairings |
| 3 | [PPT Master](https://github.com/hugohe3/ppt-master) | Hugo He | 87.4K | 3/5 | slides | Consulting-grade native PowerPoint slide craft |
| 4 | [diagram-design](https://github.com/cathrynlavery/diagram-design/tree/HEAD/skills/diagram-design) | cathrynlavery | 84.5K | 5/5 | diagram | Editorial paper schematics, one tangerine focal |
| 5 | [frontend-slides](https://github.com/zarazhangrui/frontend-slides) | zarazhangrui | 35.2K | 4/5 | slides | Animated 16:9 web decks, 34 bold templates |
| 6 | [Anatomy](https://github.com/wheresryan22/anatomy) | wheresryan22 | 33.4K | 5/5 | diagram, illustration, graphic | Isometric line-art cutaways and exploded machines, one lit accent |
| 7 | [baoyu-slide-deck](https://github.com/JimLiu/baoyu-skills/tree/HEAD/skills/baoyu-slide-deck) | Jim Liu | 28.8K† | 2/5 | slides | AI-rendered image slides, 17 style presets |
| 8 | [guizang-ppt](https://github.com/op7418/guizang-ppt-skill) | op7418 | 31.8K | 5/5 | slides | Monocle e-ink magazine or Swiss IKB decks |
| 9 | [baoyu-diagram](https://github.com/JimLiu/baoyu-skills/tree/HEAD/skills/baoyu-diagram) | Jim Liu | 28.8K† | 3/5 | diagram | Dark slate grid, neon semantic strokes, mono |
| 10 | [Kami](https://github.com/tw93/Kami/tree/HEAD/skills/kami) | tw93 | 12.9K | 4/5 | document, slides, diagram | Warm paper, one serif, ink-blue accent |
| 11 | [visual-explainer](https://github.com/nicobailon/visual-explainer/tree/HEAD/plugins/visual-explainer) | nicobailon | 12K | 4/5 | diagram, slides | Figure-first explainer pages, quiet ground, one signal |
| 12 | [Animated Charts and Infographics](https://github.com/iart-ai/data-animation-skills) 💎 | iart.ai | 39† | 4/5 | chart, motion, video | Ranked bars in motion or staggered icons, numbers, and connectors |
| 13 | [MiniMax PDF](https://github.com/MiniMax-AI/skills/tree/HEAD/skills/minimax-pdf) | MiniMax | 14K† | 4/5 | document | Large geometric covers, paired typefaces, and restrained editorial pages |
| 14 | [Dimensional Drawing](https://github.com/enesozturk/dimensional-drawing/tree/HEAD/skills/dimensional-drawing) | enesozturk | 2.6K | 4/5 | document, diagram, graphic | Monochrome engineering sheets, exploded views, hatching, and dimension tables |
| 15 | [Hire Your Mck](https://github.com/brianlee0113/hire-your-mck/tree/HEAD/plugin/skills/hire-your-mck) | brianlee0113 | 2.4K | 4/5 | slides, document, chart | Plain consulting deck: Georgia and Arial, navy, one accent |
| 16 | [README Design](https://github.com/oil-oil/beautify-github-readme/tree/HEAD/skills/beautify-github-readme) | oil-oil | 2.1K | 4/5 | document, graphic | Project-specific SVG banners, concise GitHub documentation, and early examples |
| 17 | [Tufte Data Visualization](https://github.com/caylent/tufte-data-viz) 💎 | Caylent | 255 | 4/5 | chart, dashboard, review | Serif labels, quiet range frames and a single accent |
| 18 | [Design Diversity](https://github.com/epoko77-ai/design-diversity/tree/HEAD/skills/design-pick) 💎 | epoko77-ai | 392† | 4/5 | slides, landing, website | One of about 60 named styles, from split-flap boards to risograph print |
| 19 | [Slide Wright](https://github.com/arifszn/slide-wright/tree/HEAD/slide-wright) 💎 | arifszn | 75 | 4/5 | slides, chart | Boardroom HTML deck with a theme taken from the subject |
| 20 | [Evident Charts](https://github.com/rhiever/evident-charts/tree/HEAD/skills/evident-charts) 💎 | rhiever | 69 | 5/5 | chart, graphic, slides | One-claim charts: finding as title, gray context, one accent, direct labels |
| 21 | [Karthik Data Visualization](https://github.com/skthewimp/karthik-data-visualization-skill) 💎 | Karthik S | 54 | 5/5 | chart, dashboard, review | Direct labels, restrained color and callouts anchored to real comparisons |
| 22 | [Despined Charts](https://github.com/tvhahn/matplotlib-skill/tree/HEAD/skills/matplotlib) 💎 | Tim von Hahn | 41 | 4/5 | chart | Spine-free scientific figures, faint guides and close annotations |
| 23 | [PDF Design](https://github.com/janus-tiu/pdf-design-skills) 💎 | janus-tiu | 21 | 5/5 | document, chart, graphic | Vermilion magazine spreads, soft green workbooks, dark grids, blue sketches, or bold book jackets |
| 24 | [Plain Docs](https://github.com/0x6Ason/plain-docs/tree/HEAD/skills/plain-docs) 💎 | 0x6Ason | 1 | 5/5 | document, diagram, chart | Black type, generous margins, blue chapter numbers, and fine technical drawings |
| 25 | [Scroll Report](https://github.com/GregoryKogan/pdf-report-skill/tree/HEAD/skills/pdf-report) 💎 | GregoryKogan | — | 4/5 | document, chart | Narrow dark reports, large figures, precise meters, and compact charts |

</details>

<details>
<summary><b>Illustration, 3D and pixel art</b> (20) · Drawings, scenes, shaders, sprites and tilesets.</summary>

| | Skill | By | Stars | Score | Made for | Look |
|--:|---|---|--:|:-:|---|---|
| 1 | [Stageshow](https://github.com/benjitaylor/skills/tree/HEAD/stageshow) | benjitaylor | 4.8K† | 5/5 | illustration, motion, landing | Cropped, believable faux product UI: quiet greys, one real story, a cursor with a cause |
| 2 | [pixelfx](https://github.com/patch-gg/pixelfx/tree/HEAD/skills/pixelfx) | Patch | 14.4K | 5/5 | pixel, motion, graphic | Bright pixel rims, spark trails, and choreographed impacts |
| 3 | [Three.js AAA Graphics and VFX](https://github.com/majidmanzarpour/threejs-game-skills) | majidmanzarpour | 4.1K† | 4/5 | 3d, motion | Sculpted game scenes with readable silhouettes and timed effects |
| 4 | [Papercraft](https://github.com/xikhar/papercraft/tree/HEAD/skills/papercraft) | xikhar | 5.4K | 5/5 | illustration, 3d, motion | Pop-up book worlds: matte printed cardstock, hinged pieces, macro tilt-shift lens |
| 5 | [Pixelcore](https://github.com/xikhar/pixelcore/tree/HEAD/skills/pixelcore) | xikhar | 3.9K | 5/5 | pixel, illustration, motion | Lit, layered pixel art with computed 2D light, haze, and parallax |
| 6 | [Anidoodle](https://github.com/alexgreensh/anidoodle/tree/HEAD/skills/anidoodle) | alexgreensh | 3.4K | 5/5 | illustration, motion, video | 32 hand-made styles drawn in code: woodcut, riso, ink, cut paper |
| 7 | [Sprite Stacking](https://github.com/danielwh2/ply2d/tree/HEAD/skills/sprite-stacking) | danielwh2 | 3.3K | 5/5 | pixel, 3d, motion | Rotating pixel miniatures, projected shadows, and crisp stepped highlights |
| 8 | [Line Art Animation](https://github.com/JDhruv14/line-art-animation) | JDhruv14 | 1.8K | 4/5 | illustration, motion, video | Thin wobbly ink on warm paper: faceless figures who walk, cycle, and react through day and night |
| 9 | [Open 3D Skills](https://github.com/Moh4696/open-3d-skills) 💎 | Moh4696 | 922† | 4/5 | 3d, product, motion | Architect's-model 3D scenes, real light, labelled teardowns |
| 10 | [pxl pixel art](https://github.com/crsolver/claude-pxl) 💎 | crsolver | 796 | 4/5 | pixel, graphic, illustration | Crisp pixel scenes, material wear, and pools of colored light |
| 11 | [Shader Art Coding](https://github.com/gokayfem/shader-skills/tree/HEAD/skills/shader-art-coding) | gokayfem | 1.6K† | 4/5 | 3d, graphic, motion | Procedural landscapes, sculpted forms, and luminous WebGL studies |
| 12 | [World Taste](https://github.com/StarKnightt/world-taste/tree/HEAD/skills/world-taste) 💎 | StarKnightt | 498 | 5/5 | 3d, motion, landing | Real places at a real time of day in three.js: one low sun, tinted shadows, near, middle, and far |
| 13 | [Cinematic Three.js Scenes](https://github.com/michaelheina/threejs-cinematic-skill-for-agents/tree/HEAD/skills/threejs-cinematic-scenes) 💎 | michaelheina | 462 | 4/5 | 3d, video, motion | Widescreen landscapes, layered haze, and slow camera moves |
| 14 | [Plotter](https://github.com/pasqualevitiello/plotter/tree/HEAD/skills/plotter) 💎 | pasqualevitiello | 289 | 5/5 | illustration, diagram, graphic | Flat blueprint drawings: one ink, one line weight, one construction relationship |
| 15 | [Spotkit](https://github.com/Devesh-Shirsath/spotkit) 💎 | Devesh-Shirsath | 185 | 4/5 | illustration, product, landing | Quiet abstract UI spot illustrations: hairlines, placeholder bars, one floating card |
| 16 | [Diorama](https://github.com/educlopez/diorama) 💎 | educlopez | 77 | 5/5 | illustration, 3d, pixel | Small animated isometric worlds on a rounded base in six themes, or a 320 by 240 dithered pixel miniature |
| 17 | [Pixel3D](https://github.com/fanhhh1103/pixel3d-skill/tree/HEAD/skills/pixel3d) 💎 | fanhhh1103 | 1 | 4/5 | 3d, pixel | Pixelated 3D with stepped shading, dither, and inked edges |
| 18 | [Glimmercell Pixel Art](https://github.com/hlemrawash27-gif/Glimmercell/tree/HEAD/skills/glimmercell-pixel-art) 💎 | hlemrawash27-gif | 1 | 4/5 | pixel, illustration, motion | Small lineless sprites, clean silhouettes, and precise character motion |
| 19 | [Krillion Pixel](https://github.com/aryaveerj-debug/krillion-pixel-art-skill/tree/HEAD/skills/krillion-pixel) 💎 | aryaveerj-debug | 1 | 4/5 | pixel, illustration, graphic | Chunky, saturated sprites against dithered night scenes |
| 20 | [Pixel Scroll World](https://github.com/Shrinidhi-KJ/pixel-scroll-world/tree/HEAD/skills/pixel-scroll-world) 💎 | Shrinidhi-KJ | — | 5/5 | pixel, website, landing | Scroll-driven handheld RPG scenery with HTML dialogue windows |

</details>

<details>
<summary><b>Graphics and identity</b> (22) · Posters, social posts, email, logos, icons and brand systems.</summary>

| | Skill | By | Stars | Score | Made for | Look |
|--:|---|---|--:|:-:|---|---|
| 1 | [canvas-design](https://github.com/anthropics/skills/tree/HEAD/skills/canvas-design) | Anthropic | 213.1K† | 4/5 | poster, graphic | Philosophy-first museum-grade abstract posters |
| 2 | [algorithmic-art](https://github.com/anthropics/skills/tree/HEAD/skills/algorithmic-art) | Anthropic | 213.1K† | 3/5 | graphic, motion, poster | Seeded p5.js generative art, parameter sidebar |
| 3 | [logo-design-skill](https://github.com/kaankiziltug/logo-design-skill/tree/HEAD/skills/logo-design) | kaankiziltug | 10.2K | 5/5 | logo, brand, icon | Black-first geometric SVG marks, tested at 16 px |
| 4 | [Guizang Social Cards](https://github.com/op7418/guizang-social-card-skill) | op7418 | 8.7K | 5/5 | social, graphic | E-ink magazine or Swiss grid carousels and covers |
| 5 | [pixel2motion](https://github.com/nolangz/pixel2motion) | nolangz | 2.8K | 4/5 | logo, motion, brand | Disney-principle logo reveals, field-tested draw-ons |
| 6 | [Antialgorithm](https://github.com/mankidev/antialgorithm) | mankidev | 2.6K | 4/5 | poster, graphic, illustration | Visible print or machine process, not vector polish |
| 7 | [logo-generator](https://github.com/op7418/logo-generator-skill) | op7418 | 2.5K | 3/5 | logo, brand | Abstract geometric dot-and-line tech marks |
| 8 | [Kubai Icons](https://github.com/kubai087/kubai-icons) | kubai087 | 2.4K | 5/5 | icon | Hugeicons-smooth duotone, SF-style line, semantic hover motion |
| 9 | [Mondo poster design](https://github.com/joeseesun/qiaomu-mondo-poster-design) | joeseesun | 1.5K | 3/5 | poster, graphic | Screen-print posters: flat inks, negative-space puns |
| 10 | [icon-design](https://github.com/Jaksenc/icon-design/tree/HEAD/skills/icon-design) | Jaksenc | 1.2K | 4/5 | icon, review, fix | Understated geometric strokes, optically verified |
| 11 | [Draw Icons](https://github.com/ronykax/skills/tree/HEAD/skills/draw-icons) 💎 | ronykax | 435† | 4/5 | icon | Expressive SVG icon sets fitted to the product: slab, jelly, chisel, etch, vellum, thumbprint, pixel |
| 12 | [bencium innovative UX designer](https://github.com/bencium/bencium-marketplace) 💎 | bencium | 518 | 4/5 | brand, landing, website | Typography-only directions from subject evidence |
| 13 | [design.how](https://github.com/arla6ka/design.how/tree/HEAD/skills) 💎 | arla6ka | 728 | 4/5 | logo, icon, brand | Grid-built marks, frame-clocked product motion |
| 14 | [Brand Identity](https://github.com/fatihaydost/brand-identity-skill/tree/HEAD/skills/brand-identity) 💎 | fatihaydost | 639 | 5/5 | brand, logo, review | Identity boards: simple geometric mark, type pair, and small palette from one idea |
| 15 | [Epic Infographics](https://github.com/OrRon/EpicInfographics/tree/HEAD/skills/epic-infographics) 💎 | OrRon | 523 | 5/5 | graphic, poster, chart | Scene-built infographics: park vista, cutaway, isometric world, naturalist plate |
| 16 | [Collateral Design](https://github.com/zstvns/design-skills) 💎 | zstvns | 97† | 4/5 | brand, poster, social | Branded print, ads, and decks on a varied 8-column grid, with the logo at the foot |
| 17 | [Victor Design](https://github.com/victorzhang016-code/victor-design) 💎 | victorzhang016-code | 72 | 4/5 | poster, graphic, slides | Dense, film-poster richness with treated photography |
| 18 | [Instagram Carousel](https://github.com/social-media-skills/instagram-carousel-skill/tree/HEAD/skills/instagram-carousel-skill) 💎 | social-media-skills | 38 | 4/5 | social | Quiet editorial or phone notes, oversized type, minimal branding |
| 19 | [Email Design](https://github.com/CosmoBlk/email-design) 💎 | George Hartley | 9 | 4/5 | email | Single-column letters, lookbooks and launches with deliberate spacing |
| 20 | [OG Launch Cards](https://github.com/abdiraimov-otabek/claude-code-og-image-skill/tree/HEAD/skills/og-images) 💎 | abdiraimov-otabek | 15 | 4/5 | social, graphic | Large dark type, a light brand tint, and one real app capture |
| 21 | [OG Social Cards](https://github.com/kostja94/social-cards-skills) 💎 | kostja94 | 13 | 4/5 | social, graphic | Large type, a strong grid, and a single visual focus |
| 22 | [Editorial Infographics](https://github.com/aosoficial/agent-infographic-skill) 💎 | aosoficial | 10 | 4/5 | social, graphic, diagram | One diagram on paper, direct labels, one accent |

</details>

<details>
<summary><b>Motion and video</b> (18) · UI animation, product films and motion graphics.</summary>

| | Skill | By | Stars | Score | Made for | Look |
|--:|---|---|--:|:-:|---|---|
| 1 | [Remotion skills](https://github.com/remotion-dev/skills) | Remotion | 10.5K† | 2/5 | video, motion | Frame-driven interpolate/spring timelines, no house style |
| 2 | [Emil design engineering](https://github.com/emilkowalski/skills/tree/HEAD/skills/emil-design-eng) | Emil Kowalski | 68.9K† | 4/5 | component, motion, product | Restrained, purposeful motion and tactile press feedback |
| 3 | [apple-design (Emil)](https://github.com/emilkowalski/skills/tree/HEAD/skills/apple-design) | Emil Kowalski | 68.9K† | 4/5 | motion, component, mobile | Spring physics, glass chrome, tuned system type |
| 4 | [ASCII Video](https://github.com/NousResearch/hermes-agent/tree/HEAD/skills/creative/ascii-video) | SHL0MS and Nous Research | 276.9K† | 4/5 | video, motion, graphic | Layered, full-color ASCII scenes with glowing glyphs and trails |
| 5 | [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | Vincentwei1021 | 29.6K | 5/5 | video, motion | Cinematic launch-film shot recipes, frame-exact timing |
| 6 | [HyperFrames](https://github.com/heygen-com/hyperframes/tree/HEAD/skills/hyperframes) | HeyGen | 115.5K† | 5/5 | video, motion | Story-first launch films; numbers replace adjectives |
| 7 | [GSAP skills](https://github.com/greensock/gsap-skills/tree/HEAD/skills) | GreenSock | 20.6K | 2/5 | motion, video, landing | Official GSAP API patterns, no house style |
| 8 | [cinetic](https://github.com/Leonxlnx/cinetic/tree/HEAD/skills/cinetic) | Leonxlnx | 15K | 5/5 | video, motion | Story-led product films, exponential-curve motion, sans-only |
| 9 | [Huashu Art Motion](https://github.com/alchaincyf/huashu-art-motion) | alchaincyf | 9.2K | 4/5 | video, motion, illustration | Painterly films drawn in code: Monet, Van Gogh, ink wash, cut paper, mosaic, and about 45 more |
| 10 | [transitions.dev](https://github.com/Jakubantalik/transitions.dev) | Jakubantalik | 8.5K | 4/5 | motion, component, landing | Dotted agent-generation reveals, tokenized motion scale |
| 11 | [motion-design](https://github.com/LottieFiles/motion-design-skill/tree/HEAD/skills/motion-design) | LottieFiles | 5.2K | 3/5 | motion, component, video | Disney-principle archetypes with timing tables |
| 12 | [MG Styles 15](https://github.com/Vincentwei1021/mg-styles-15) | Vincentwei1021 | 5.2K | 4/5 | video, motion, illustration | One of fifteen classic motion-graphics styles, such as cel boil, collage, Bauhaus, isometric, liquid, pixel, and Japanese variety captions |
| 13 | [OpenMotion](https://github.com/nexu-io/openmotion) | nexu-io | 21.3K† | 4/5 | video, motion, review | Director-led, anti-PPT motion; content itself performs |
| 14 | [Animate](https://github.com/cth9191/animate/tree/HEAD/plugins/animate/skills/animate) | cth9191 | 3.2K | 4/5 | video, motion, illustration | Short story films in cut paper, crosshatch, riso, sketchbook, math, isometric, or pixel style |
| 15 | [motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | Tejashmakwana | 2.5K | 5/5 | video, motion, product | A different world per product, no house style |
| 16 | [design-motion-principles](https://github.com/kylezantos/design-motion-principles/tree/HEAD/skills/design-motion-principles) | kylezantos | 1.8K | 4/5 | motion, component, review | Restrained purposeful motion through designer lenses |
| 17 | [motion-video-kit](https://github.com/echris6/motion-video-kit/tree/HEAD/business-motion-film) | echris6 | 1.6K | 4/5 | video, motion, review | SaaS launch-film mechanisms, carried objects, dense frames |
| 18 | [Scrolltide Shaders](https://github.com/scrolltide/shaders-skill/tree/HEAD/skills/scrolltide-shaders) 💎 | Scrolltide | 13 | 5/5 | motion, graphic, 3d | Quiet, grainy WebGL loops with precise color transitions |

</details>

<details>
<summary><b>Rules, references, reviews and fixes</b> (27) · Checklists, critiques and reference collections.</summary>

| | Skill | By | Stars | Score | Made for | Look |
|--:|---|---|--:|:-:|---|---|
| 1 | [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/ui-ux-pro-max) | nextlevelbuilder | 174.5K | 3/5 | landing, website, product | Searchable catalogue of styles, palettes, font pairs |
| 2 | [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | VoltAgent | 147.7K | 4/5 | landing, website, product | Token-exact recreations of real brand sites |
| 3 | [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines) | Vercel | 1.6K | 3/5 | review, fix | Terse file:line interface compliance audit |
| 4 | [unslop](https://github.com/heydamir/unslop/tree/HEAD/skills/unslop) | heydamir | 34.8K | 5/5 | fix, review, landing | Quiet tinted chrome, one rich moment |
| 5 | [ui-design plugin](https://github.com/wshobson/agents/tree/HEAD/plugins/ui-design) | wshobson | 44.2K† | 2/5 | product, dashboard, component | Tailwind-default tokens: Inter, blue-600, 8pt grid |
| 6 | [web-design-reviewer](https://github.com/github/awesome-copilot/tree/HEAD/skills/web-design-reviewer) | GitHub | 42.5K† | 2/5 | review, fix | Browser QA loop, no aesthetic |
| 7 | [Jakub Krehel skills](https://github.com/jakubkrehel/skills) | Jakub Krehel | 14.7K | 4/5 | product, dashboard, component | Exact-value product polish, OKLCH ramps, restrained motion |
| 8 | [UI Skills](https://github.com/ibelick/ui-skills/tree/HEAD/skills/{baseline-ui,improve-ui,fixing-accessibility}) | ibelick | 12.8K | 3/5 | product, dashboard, component | Deslop rules, conservative defaults |
| 9 | [anti-slop](https://github.com/miqdadbadjuber/anti-slop) | miqdadbadjuber | 12K | 4/5 | landing, website, product | Purpose-tested anti-slop filter with liveliness dials |
| 10 | [apple-design-skill](https://github.com/dickwu/apple-design-skill/tree/HEAD/plugin/skills/apple-design) | dickwu | 10.1K | 4/5 | mobile, product, component | IOS system UI with floating glass bars |
| 11 | [make-interfaces-feel-better](https://github.com/jakubkrehel/make-interfaces-feel-better/tree/HEAD/skills/make-interfaces-feel-better) | Jakub Krehel | 4.7K | 4/5 | fix, review, component | Stable targets, concentric radii, layered-shadow polish |
| 12 | [design-critique](https://github.com/anthropics/knowledge-work-plugins/tree/HEAD/design/skills/design-critique) | Anthropic | 38.7K† | 2/5 | review | Generic five-lens critique, no style |
| 13 | [unslop-anything](https://github.com/erkamyaman/unslop-anything/tree/HEAD/skills/unslop-anything) | erkamyaman | 5.4K | 5/5 | review, fix, landing | User-friction first, kills old and new defaults |
| 14 | [designer-skills](https://github.com/Owl-Listener/designer-skills) | Owl-Listener | 3.8K† | 2/5 | product, dashboard, mobile | Textbook Gestalt and design-system fundamentals |
| 15 | [Uncodixfy](https://github.com/cyxzdev/Uncodixfy) | cyxzdev | 2.7K | 3/5 | dashboard, product, component | Plain utilitarian app UI, anti-Codex defaults |
| 16 | [TypeUI fundamentals](https://github.com/bergside/typeui/tree/HEAD/skills/fundamentals) | bergside | 2.3K | 2/5 | component, product, dashboard | Rule-bound conventional SaaS hygiene, no direction |
| 17 | [unslop-ui](https://github.com/felipebasurto/unslop-ui/tree/HEAD/skills/unslop-ui) | felipebasurto | 1.4K | 4/5 | fix, review, landing | Subtractive copy and chrome cleanup pass |
| 18 | [DESIGN.md JP](https://github.com/kzhrknt/awesome-design-md-jp) | kzhrknt | 1.1K | 4/5 | website, product, landing | In the manner of a named Japanese brand or service site |
| 19 | [userinterface-wiki](https://github.com/raphaelsalaja/userinterface-wiki/tree/HEAD/skills) 💎 | Raphael Salaja | 982 | 3/5 | component, motion, review | Code-level rules for motion, type, UX laws |
| 20 | [design-review](https://github.com/OneRedOak/claude-code-workflows/tree/HEAD/design-review) | OneRedOak | 3.9K† | 3/5 | review, fix, product | Seven-phase live-browser design QA |
| 21 | [iOS DESIGN.md](https://github.com/Meliwat/awesome-ios-design-md) 💎 | Meliwat | 696 | 4/5 | mobile, product, component | IPhone screens in the manner of a named app |
| 22 | [refactoring-ui](https://github.com/edisonmbli/refactoring-ui-skill/tree/HEAD/skills/refactoring-ui) 💎 | edisonmbli | 627 | 4/5 | product, dashboard, component | Hierarchy-first Refactoring UI constraints, style-neutral |
| 23 | [Draftbit Mobile Taste](https://github.com/draftbit/mobile-taste-skill) 💎 | Draftbit | 70† | 4/5 | mobile, review | Compact phone flows, labeled tabs, grouped rows, and clear recovery actions |
| 24 | [Raphael Salaja skills](https://github.com/raphaelsalaja/skills/tree/HEAD/skills) 💎 | Raphael Salaja | 91† | 4/5 | component, product, dashboard | Restrained exact-value craft, broken-versus-fixed rules |
| 25 | [Gridlines](https://github.com/pritamux/gridlines/tree/HEAD/skills/gridlines) 💎 | pritamux | 293 | 4/5 | fix, review, product | Keeps the existing look; lines everything up on measured edges |
| 26 | [avoid-ai-design](https://github.com/funboy322/avoid-ai-design) 💎 | funboy322 | 200 | 4/5 | review, fix, landing | Subject-grounded rewrite of ~70 cataloged tells |
| 27 | [Last Mile](https://github.com/AnimaEcho/last-mile/tree/HEAD/skills/last-mile) 💎 | AnimaEcho | 98 | 4/5 | fix, review, product | Keeps the existing look; tightens states, corners, type, and behaviour |

</details>

💎 marks smaller projects selected at review, usually rated 4 or 5 out of 5. † marks stars shared by an entire collection. Scores range from 2 (generic advice) to 5 (distinctive, well-executed guidance). Stars refresh weekly. Last catalog review 2026-12-21.
<!-- skills:end -->

### Further reading

Four other projects are linked for reference only and excluded from the count. Their licensing either limits reuse or leaves the terms for the guide unclear. See [LeMo OpusCar](https://github.com/lemomo-ai/lemo-opuscar), [Scandinavian Design](https://github.com/ericzakariasson/scandinavian-design), [Tufte VDQI](https://github.com/gnurio/tufte-vdqi-plugin) and [Nature SciVis Studio](https://github.com/everynight31/nature-scivis-studio).

## Safety

Design skills are instructions your agent will follow, so Taste Test treats them as untrusted until reviewed.

- **Nothing is vendored here.** `fetch.py` downloads each skill from its own repository at the commit that was reviewed, sparse and shallow, and checks every file against the SHA-256 in [`skills.lock.json`](skills/taste-test/skills.lock.json). One mismatch and that skill doesn't install.
- **The installer never runs downloaded code.** It skips install scripts, hooks and package managers. Git runs with hooks, symlinks, LFS filters, and local-file transport turned off.
- **Review limits what gets installed.** The [review rules](maintain/drops.json) exclude files such as installers, telemetry and scripts that write global configuration. Ten skill headers have permission keys stripped. Three guides install as reviewed excerpts. A change to the original source of an excerpt requires a new review.
- **Skills stay inert.** They live in `~/.taste-test`, outside every agent's skill folders, so none of them registers as a skill or hook by itself.
- **Subagents get the same rules every time:** no installs, telemetry, sign-ins, paid APIs, credential reads, global config edits, or writes outside the run folder, and only the scripts the catalog allows.

`python3 compare.py show <slug>` prints the review notes for any skill. The full process is in [`maintain/`](maintain/README.md). To report a problem, see [SECURITY.md](SECURITY.md).

## FAQ

<details>
<summary><b>What does a run cost?</b></summary>

About 90,000 to 150,000 tokens per skill, so 1.1 to 1.8 million tokens for a routed run of 12, plus your independent designs. A working app page with many states costs more: the data table above took over 200,000 per skill, and the settings screen nearly 300,000 and about half an hour. `--size 6` is a cheaper first pass. The optional Jev call costs a fraction of a cent.
</details>

<details>
<summary><b>Which agents does it work with?</b></summary>

Claude Code and Codex, and any agent that reads SKILL.md files and can run subagents. Mixed-model runs need an environment that can reach Claude, GPT, and Gemini. Otherwise, `--models single` keeps every pick on your agent's own model family.
</details>

<details>
<summary><b>Why blind?</b></summary>

Names anchor taste. A design labeled with a 100,000-star skill gets a kinder look than the same design labeled "Design F". Blind mode shuffles the order, hides the names, and reveals them after you pick.
</details>

<details>
<summary><b>Does it work with an existing design system?</b></summary>

Yes. Your agent keeps using your system by default and runs Taste Test only when you ask for alternatives. Your tokens and components then become shared constraints in the brief.
</details>

<details>
<summary><b>Can I suggest a skill?</b></summary>

Please do: [open a skill suggestion](https://github.com/dylantarre/taste-test/issues/new?template=suggest-a-skill.yml). Every addition gets the same review: read its instruction files and scripts, score it, drop risky files, and pin it.
</details>

<details>
<summary><b>I maintain one of these skills. Can I change how it's described?</b></summary>

Yes. Open an issue to correct a description or score, or to have your skill removed. Taste Test only links to your repository, and your license stays yours; `show` prints it for every skill.
</details>

## Contributing

Bug reports, skill suggestions, and better routing ideas are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

The design skills belong to their authors, and the table above links to every one. Thank you to Anthropic, Paul Bakaus, Leonxlnx, Nutlope, heydamir, VoltAgent, Emil Kowalski, and everyone else who publishes their taste for agents to use. Brief classification uses [Jev](https://openrouter.ai/typesafe/jev-1.13) on OpenRouter.

[CLI Style](https://cli.style/) © 2026 Steve Francia (spf13), spf13 labs LLC and contributors. Its prose is [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). The [additional grant](https://github.com/spf13/cli-style/blob/HEAD/LICENSE) permits agents to load the unmodified skill.

Made by [Dylan Tarre](https://www.dylantarre.com). Taste Test is MIT licensed. The design skills that `fetch.py` downloads are not part of it: each one stays under its own authors' license, which `compare.py show <slug>` prints.

<div align="center">

**If Taste Test helped you find a direction, a star helps other people find it.** ⭐

<a href="https://star-history.com/#dylantarre/taste-test&Date"><picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=dylantarre/taste-test&type=Date&theme=dark"><img src="https://api.star-history.com/svg?repos=dylantarre/taste-test&type=Date&theme=light" alt="Star history for dylantarre/taste-test" width="600"></picture></a>

</div>
