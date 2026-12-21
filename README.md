<div align="center">

<a href="https://dylantarre.github.io/taste-test/"><img src="assets/hero.webp" alt="Twelve design skills each designed the same coffee-subscription landing page, shown as a grid of twelve very different pages" width="100%"></a>

# Taste Test

### One brief. A dozen AI design skills. Pick the winner blind.

Taste Test is a skill for Claude Code and Codex. It sends your design brief to about 12 of 90 reviewed design skills at once, including Anthropic's frontend-design, Impeccable, Taste Skill, Hallmark, and unslop, then shows every result side by side so you choose by eye instead of by star count.

[![GitHub stars](https://img.shields.io/github/stars/dylantarre/taste-test?style=flat&color=f5b544&label=stars)](https://github.com/dylantarre/taste-test/stargazers)
[![Design skills](https://img.shields.io/badge/design_skills-90-0b111d)](#the-90-skills)
[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-d97757)](#install)
[![Codex skill](https://img.shields.io/badge/Codex-skill-10a37f)](#install)
[![Checks](https://github.com/dylantarre/taste-test/actions/workflows/check.yml/badge.svg)](https://github.com/dylantarre/taste-test/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-3b82f6)](LICENSE)

**[Take the blind test →](https://dylantarre.github.io/taste-test/?blind=1)** &nbsp;·&nbsp; [Install](#install) &nbsp;·&nbsp; [How it works](#how-it-works) &nbsp;·&nbsp; [The 90 skills](#the-90-skills) &nbsp;·&nbsp; [Safety](#safety)

</div>

## Why

There are hundreds of design skills for coding agents now. Each one has a strong opinion about type, color, layout, and what "AI slop" looks like, and the only way to know which opinion fits your project is to see it. Taste Test makes that cheap: one brief goes in, and a gallery of real, working pages comes out.

- **Routed, not random.** The router reads your brief and picks skills that fit the job (landing page, dashboard, slides, logo, video, and more), plus newer skills, underrated gems, and one to three wildcards from a neighbouring job.
- **Each skill on its own model.** Every pick runs in its own subagent on the newest model in its family: Claude, GPT through Codex, or Gemini, whichever the skill was written for, plus a swap or two for surprise.
- **A control group.** Your agent also designs one to three pages with no skill at all, so you can see what each skill actually adds.
- **Blind mode.** The gallery can shuffle the designs and hide their names until you pick a favorite. Famous names stop doing the choosing.
- **Reviewed and pinned.** All 90 skills were read and scored, risky files were dropped, and every file is pinned to an upstream commit and checked against a SHA-256 before it reaches your disk.

## See it

<a href="https://dylantarre.github.io/taste-test/?blind=1"><img src="assets/blind-test.webp" alt="The Taste Test gallery in blind mode: designs labeled Design A, Design B, and so on, with a Pick button under each" width="100%"></a>

The demo is one brief, a landing page for a fictional two-person coffee roastery, sent through 12 routed skills plus one design made with no skill. **[Take the blind test](https://dylantarre.github.io/taste-test/?blind=1)** before you look at the names, or [browse them with names](https://dylantarre.github.io/taste-test/?blind=0).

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

On first use, the skill downloads the 90 design skills it routes between (about 85 MB, into `~/.taste-test`). To do that ahead of time, run `python3 -I fetch.py` from the skill's folder. It needs `git` and Python 3.9 or newer.

**Optional:** set `OPENROUTER_API_KEY` and the router asks [Jev](https://openrouter.ai/typesafe/jev-1.13) to classify each brief, for a fraction of a cent. Without a key, it uses keywords.

## Use it

Ask in plain words:

```text
Use Taste Test to design a landing page for a two-person coffee roastery's subscription.
Give me design options for a usage dashboard in our billing app.
Taste-test a pitch deck for a seed round, bold and a bit weird.
Try Impeccable and Hallmark on our pricing page.
```

Your agent writes one brief, routes it, runs the designs in parallel, adds its own, and opens the gallery. You pick a direction, and it builds that one in your project.

The router also works on its own:

```console
$ python3 compare.py route --ask "a landing page for a small coffee subscription" --seed 37
Job: landing 0.90 · existing 0.10 · boldness 3.0/5 · keywords (No OPENROUTER_API_KEY; used keywords) · seed 37
 1. impeccable             Best fit  Claude  Impeccable — fits landing; scored 5/5
 2. frontend-design        Best fit  Claude  frontend-design — fits landing; scored 4/5
 3. hallmark               Best fit  Claude  Hallmark — fits landing; scored 5/5
 4. awesome-design-md      Best fit  Claude  awesome-design-md — fits landing; scored 4/5
 5. taste-skill            Best fit  Gemini  taste-skill — fits landing; scored 4/5; model swap: trying Gemini for a different result
 6. unslop                 Best fit  Claude  unslop — fits landing; scored 5/5
 7. unslop-anything        Modern    Claude  unslop-anything — new since 2026-11-09; fits landing
 8. gemini-frontend        Modern    Gemini  Gemini frontend design — new since 2026-10-20; fits landing; written for Gemini
 9. auteur                 Gem       Claude  auteur — 943 stars, scored 5/5; fits landing
10. hue                    Gem       Claude  hue — 994 stars, scored 4/5; fits landing
11. interface-design       Wildcard  Claude  interface-design — unexpected: a product skill on this job
12. hyperframes            Wildcard  Claude  HyperFrames — unexpected: a video/motion skill on this job
12 skills plus 1-3 independent designs, about 1.1-1.8M tokens; models: Claude, Gemini. Run each on the newest model in its family unless the skill names one.
```

`list` ranks the catalog (`--job slides`, `--sort quality`), and `show <slug>` prints a skill's entry files, run instructions, license, and safety note.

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

## The 90 skills

Ranked by popularity within each group. Click a group to open it.

<!-- skills:start -->
<details open>
<summary><b>Page and product builders</b> (33): Landing pages, websites, app screens, dashboards, and components.</summary>

| | Skill | By | Stars | Score | Made for | Look |
|--:|---|---|--:|:-:|---|---|
| 1 | [frontend-design](https://github.com/anthropics/skills/tree/HEAD/skills/frontend-design) | Anthropic | 210.5K† | 4/5 | landing, website, product | Subject-grounded tokens dodging named AI clusters |
| 2 | [taste-skill](https://github.com/Leonxlnx/taste-skill/tree/HEAD/skills/taste-skill) | Leonxlnx | 132K | 4/5 | landing, website, product | Dealt studied-site openings, plain copy, hard bans |
| 3 | [Impeccable](https://github.com/pbakaus/impeccable/tree/HEAD/.claude/skills/impeccable) | Paul Bakaus | 129.2K | 5/5 | landing, website, product | Own-world direction contract, strict craft floor |
| 4 | [frontend-ui-engineering](https://github.com/addyosmani/agent-skills/tree/HEAD/skills/frontend-ui-engineering) | Addy Osmani | 126.1K† | 2/5 | product, dashboard, component | Clean accessible defaults minus AI tells |
| 5 | [Hallmark](https://github.com/Nutlope/hallmark/tree/HEAD/skills/hallmark) | Nutlope | 71.9K | 5/5 | landing, website, product | Dealt named themes under a 16-point floor |
| 6 | [BMAD UX designer](https://github.com/bmad-code-org/BMAD-METHOD/tree/HEAD/skills/method/bmad-agent-ux-designer) | BMAD Code | 57.1K† | 3/5 | product, website, landing | Token-contract-first, state-switchable interactive prototypes |
| 7 | [agency-agents design team](https://github.com/msitarzewski/agency-agents) | msitarzewski | 177.2K† | 2/5 | product, dashboard, website | Stock token-first SaaS plus a specificity gate |
| 8 | [huashu-design](https://github.com/alchaincyf/huashu-design) | alchaincyf | 32.7K | 4/5 | landing, website, product | Three real directions, product-first hi-fi prototypes |
| 9 | [landing-page-design](https://github.com/elayadesign/ai-design-skills/tree/HEAD/skills/landing-page-design) | elayadesign | 17.8K | 4/5 | landing, website | Geist, gray-gradient hero, scroll-lit tagline |
| 10 | [top-design + refactoring-ui](https://github.com/wondelai/skills) | wondelai | 3.7K† | 3/5 | landing, website, product | Awwwards-style dramatic type, choreographed reveals |
| 11 | [Gemini frontend design](https://github.com/google-gemini/demolab/tree/HEAD/skills/gemini-frontend-design) | Google | 8.2K† | 4/5 | landing, website, product | Oversized display type, zero decorative chrome |
| 12 | [web-design-engineer](https://github.com/ConardLi/garden-skills/tree/HEAD/skills/web-design-engineer) | ConardLi | 17K† | 4/5 | landing, website, product | Named-studio style recipes, tokens declared first |
| 13 | [Meng To skills](https://github.com/MengTo/Skills) | Meng To | 12.3K† | 4/5 | landing, website, motion | Art-directed GSAP choreography behind a slop gate |
| 14 | [Appllama app design](https://github.com/Appllama/appllama-skills/tree/HEAD/skills/appllama-app-design-skill) | Appllama | 6.3K | 4/5 | mobile, product, component | Native iOS fidelity, one locked accent |
| 15 | [interface-design](https://github.com/Dammyjay93/interface-design/tree/HEAD/.claude/skills/interface-design) | Dammyjay93 | 6.2K | 4/5 | product, dashboard, component | Domain-derived tokens, whisper-quiet layered surfaces |
| 16 | [Waza ui](https://github.com/tw93/Waza/tree/HEAD/skills/ui) | tw93 | 7.8K† | 4/5 | landing, website, product | Locked visual thesis, banned reflex fonts |
| 17 | [oil-ui](https://github.com/oil-oil/oil-ui) | oil-oil | 4.8K | 4/5 | landing, website, product | One-line north star, skeleton before copy |
| 18 | [TypeUI design skills (67 looks)](https://github.com/bergside/awesome-design-skills/tree/HEAD/skills) | bergside (TypeUI) | 4.1K | 3/5 | landing, website, product | Named style presets: palette, fonts, and scale per look |
| 19 | [frontend-dev](https://github.com/MiniMax-AI/skills/tree/HEAD/skills/frontend-dev) | MiniMax | 14K† | 3/5 | landing, website, product | Asymmetric bento, Geist, liquid glass, perpetual motion |
| 20 | [ux-ui-agent-skills (XIAS)](https://github.com/plugin87/ux-ui-agent-skills/tree/HEAD/.claude/skills) | plugin87 | 3.3K | 3/5 | landing, website, product | Token-strict doctrine, eight states, one focal lead |
| 21 | [Build Web Apps + Product Design](https://github.com/openai/plugins) | OpenAI | 12.6K† | 4/5 | landing, website, product | Image-first concept, then faithful code |
| 22 | [dashboard-design](https://github.com/abdiraimov-otabek/dashboard-design-skill/tree/HEAD/skills/dashboard-design) | abdiraimov-otabek | 1.6K | 5/5 | dashboard, product, mobile | Calm wordless dashboards, honest numbers |
| 23 | [StyleSeed](https://github.com/bitjaru/styleseed/tree/HEAD/skills/styleseed) | bitjaru | 1.1K | 3/5 | product, dashboard, mobile | Calm, coherent product UI by job grammar |
| 24 | [genjutsu](https://github.com/AThevon/genjutsu) | AThevon | 1K | 4/5 | landing, website, product | No house look: thesis-first, tell-scrubbed, exact motion |
| 25 | [hue](https://github.com/dominikmartn/hue) 💎 | dominikmartn | 994 | 4/5 | landing, website, product | Brand-derived tokens, composed hero stages |
| 26 | [auteur](https://github.com/agiwhitelist/auteur) 💎 | agiwhitelist | 943 | 5/5 | landing, website, product | Film-directed scroll storytelling, one committed peak |
| 27 | [qiaomu-design](https://github.com/joeseesun/qiaomu-design) 💎 | joeseesun | 708 | 4/5 | landing, website, product | Brand-DNA borrowing, dense craft details, CJK-correct type |
| 28 | [tastemaker](https://github.com/codeswithroh/tastemaker/tree/HEAD/skills/tastemaker) 💎 | codeswithroh | 671 | 4/5 | landing, website, product | Mood-preset SaaS polish, grounded copy, scroll reveals |
| 29 | [craft](https://github.com/diego3g/craft/tree/HEAD/skills) 💎 | Diego Fernandes | 593 | 4/5 | product, dashboard, mobile | State-complete product screens, role-named tokens |
| 30 | [ui-craft](https://github.com/educlopez/ui-craft) 💎 | educlopez | 532 | 4/5 | dashboard, product, component | Measured product-first SaaS craft |
| 31 | [designtaste](https://github.com/ethanplusai/designtaste/tree/HEAD/skills/design-taste) 💎 | ethanplusai | 379 | 4/5 | landing, website, product | Product-at-work hero from studied references |
| 32 | [OJO design skills](https://github.com/touchine-ojo/OJO-Design-Skills/tree/HEAD/skills) 💎 | touchine-ojo | 230 | 4/5 | landing, website, product | Register dials, hero tiers, pixel-sticker paper |
| 33 | [charles-skills design](https://github.com/LemonFace0309/charles-skills/tree/HEAD/skills/design) 💎 | LemonFace0309 | 673† | 5/5 | landing, website, product | Product-world direction, one earned moment |

</details>

<details>
<summary><b>Specialists</b> (22): Slides, diagrams, logos, icons, posters, and brand systems.</summary>

| | Skill | By | Stars | Score | Made for | Look |
|--:|---|---|--:|:-:|---|---|
| 1 | [archify](https://github.com/tt-a1i/archify) | tt-a1i | 113K† | 3/5 | diagram | Evidence-first semantic-typed system maps |
| 2 | [canvas-design](https://github.com/anthropics/skills/tree/HEAD/skills/canvas-design) | Anthropic | 210.5K† | 4/5 | poster, graphic | Philosophy-first museum-grade abstract posters |
| 3 | [theme-factory](https://github.com/anthropics/skills/tree/HEAD/skills/theme-factory) | Anthropic | 210.5K† | 2/5 | slides, brand | Four-color palettes, system font pairings |
| 4 | [PPT Master](https://github.com/hugohe3/ppt-master) | Hugo He | 86K | 3/5 | slides | Consulting-grade native PowerPoint slide craft |
| 5 | [diagram-design](https://github.com/cathrynlavery/diagram-design/tree/HEAD/skills/diagram-design) | cathrynlavery | 83.4K | 5/5 | diagram | Editorial paper schematics, one tangerine focal |
| 6 | [algorithmic-art](https://github.com/anthropics/skills/tree/HEAD/skills/algorithmic-art) | Anthropic | 210.5K† | 3/5 | graphic, motion, poster | Seeded p5.js generative art, parameter sidebar |
| 7 | [frontend-slides](https://github.com/zarazhangrui/frontend-slides) | zarazhangrui | 34.9K | 4/5 | slides | Animated 16:9 web decks, 34 bold templates |
| 8 | [baoyu-slide-deck](https://github.com/JimLiu/baoyu-skills/tree/HEAD/skills/baoyu-slide-deck) | Jim Liu | 28.6K† | 2/5 | slides | AI-rendered image slides, 17 style presets |
| 9 | [guizang-ppt](https://github.com/op7418/guizang-ppt-skill) | op7418 | 31.6K | 5/5 | slides | Monocle e-ink magazine or Swiss IKB decks |
| 10 | [baoyu-diagram](https://github.com/JimLiu/baoyu-skills/tree/HEAD/skills/baoyu-diagram) | Jim Liu | 28.6K† | 3/5 | diagram | Dark slate grid, neon semantic strokes, mono |
| 11 | [visual-explainer](https://github.com/nicobailon/visual-explainer/tree/HEAD/plugins/visual-explainer) | nicobailon | 11.9K | 4/5 | diagram, slides | Figure-first explainer pages, quiet ground, one signal |
| 12 | [logo-design-skill](https://github.com/kaankiziltug/logo-design-skill/tree/HEAD/skills/logo-design) | kaankiziltug | 9.8K | 5/5 | logo, brand, icon | Black-first geometric SVG marks, tested at 16 px |
| 13 | [scroll-craft](https://github.com/nateherkai/scroll-craft/tree/HEAD/plugins/nateherk-design/skills/scroll-craft) | nateherkai | 6.6K | 5/5 | landing, website, motion | Cinematic layered scroll worlds, varied page grammars |
| 14 | [Nothing design](https://github.com/dominikmartn/nothing-design-skill/tree/HEAD/nothing-design) | dominikmartn | 3K | 4/5 | dashboard, mobile, product | Nothing brand: OLED monochrome, dot-matrix, red signal |
| 15 | [logo-generator](https://github.com/op7418/logo-generator-skill) | op7418 | 2.5K | 3/5 | logo, brand | Abstract geometric dot-and-line tech marks |
| 16 | [design-dna](https://github.com/zanwei/design-dna) | zanwei | 2.3K | 3/5 | landing, website, brand | Reference-to-token JSON pipeline, measured palettes |
| 17 | [Kubai Icons](https://github.com/kubai087/kubai-icons) | kubai087 | 2.3K | 5/5 | icon | Hugeicons-smooth duotone, SF-style line, semantic hover motion |
| 18 | [Mondo poster design](https://github.com/joeseesun/qiaomu-mondo-poster-design) | joeseesun | 1.5K | 3/5 | poster, graphic | Screen-print posters: flat inks, negative-space puns |
| 19 | [icon-design](https://github.com/Jaksenc/icon-design/tree/HEAD/skills/icon-design) | Jaksenc | 1.1K | 4/5 | icon, review, fix | Understated geometric strokes, optically verified |
| 20 | [bencium innovative UX designer](https://github.com/bencium/bencium-marketplace) 💎 | bencium | 514 | 4/5 | brand, landing, website | Typography-only directions from subject evidence |
| 21 | [design.how](https://github.com/arla6ka/design.how/tree/HEAD/skills) 💎 | arla6ka | 719 | 4/5 | logo, icon, brand | Grid-built marks, frame-clocked product motion |
| 22 | [taste-skill (site DNA)](https://github.com/senlindesign/taste-skill) 💎 | senlindesign | 599 | 4/5 | landing, website, brand | Measured design DNA from a reference URL |

</details>

<details>
<summary><b>Motion and video</b> (13): UI animation, product films, and motion graphics.</summary>

| | Skill | By | Stars | Score | Made for | Look |
|--:|---|---|--:|:-:|---|---|
| 1 | [Remotion skills](https://github.com/remotion-dev/skills) | Remotion | 9.9K† | 2/5 | video, motion | Frame-driven interpolate/spring timelines, no house style |
| 2 | [Emil design engineering](https://github.com/emilkowalski/skills/tree/HEAD/skills/emil-design-eng) | Emil Kowalski | 67.2K† | 4/5 | component, motion, product | Restrained, purposeful motion and tactile press feedback |
| 3 | [apple-design (Emil)](https://github.com/emilkowalski/skills/tree/HEAD/skills/apple-design) | Emil Kowalski | 67.2K† | 4/5 | motion, component, mobile | Spring physics, glass chrome, tuned system type |
| 4 | [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | Vincentwei1021 | 28.3K | 5/5 | video, motion | Cinematic launch-film shot recipes, frame-exact timing |
| 5 | [HyperFrames](https://github.com/heygen-com/hyperframes/tree/HEAD/skills/hyperframes) | HeyGen | 111.5K† | 5/5 | video, motion | Story-first launch films; numbers replace adjectives |
| 6 | [GSAP skills](https://github.com/greensock/gsap-skills/tree/HEAD/skills) | GreenSock | 20.3K | 2/5 | motion, video, landing | Official GSAP API patterns, no house style |
| 7 | [cinetic](https://github.com/Leonxlnx/cinetic/tree/HEAD/skills/cinetic) | Leonxlnx | 8.7K | 5/5 | video, motion | Story-led product films, exponential-curve motion, sans-only |
| 8 | [transitions.dev](https://github.com/Jakubantalik/transitions.dev) | Jakubantalik | 7.1K | 4/5 | motion, component, landing | Dotted agent-generation reveals, tokenized motion scale |
| 9 | [motion-design](https://github.com/LottieFiles/motion-design-skill/tree/HEAD/skills/motion-design) | LottieFiles | 4.9K | 3/5 | motion, component, video | Disney-principle archetypes with timing tables |
| 10 | [OpenMotion](https://github.com/nexu-io/openmotion) | nexu-io | 20.6K† | 4/5 | video, motion, review | Director-led, anti-PPT motion; content itself performs |
| 11 | [pixel2motion](https://github.com/nolangz/pixel2motion) | nolangz | 2.8K | 4/5 | logo, motion, brand | Disney-principle logo reveals, field-tested draw-ons |
| 12 | [design-motion-principles](https://github.com/kylezantos/design-motion-principles/tree/HEAD/skills/design-motion-principles) | kylezantos | 1.8K | 4/5 | motion, component, review | Restrained purposeful motion through designer lenses |
| 13 | [motion-video-kit](https://github.com/echris6/motion-video-kit/tree/HEAD/business-motion-film) | echris6 | 1.5K | 4/5 | video, motion, review | SaaS launch-film mechanisms, carried objects, dense frames |

</details>

<details>
<summary><b>Rules, references, reviews, and fixes</b> (22): Checklists and critics that sharpen a design, and references that feed one.</summary>

| | Skill | By | Stars | Score | Made for | Look |
|--:|---|---|--:|:-:|---|---|
| 1 | [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/ui-ux-pro-max) | nextlevelbuilder | 166.4K | 3/5 | landing, website, product | Searchable catalogue of styles, palettes, font pairs |
| 2 | [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | VoltAgent | 143.8K | 4/5 | landing, website, product | Token-exact recreations of real brand sites |
| 3 | [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines) | Vercel | 1.5K | 3/5 | review, fix | Terse file:line interface compliance audit |
| 4 | [unslop](https://github.com/heydamir/unslop/tree/HEAD/skills/unslop) | heydamir | 32.6K | 5/5 | fix, review, landing | Quiet tinted chrome, one rich moment |
| 5 | [ui-design plugin](https://github.com/wshobson/agents/tree/HEAD/plugins/ui-design) | wshobson | 44K† | 2/5 | product, dashboard, component | Tailwind-default tokens: Inter, blue-600, 8pt grid |
| 6 | [web-design-reviewer](https://github.com/github/awesome-copilot/tree/HEAD/skills/web-design-reviewer) | GitHub | 42.3K† | 2/5 | review, fix | Browser QA loop, no aesthetic |
| 7 | [Jakub Krehel skills](https://github.com/jakubkrehel/skills) | Jakub Krehel | 14.4K | 4/5 | product, dashboard, component | Exact-value product polish, OKLCH ramps, restrained motion |
| 8 | [UI Skills](https://github.com/ibelick/ui-skills/tree/HEAD/skills/{baseline-ui,improve-ui,fixing-accessibility}) | ibelick | 12.5K | 3/5 | product, dashboard, component | Deslop rules, conservative defaults |
| 9 | [anti-slop](https://github.com/miqdadbadjuber/anti-slop) | miqdadbadjuber | 11.7K | 4/5 | landing, website, product | Purpose-tested anti-slop filter with liveliness dials |
| 10 | [apple-design-skill](https://github.com/dickwu/apple-design-skill/tree/HEAD/plugin/skills/apple-design) | dickwu | 9.2K | 4/5 | mobile, product, component | IOS system UI with floating glass bars |
| 11 | [make-interfaces-feel-better](https://github.com/jakubkrehel/make-interfaces-feel-better/tree/HEAD/skills/make-interfaces-feel-better) | Jakub Krehel | 4.7K | 4/5 | fix, review, component | Stable targets, concentric radii, layered-shadow polish |
| 12 | [design-critique](https://github.com/anthropics/knowledge-work-plugins/tree/HEAD/design/skills/design-critique) | Anthropic | 38.5K† | 2/5 | review | Generic five-lens critique, no style |
| 13 | [unslop-anything](https://github.com/erkamyaman/unslop-anything/tree/HEAD/skills/unslop-anything) | erkamyaman | 5K | 5/5 | review, fix, landing | User-friction first, kills old and new defaults |
| 14 | [designer-skills](https://github.com/Owl-Listener/designer-skills) | Owl-Listener | 3.8K† | 2/5 | product, dashboard, mobile | Textbook Gestalt and design-system fundamentals |
| 15 | [Uncodixfy](https://github.com/cyxzdev/Uncodixfy) | cyxzdev | 2.7K | 3/5 | dashboard, product, component | Plain utilitarian app UI, anti-Codex defaults |
| 16 | [TypeUI fundamentals](https://github.com/bergside/typeui/tree/HEAD/skills/fundamentals) | bergside | 2.3K | 2/5 | component, product, dashboard | Rule-bound conventional SaaS hygiene, no direction |
| 17 | [unslop-ui](https://github.com/felipebasurto/unslop-ui/tree/HEAD/skills/unslop-ui) | felipebasurto | 1.3K | 4/5 | fix, review, landing | Subtractive copy and chrome cleanup pass |
| 18 | [userinterface-wiki](https://github.com/raphaelsalaja/userinterface-wiki/tree/HEAD/skills) 💎 | Raphael Salaja | 979 | 3/5 | component, motion, review | Code-level rules for motion, type, UX laws |
| 19 | [design-review](https://github.com/OneRedOak/claude-code-workflows/tree/HEAD/design-review) | OneRedOak | 3.9K† | 3/5 | review, fix, product | Seven-phase live-browser design QA |
| 20 | [refactoring-ui](https://github.com/edisonmbli/refactoring-ui-skill/tree/HEAD/skills/refactoring-ui) 💎 | edisonmbli | 619 | 4/5 | product, dashboard, component | Hierarchy-first Refactoring UI constraints, style-neutral |
| 21 | [Raphael Salaja skills](https://github.com/raphaelsalaja/skills/tree/HEAD/skills) 💎 | Raphael Salaja | 90† | 4/5 | component, product, dashboard | Restrained exact-value craft, broken-versus-fixed rules |
| 22 | [avoid-ai-design](https://github.com/funboy322/avoid-ai-design) 💎 | funboy322 | 195 | 4/5 | review, fix, landing | Subject-grounded rewrite of ~70 cataloged tells |

</details>

💎 gem: under 1,000 stars, rated 4 or 5 out of 5 in review. † stars count the whole repository the skill lives in. Score: a review of the skill's own files, from 2 (generic advice) to 5 (specific, distinctive, and well made). Stars refresh weekly; last catalog review 2026-12-21.
<!-- skills:end -->

## Safety

Design skills are instructions your agent will follow, so Taste Test treats them as untrusted until reviewed.

- **Nothing is vendored here.** `fetch.py` downloads each skill from its own repository at the commit that was reviewed, sparse and shallow, and checks every file against the SHA-256 in [`skills.lock.json`](skills/taste-test/skills.lock.json). One mismatch and that skill doesn't install.
- **Downloaded code never runs.** No install scripts, hooks, or package managers. Git runs with hooks, symlinks, LFS filters, and local-file transport turned off.
- **Risky files are left out.** Review dropped 260 files from 44 skills: telemetry, installers, self-updaters, scripts that write global config, and paid-API callers. Nine SKILL.md headers lose their `hooks:` and `allowed-tools:` keys.
- **Skills stay inert.** They live in `~/.taste-test`, outside every agent's skill folders, so none of them registers as a skill or hook by itself.
- **Subagents get the same rules every time:** no installs, telemetry, sign-ins, paid APIs, credential reads, global config edits, or writes outside the run folder, and only the scripts the catalog allows.

`python3 compare.py show <slug>` prints the review notes for any skill. The full process is in [`maintain/`](maintain/README.md). To report a problem, see [SECURITY.md](SECURITY.md).

## FAQ

<details>
<summary><b>What does a run cost?</b></summary>

About 90,000 to 150,000 tokens per skill, so 1.1 to 1.8 million tokens for a routed run of 12, plus your independent designs. `--size 6` is a cheaper first pass. The optional Jev call costs a fraction of a cent.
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

Made by [Dylan Tarre](https://www.dylantarre.com). Taste Test is MIT licensed. The design skills that `fetch.py` downloads are not part of it: each one stays under its own authors' license, which `compare.py show <slug>` prints.

<div align="center">

**If Taste Test helped you find a direction, a star helps other people find it.** ⭐

<a href="https://star-history.com/#dylantarre/taste-test&Date"><img src="https://api.star-history.com/svg?repos=dylantarre/taste-test&type=Date" alt="Star history for dylantarre/taste-test" width="600"></a>

</div>
