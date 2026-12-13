# Social graphic

## Use for
Instagram posts and stories, carousels, X/LinkedIn images, YouTube thumbnails, OG/share images, banners.

## Plan adds
- **Size**: post 1080×1350 (4:5), square 1080×1080, story/reel 1080×1920, landscape/OG 1200×630, YouTube thumbnail 1280×720, banner 1500×500. Use whatever the user gives.
- **Hook**: the one line or image that stops someone scrolling. 7 words at most.
- **Carousel**: if it's a carousel, the slide count and one idea per slide.

## Build
- Same artboard approach as `formats/poster.md`: a fixed-size `.frame` that doesn't reflow, preview scaling, and a PNG export with headless Chromium when one is available. Carousels are one frame per slide, exported as `slide-1.png`, `slide-2.png` and so on.
- Safe zones: keep text out of the top 250px and bottom 340px on stories (that's where the platform UI sits), and out of the bottom-right corner on YouTube thumbnails (the timestamp).
- Large type: the hook must be readable at phone-thumbnail size (about 25%).

## Done when
- It passes the thumbnail test at 25%.
- Nothing important sits inside a platform's UI zones.
- The exported PNG is exactly the target pixel size.
