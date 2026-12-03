# Martina Di Cesare: personal academic website

A static website (plain HTML and one shared CSS file). It has no framework and no build step, so GitHub Pages can host it as is.

```
index.html          Home (About me + Contact)
publications.html   First-author, LVK collaboration papers, Ph.D. thesis
research.html       Research themes with figure placeholders
talks.html          Talks and posters
outreach.html       Outreach and mentoring
cv.pdf              CV (copy of CV_DICESARE.pdf)
images/my_photo.jpeg  Profile photo
css/style.css       All styling (colour palette as CSS variables at the top)
images/banner.svg   Header banner (generated, see below)
images/favicon.svg  Browser-tab icon
scripts/make_banner.py  Script that generates images/banner.svg
```

The header and footer are copied into each page. If you change a link in the header (for example, your Google Scholar URL), change it in **all five** HTML files.

## Preview locally

You can open `index.html` in a browser by double-clicking it. For behaviour that matches the live site exactly, run a small local web server from this folder instead:

```bash
python -m http.server 8000
```

Then open <http://localhost:8000>. On Windows, use `py` if `python` isn't found. This server only runs on your computer and nobody else can see it. Stop it with Ctrl+C.

## Publish on GitHub Pages

1. Create a GitHub account if you don't have one. Then create a **new public repository** named exactly `<username>.github.io`, where `<username>` is your GitHub username (for example `martinadicesare.github.io`).
2. Upload the contents of this folder to the repository. This means the files themselves, not the folder that contains them. `index.html` must be at the top level of the repository. You can do this in either of two ways:
   - **In the browser:** on the repository page, choose *Add file → Upload files* and drag in all the files and folders, then *Commit changes*.
   - **With git:**
     ```bash
     git init
     git add .
     git commit -m "First version of my website"
     git branch -M main
     git remote add origin https://github.com/<username>/<username>.github.io.git
     git push -u origin main
     ```
3. On GitHub, open the repository's **Settings → Pages**. Under *Build and deployment*, set *Source* to **Deploy from a branch**, choose branch **main** and folder **/ (root)**, then click *Save*.
4. After a minute or two the site is live at `https://<username>.github.io/`.

To update the site later, edit the files and upload or push them again. The site refreshes automatically.

You don't need to upload `CV_DICESARE.pdf` (the site uses `cv.pdf`) or the `.claude/` folder.

## Regenerate the banner

The banner is drawn by `scripts/make_banner.py` and uses only Python's standard library:

```bash
python scripts/make_banner.py
```

It overwrites `images/banner.svg`. Settings you can change at the top of the script:
- `SEED`: gives a different star field.
- The colour constants.
- `WELL_X`, `WELL_Y`: move the gravity well. If you move it, also update the star position `-1.32` passed to `project()`.

## Placeholder checklist

Placeholders show up on the site as yellow highlighted text or as `#` links.

**Files to add**
- [x] Profile photo: `images/my_photo.jpeg`. Its framing in the circle (zoom and position) is set under `.photo img` in `css/style.css`. If you swap in a different photo, adjust or delete those lines.
- [ ] `images/research-1.png`, `images/research-2.png`, `images/research-3.png`: one figure per research theme. In `research.html`, replace each placeholder `<div class="frame">…</div>` with the `<img>` line given in the HTML comment just above it, and write a real `alt` text.

**Text** (in `index.html` unless noted otherwise)
- [ ] `[CURRENT POSITION]`: About me, first paragraph.
- [ ] `[Department]`, `[Institution]`, `[Address]`: Contact box.
- [ ] `[Figure caption]` ×3: `research.html`.

**Links (`#`) in the header of all five pages**
- [ ] Google Scholar
- [ ] GitHub
- [ ] LinkedIn

If you don't have one of these profiles, delete its `<li>` line instead.

**Site address (all five pages, in `<head>`)**
- [ ] Replace `[USERNAME]` in `canonical`, `og:url` and `og:image` with your GitHub username. `og:image` points to `images/my_photo.jpeg`, which social networks show when someone shares your link.

**Keep up to date**
- [ ] `cv.pdf`: replace it whenever your CV changes.
- [ ] The `©` year in the footers.
