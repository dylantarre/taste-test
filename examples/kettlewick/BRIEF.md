# Design brief: Kettlewick Coffee subscription landing page

Run folder: <RUN_DIR>

This is a public demo for an open-source design tool. Twelve design skills and one independent designer each make this same page, and the results are shown side by side. Make the version your method believes in. It should look like your method made it, not like an average landing page.

## Shared target

**What:** a single landing page for Kettlewick Coffee, a fictional two-person roastery. The page sells its coffee subscription.

**Audience:** people who already drink good coffee at home, own a grinder, and are tired of supermarket beans. They respond to craft, freshness, and honesty, not hype.

**Main task:** start a subscription. The secondary task is looking at this week's coffees.

**Open choices:** everything visual (type, color, layout, illustration, motion) is open. There is no existing brand, logo, or design system. You may draw a wordmark.

## Content (use this copy; you may cut words, but don't invent new claims)

- Brand: **Kettlewick Coffee**. Roasting since 2019. Two people, one 12-kilo roaster.
- Eyebrow: Small-batch coffee subscription
- Headline: **Roasted Tuesday. In your cup by Friday.**
- Subhead: We're a two-person roastery. We roast about 40 pounds a week, ship it the next morning, and send you whatever we're most excited about.
- Primary button: Start a subscription
- Secondary link: See this week's coffees

**This week's coffees** (three):
1. Huila, Colombia. Washed. Notes: red apple, panela, cocoa. Medium roast.
2. Guji, Ethiopia. Natural. Notes: blueberry, jasmine, lemon curd. Light roast.
3. Kettle Blend. Brazil and Guatemala. Notes: hazelnut, milk chocolate, toffee. Medium-dark roast.

**How it works** (three steps):
1. Pick your rhythm: every 2 weeks or every 4 weeks.
2. We roast on Tuesday and ship Wednesday morning.
3. Brew within three weeks. Every bag has its roast date on the front.

**Plans** (with a working toggle between "Every 2 weeks" and "Every 4 weeks"; prices stay the same per delivery):
- One bag: $19 per delivery
- Two bags: $36 per delivery (most popular)
- Shipping is free. Skip, pause, or cancel anytime.

**Quote:** "The only subscription I've never paused." — Maya R., subscriber since 2022

**Footer:** Kettlewick Coffee · Roasting since 2019 · Instagram · Newsletter (email field and a Subscribe button) · Wholesale

## Sizes and states

- Desktop at 1440 × 900 and mobile at 390 × 844. Both must work.
- **The first 1440 × 900 viewport is the thumbnail** people will judge this design by. It should carry the brand idea, the headline, and the primary button. Everything in it must be visible on load, with no scrolling, clicking, or waiting: screenshots are taken in a headless browser about two seconds after load. Entrance animations must finish within 0.6 seconds or not hide content at all.
- States to include: the plan toggle (both positions working), hover and focus-visible styles on buttons and links, and the newsletter field's focus state.

## Rules for every option

- One standalone file: `out/<your slug>.html`. Inline CSS and JS. Google Fonts are allowed, and so is a CDN animation library if your method calls for one. No other network requests: no hotlinked or stock photos, no image APIs, no generated images. Draw anything visual with type, CSS, or inline SVG.
- Put a short note at the very top of the file as an HTML comment: `<!-- NOTE: what this option prioritizes and why, in 2 to 4 sentences; anything from the method you skipped and why -->`.
- Write only inside the run folder's `out/` directory.
