# Fixore IT Global Services: website

Static website for [fixoreit.com](https://fixoreit.com): Home, About Us, Services, Portfolio and Contact.

## Deploy

The site is plain HTML, CSS and JavaScript with no build step. On Vercel, import this repository with the
framework preset **Other**, leave the build command empty and keep the output directory as the repository root.
Every push to `main` then deploys automatically.

`vercel.json` turns on clean URLs (`/about` instead of `/about.html`) and sets cache headers for media.

## Contact form

The request form on `contact.html` shows a confirmation but does not send anything yet. Connect it to your
form service or mail endpoint in `assets/site.js` (search for "no server is connected yet"). Until then,
visitors can use the "Also send by email" button, which opens their email app with the full request.

## Source

`_source/` holds the Python generator (`build.py` and `gen/`) that produced the pages and the scripts used to
render the procedural background videos. It is excluded from the deployment by `.vercelignore`.
Photo and video credits are listed in `_source/MEDIA-CREDITS.txt`.

## Performance

The deployed files are an optimised copy of the generator's output (`_source/optimize.py`):

- Images are WebP; background images and videos below the first screen load only when the visitor scrolls near them.
- Every background video has a desktop version (up to 1280 px) and a phone version (640 px), chosen with `media` on `<source>`.
- Off-screen videos pause, so only what's visible is decoded.
- CSS and JS are minified and versioned (`?v=hash`) so browsers cache them for a year and pick up changes immediately.

To rebuild: `python3 _source/build.py`, `bash _source/vopt.sh` (videos), then `python3 _source/optimize.py`.
