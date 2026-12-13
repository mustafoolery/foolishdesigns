# Assets: colour palettes and stock images

Both scripts use only the Python standard library and need network access. Where scripts can't run or the network is blocked, follow the fallbacks at the end.

## Colour palettes: `scripts/palette.py`

**Where the palette comes from**, in priority order:
1. **The user's brand colours or a Coolors link they pasted**: `python3 scripts/palette.py from <coolors url or hex list> [--dark]`.
2. **The style file's tokens**: these are the default when the style's **Must** rules fix the palette (brutalist, swiss, bauhaus, retro-terminal, art-deco). Don't replace them with a generated palette.
3. **Generated**: `python3 scripts/palette.py generate [--seed "#hex"] [--mood warm|cool|muted|vivid|earthy|pastel] [--dark]`. Use this for styles with an open palette (minimal, editorial, glass, neo-brutalist, memphis, y2k, cyberpunk accents), or to give a fixed style an industry-appropriate accent. Take the seed or mood from `reference/industries.md`.

**Rules:**
- Generate 3 candidates and pick the one that best fits the style and industry. Say why in the plan.
- The script assigns roles and prints contrast. Follow its "use" column: an accent marked "fills only" never carries text.
- Fit the palette to the style: only take as many colours as the style's Must rules allow (e.g. one accent for minimal).
- Always give the user the Coolors link the script prints, so they can open the palette in Coolors and tweak it.
- Coolors has no public API and blocks scripts. Never try to scrape coolors.co. Read and write its links only.

## Stock images: `scripts/images.py`

**Sources.** No API key is needed:

| Source | Needs | What you get |
|---|---|---|
| **Free stock** (default): StockSnap, WordPress Photo Directory, Rawpixel, Nappy and WOCinTech, through Openverse | nothing | Professional stock photography, mostly CC0. Served at about 1000px wide |
| **All of Openverse** (automatic fallback when stock finds fewer than 4) | nothing | Wikimedia/Flickr, CC BY and BY-SA. Quality varies, so look harder at these |
| Unsplash / Pexels (optional upgrade, used only if a key is already set) | `UNSPLASH_ACCESS_KEY` / `PEXELS_API_KEY` | Up to 2000px. Unsplash is hotlinked and its download is registered, per their terms |

Never ask the user for a key. The free stock tier is the normal path.

**Steps:**
1. **Decide whether the design needs photos at all.** Many styles are better without them: swiss, bauhaus, brutalist, retro-terminal and art-deco posters are usually type and shape only. Photos suit websites, app screens and social posts for most real businesses, and editorial and glass layouts.
2. **Search with concrete, visual queries** taken from the brief and from `reference/industries.md`: "hands kneading sourdough on a floured bench", not "bakery". Use `--orientation` to match the layout slot, and `--preview <scratch dir>` to save thumbnails.
3. **Look at the previews** (read the image files). Reject images that are off-brief, paintings or illustrations mislabelled as photos, watermarked, clearly dated, or that show identifiable people in a way that could imply they endorse the brand. Pick images that look like they belong together: the same light, colour temperature and grade.
4. `python3 scripts/images.py use <id> ... --out <project>/assets`. Use the returned `src`, `width` and `height`: these are the real pixel size, measured from the file.
   **Size to the slot.** Free stock is usually about 1000px wide, which is sharp in cards, split layouts (image in half the width), posters up to about half the artboard, and social posts. For a full-width hero, either use a split hero, or treat the image so softness doesn't show: duotone, grain, a dark gradient overlay, or a crop to a smaller frame. Don't stretch a 1000px photo sharp-edged across a 1440px screen.
5. **Write your own alt text** from what you see in the image. The provider's titles ("IMG 7085") are not alt text.
6. **Credit**: put each `credit_html` in a visible credits line (website and app: the footer; poster and social: small print, or in the handoff note if there's no room). Keep the `CREDITS.md` that `use` writes in the assets folder. CC0 photos don't legally need credit, but credit them anyway; it's good practice and costs one line. CC BY and BY-SA photos must be credited, and edits to BY-SA images stay BY-SA.

**Using images in the build:**
- Set `width`, `height` and `alt` on every `<img>`. Add `loading="lazy"` on everything below the first screen and `fetchpriority="high"` on the hero image.
- Fit images to the style: duotone or grayscale (`filter`, or a `mix-blend-mode` overlay in the palette colours) for swiss, bauhaus, brutalist and editorial; a warm grade for minimal; a scanline overlay for retro-terminal and cyberpunk. Graded images make photos from different sources look like one set.
- For Unsplash, size images through URL parameters (`&w=1200`), not with CSS alone.

## Fallbacks
- **No network**: don't use photos. Use style-appropriate CSS/SVG art (shapes, patterns, type as image) or clearly marked placeholder blocks (`[photo: hands kneading dough]`), and list in the handoff the search queries the user can run.
- **claude.ai without code execution**: use web search to find specific photo pages on unsplash.com or pexels.com, and give the user those links with a credit line. Don't hotlink random image URLs from search results.
- **Never** use images from inspiration sites, Google Images or any source whose licence you can't name.
