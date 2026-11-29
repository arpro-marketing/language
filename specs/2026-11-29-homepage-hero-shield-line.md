# Homepage hero: shield + exclusivity line (2026-11-29)

Requested in the thread: "lets add the shield+ sentence to the homepage hero under the google review line".

Page: homepage, page id 2762 (https://andrewryanmarketing.com/). One edit, two parts. Nothing else on the page changes.

## 0. Backup first
Save the current raw content of page 2762 and its current revision id to
`ARM Local\homepage-shield-2026-11-29\before-2762.json`, and write the revision id into
`ARM Local\homepage-shield-2026-11-29\ROLLBACK.md`.

## 1. HTML: insert directly after the rating link
NOW (must occur exactly once in the raw content; stop if it doesn't):

```html
<span class="hp-stars">★★★★★</span> 5.0 on Google · 8 reviews</a>
```

NEW (the same line, followed by the new paragraph):

```html
<span class="hp-stars">★★★★★</span> 5.0 on Google · 8 reviews</a>
    <p class="hp-excl"><span class="hp-nw"><svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#EF662F" d="M12 2 4 5v6c0 5.2 3.4 9.6 8 11 4.6-1.4 8-5.8 8-11V5l-8-3z"/></svg>One</span> company per trade, per market. In&nbsp;writing.</p>
```

Pre-check: `hp-excl` must appear 0 times before the save (skip if already present).

## 2. CSS: add to the homepage's own hero style block (same block that holds `.hp-rating`)

```css
.hp-hero .hp-excl{margin:8px 0 0;font-size:13px;font-weight:700;color:rgba(255,255,255,.55);text-wrap:balance}
.hp-hero .hp-excl .hp-nw{white-space:nowrap}
.hp-hero .hp-excl svg{display:inline-block;width:14px;height:14px;vertical-align:-2px;margin-right:6px}
```

Styling matches the W&D hub line (same shield path, bold, same colour as the rating line, 8px under it), sized to the homepage rating line (13px).

## 3. After the save (logged out, cache-busted)
- `hp-excl` appears exactly once; the rating line, "Not ready to talk?" line and hero button are unchanged.
- Hero order in section 1: button → "Not ready to talk?" link → rating → shield line. Only one hero.
- No sideways scroll at 1440, 390, 375, 360.
- Screenshots of the first two screens at 1440x900 and 390x844, plus first screen at 375x635 and 360x640 with the "Message Andrew" bar showing; confirm the bar does not cover the shield line or the hero button on the first screen.
- Purge the page cache.
- Rollback: restore the backed-up revision.
