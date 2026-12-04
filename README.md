# Beautiful Women Style — fashionstock99 looks site

A simple static website (for GitHub Pages) that gives every Pinterest pin
its own page with the pin image and ad slots, just like a looks blog.

## How to add a new pin

1. **Add the image.** Save the pin's image in `assets/img/` using the next
   number in order, for example `assets/img/img-02.jpg`, then
   `assets/img/img-03.jpg`, and so on.
2. **Add an entry to `looks.json`.** Copy an existing block and change:
   - `title` — the pin title, e.g. "Most beautiful German woman with Crystal Couture Gown"
   - `slug` — the title in lowercase with hyphens instead of spaces
   - `collection` — the board name, e.g. "Women's Denim Fashion"
   - `board_slug` — the board name in lowercase with hyphens
   - `date` — e.g. "December 4, 2026"
   - `image` — e.g. "assets/img/img-02.jpg"
   - `description` — one short sentence about the look
3. **Rebuild the site.** Run:

   ```
   python3 generate.py
   ```

   This updates the home page, creates the new page under `looks/`,
   and updates the board page under `boards/`.
4. **Publish.** Commit all the changed files and push to GitHub.
   GitHub Pages will update the live site.

## How the ads work

`ad-code.html` is the single source for the ads. It already contains
the inner script part of your own Adsterra ad unit (the `atOptions`
script plus the `invoke.js` script tag, 300×250). The generator wraps
that code in `<div class="ad-slot" data-slot="..."> ... </div>` with a
different slot name per placement, matching your original site:

- **Look pages** — 3 slots: `look-top` (after the date, before the main
  image), `look-mid` (after the main image) and `look-bottom` (after
  the Related Looks).
- **Home page** — an `infeed` slot inside the grid after every 3rd
  look card, plus one `below-grid` slot after the grid and before the
  Collections section.
- **Board pages** — one `below-grid` slot after their grid.

To change the ads later, just edit `ad-code.html` once and re-run
`python3 generate.py` — every slot on every page updates. Empty slots
collapse automatically: `assets/js/main.js` hides any ad slot that
still contains no filled iframe 8 seconds after the page loads.
