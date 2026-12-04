# HealthyBiteHub — Final Site (approved by owner on 2026-12-04)

- `site/` = the complete Netlify-ready static website. Deploy by dragging the
  `site` folder (or `healthybitehub-netlify.zip`) into Netlify Drop, or by
  connecting a Git repo in Netlify with publish directory `site`.
- Base URL in the code is https://healthybitehub.netlify.app — change BASE in
  build.py and rebuild when a custom domain is connected, then update
  Pinterest links, sitemap.xml and robots.txt.
- Amazon links currently point to plain Amazon search results. When the owner
  provides their Amazon Associate tag, set AMAZON_TAG in build.py and rebuild
  so every "Check on Amazon" button carries the tag.
- 9 recipe pages, one per existing Pinterest pin (no default recipes).
  Each page: ~850 words of article prose + recipe card, ingredients, steps,
  nutrition, Recipe JSON-LD schema, Pinterest Save button, product section
  with affiliate disclosure.
- Daily check: cron `healthybitehub-daily-site-check`, 07:00 Asia/Dhaka.
- Status: BUILT AND VERIFIED LOCALLY (all internal links/images resolve).
  NOT yet deployed to Netlify — deployment needs the owner's Netlify account
  sign-in (next step).
