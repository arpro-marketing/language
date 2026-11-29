# Hero endings, batches 2 and 3 (2026-11-29)

Same request as batch 1 ("all the heros on the site share similar structure with the CTA button, the alternate CTA, the reviews under it and the shield+sentence under that"). Batch 1 spec: specs/2026-11-29-hero-shield-batch1.md.

These pages have a hero button (and mostly the "Not ready to talk?" line) but no rating line and no shield line. Their markup differs page to page, so the insert is one self-contained block with inline styles (no page CSS needed), placed as a block-level sibling AFTER the element named in "Insert after" (never inside a flex row of buttons). Keep every existing line; nothing is removed or reworded.

## 0. Backup first
Same as batch 1, into `ARM Local\hero-shield-2026-11-29\batch2\` and `...\batch3\`, revision ids appended to ROLLBACK.md. Bricks pages: save the element JSON; add the block as one Code/HTML element (or rich text) directly after the named element, same parent.

## 1. The block
Colour C = the computed text colour of the page's own "Not ready to talk?" line (or of the line named in "Insert after" when the page has none). Dark heroes are about #c4c7cf, light heroes about #666. Size 14px (13px if that line is 13px or smaller).

    <div class="arm-hero-proof" style="margin:14px 0 0">
      [VIDEO LINE, only where the table says "add video line"]
      <a href="https://www.google.com/maps?cid=5316129390931803308" target="_blank" rel="noopener" style="display:inline-block;color:C;font-size:14px;text-decoration:none"><span style="color:#EF662F;letter-spacing:1px;margin-right:4px">★★★★★</span> 5.0 on Google · 8 reviews</a>
      <p style="margin:8px 0 0;color:C;font-size:14px;font-weight:700;text-wrap:balance"><span style="white-space:nowrap">[SHIELD SVG]One</span> [rest of SENTENCE]</p>
    </div>

[SHIELD SVG] = the svg in the W&D hub's `p.excl` (page 7107), with inline style "display:inline-block;width:14px;height:14px;vertical-align:-2px;margin-right:6px".
[VIDEO LINE] = a p with margin 0 0 14px, colour C, 14px: "Not ready to talk? " + a link to /video-review/?from=<slug> reading "Get my gaps on video →", link coloured #EF662F, weight 700, no underline. (Same words and target as every other page.) WPCode 14100 must not add a second one: check after save that the hero has exactly one "Not ready to talk?".
Where the table says "shield only", insert only the shield paragraph directly after the existing rating line (no wrapper, no second rating).

Pre-check on every page: "In writing." absent from the hero; "5.0 on Google" absent from the hero (except shield-only pages). Skip the page if already present.

## 2. Batch 2 (14 pages)

| Page | ID | Hero | Insert after | Notes | SENTENCE |
|---|---|---|---|---|---|
| /services/ | 2349 | dark | the line "Prefer email, phone, or text? Contact Andrew →" | | One company per trade, per market. In&nbsp;writing. |
| /services/crm-email-and-automation/ | 12286 | dark | "Not ready to talk? Get my gaps on video →" | | same |
| /services/generative-engine-optimization/ | 12084 | light | "Not ready to talk? Get my gaps on video →" | | same |
| /services/lead-to-booked-job/ | 12109 | light | "Already decided? Talk to Andrew directly →" | | same |
| /services/lead-to-booked-job/estimate-follow-up/ | 12152 | dark | "Already decided? Talk to Andrew →" (before the 11,564 stats row) | add video line, from=estimate-follow-up | same |
| /services/lead-generation/ | 12327 | light | "Not ready to talk? Get my gaps on video →" (before "Built for home-service & contractor businesses") | | same |
| /services/ppc-for-contractors/ | 5642 | light | the rating line "5.0 on Google · 8 reviews" | shield only | same |
| /services/reputation-management-for-contractors/ | 8421 | light | the rating line "5.0 on Google · 8 reviews" | shield only | same |
| /services/hvac-marketing/ai-visibility/ | 13720 | dark | the "See the findings" button's container | add video line, from=hvac-ai-visibility | One HVAC company per market. In&nbsp;writing. |
| /services/hvac-marketing/call-handling/ | 13733 | dark | "Not ready to talk? Get my gaps on video →" | | One HVAC company per market. In&nbsp;writing. |
| /services/hvac-marketing/ppc/ | 13726 | dark | "Not ready to talk? Get my gaps on video →" | | One HVAC company per market. In&nbsp;writing. |
| /services/hvac-marketing/seo/ | 13745 | dark | "Not ready to talk? Get my gaps on video →" | | One HVAC company per market. In&nbsp;writing. |
| /contractor-growth-stages/ | 12406 | light | "Not ready to talk? Get my gaps on video →" | | One company per trade, per market. In&nbsp;writing. |
| /case-studies/ | 5101 | dark | the button row ("Get my gaps on video" + "Scan your business ↓"), before the 72 hrs / +36% / $50K stats | its main button is already the video offer: no video line | One company per trade, per market. In&nbsp;writing. |

HVAC spokes: WPCode 13785 (Message Andrew bar wait) watches the hero; re-check at 390x664 that the bar still waits and does not cover the button.

## 3. Batch 3 (7 pages)

| Page | ID | Hero | Insert after | Notes |
|---|---|---|---|---|
| /sales-and-marketing-consulting-for-contractors/ | 12231 | light | "Not ready to talk? Get my gaps on video →" | |
| /agency-consultant-or-fractional-cmo-contractor/ | 12228 | light | "Not ready to talk? Get my gaps on video →" | |
| /contractor-marketing-budget/ | 12219 | light | "Not ready to talk? Get my gaps on video →" | |
| /cost-per-booked-job/ | 12218 | dark | "Not ready to talk? Get my gaps on video →" | |
| /is-your-problem-sales-or-marketing/ | 12198 | light | "Not ready to talk? Get my gaps on video →" | |
| /why-arent-my-leads-converting/ | 12213 | light | "Not ready to talk? Get my gaps on video →" | |
| /industries/ | (look up) | dark | the button row ("View Industries" + "Talk to Andrew") | add video line, from=industries |

SENTENCE for all of batch 3: One company per trade, per market. In&nbsp;writing.

## 4. Checks after each page (logged out, cache-busted), before the next page
- Exactly one hero section; hero ends: button(s) -> existing lines -> "Not ready to talk?" (exactly one) -> rating -> shield line.
- Screenshots of the first two screens at 1440x900 and 390x844; no sideways scroll at 1440/390/360; the new lines' colour readable on the hero background.
- Purge the page cache. If any check fails: restore the backed-up revision and stop.
