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
