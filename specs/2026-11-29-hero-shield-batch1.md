# Hero endings, batch 1: add the shield line under the rating (2026-11-29)

Requested in the thread: "i want to make sure alll the heros on the site share similar structure with the CTA button, the alternate CTA, the reviews under it and the shield+sentence under that ... please begin (use the homepage structure for reference)".

Batch 1 = the 11 pages whose hero already ends button -> "Not ready to talk?" line -> rating line, and only lacks the shield line. One insertion per page plus three CSS rules. Nothing else on any page changes. Pattern = the live W&D hub line (page 7107, class `excl`).

## 0. Backup first (every page, before any edit)
Save raw content + current revision id of each page to `ARM Local\hero-shield-2026-11-29\batch1\before-<id>.json` and list every revision id in `ARM Local\hero-shield-2026-11-29\ROLLBACK.md`. For Bricks-stored pages save the Bricks element JSON too.

## 1. Pages, CSS prefix and sentence

| Page | ID | Prefix | Sentence (after the shield) |
|---|---|---|---|
| /services/roofing-marketing/ | 6525 | .rf | One roofing company per market. In&nbsp;writing. |
| /services/remodeling-contractor-marketing/ | 7071 | .rm | One remodeling company per market. In&nbsp;writing. |
| /services/fencing-company-marketing/ | 7150 | .fh | One fence company per market. In&nbsp;writing. |
| /services/flooring-company-marketing/ | 7131 | .fl | One flooring company per market. In&nbsp;writing. |
| /services/hvac-marketing/ | 6515 | .hv | One HVAC company per market. In&nbsp;writing. |
| /services/marketing-for-electricians/ | 6597 | .el | One electrical contractor per market. In&nbsp;writing. |
| /services/seo-for-contractors/ | 13996 | .rf | One company per trade, per market. In&nbsp;writing. |
| /services/seo-bristol-tn/ | 11771 | .rf | One company per trade, per market. In&nbsp;writing. |
| /services/seo-johnson-city-tn/ | 5398 | .rf | One company per trade, per market. In&nbsp;writing. |
| /services/seo-kingsport-tn/ | 11788 | .rf | One company per trade, per market. In&nbsp;writing. |
| /about/ | 11236 | .a4 | One company per trade, per market. In&nbsp;writing. |

Trade wording follows the live W&D hub ("One window & door company per market. In writing.") and the remodeling lead-generation spoke ("One remodeling company per market. In writing."). Non-trade pages use the homepage sentence.

## 2. HTML (hub + SEO pages: the 10 pages with an `a.rating` in the hero)
NOW: the hero's rating link, which ends with `8 reviews</a>` (the six hubs write the stars and middle dot as characters; the four SEO pages write them as `&#9733;` and `&middot;`). It must occur exactly once in the raw content; stop on that page if not.
Pre-check: the string `class="excl"` must occur 0 times on the page; skip the page if it is already there.
NEW: directly after that closing anchor, on its own line:

    <p class="excl"><span class="nw1">[SHIELD SVG]One</span> [rest of the sentence from the table]</p>

[SHIELD SVG] = exactly the svg element inside the W&D hub's `p.excl` (class `sh`, 14x14, viewBox 0 0 24 24, aria-hidden true, focusable false, one path filled #EF662F, d = "M12 2 4 5v6c0 5.2 3.4 9.6 8 11 4.6-1.4 8-5.8 8-11V5l-8-3z"). Copy it from page 7107.
Example for roofing: the paragraph text reads "One roofing company per market. In writing." with the first word "One" wrapped with the shield so they never split.

About (11236) has no `a.rating`; its rating is the div with class `rate` ("5.0 on Google · 8 reviews", inside the hero). Insert the same paragraph directly after that div's closing tag, before the Gregg Murray quote block (`div.hq`).

## 3. CSS (add to each page's own style block, next to its `.hero .rating` rule; About next to `.a4 .rate`)
Hubs + SEO pages (replace PFX with the prefix from the table):

    PFX .hero .excl{margin:8px 0 0;color:#c4c7cf;font-size:14px;font-weight:700;text-wrap:balance}
    PFX .hero .excl .nw1{white-space:nowrap}
    PFX .hero .excl svg.sh{display:inline-block;width:14px;height:14px;vertical-align:-2px;margin-right:6px;flex-shrink:0}

About (its rating line is 15px #ccc with 30px above):

    .a4 .excl{margin:8px 0 0;color:#ccc;font-size:14px;font-weight:700;text-wrap:balance}
    .a4 .excl .nw1{white-space:nowrap}
    .a4 .excl svg.sh{display:inline-block;width:14px;height:14px;vertical-align:-2px;margin-right:6px}

These are copies of the live W&D hub rules (`.wd .hero .excl ...`).

## 4. After each page's save (logged out, cache-busted), before the next page
- `class="excl"` appears exactly once; button, "Not ready to talk?" line and rating line unchanged; only one hero section.
- Hero order in section 1: button -> "Not ready to talk?" -> rating -> shield line.
- Screenshots of the first two screens at 1440x900 and 390x844. No sideways scroll at 1440/390/360.
- Purge the page cache.
- If any check fails: restore that page's backed-up revision and stop the batch.
