# Montassar T. Bouzidi: personal research website

Built on the free [al-folio](https://github.com/alshedivat/al-folio) Jekyll template (MIT licence), styled with the brand palette from the website plan.

## Put it online (GitHub Pages, free)

1. On GitHub, create a **public** repository named exactly `montassar-ML.github.io` (your username + `.github.io`). Leave it empty.
2. Upload the contents of this folder to it (drag and drop in the GitHub web page works, or `git push`).
3. In the repository, open **Settings → Actions → General** and set *Workflow permissions* to **Read and write**.
4. The **Deploy site** workflow runs on each push and builds the site into a `gh-pages` branch (about 3 minutes).
5. Open **Settings → Pages**, set *Source* to **Deploy from a branch**, branch **gh-pages**, folder **/ (root)**.
6. The site is live at https://montassar-ml.github.io.

### Custom domain (later)

1. Buy the domain (for example montassarbouzidi.com) from Cloudflare, Porkbun or Namecheap.
2. In **Settings → Pages → Custom domain**, enter it; add the DNS records GitHub shows; tick **Enforce HTTPS**.
3. In `_config.yml`, change `url:` and `og_image:` to the new domain.
4. Add a file named `CNAME` at the top of this folder containing only the domain.

## Where to change things

| To change | Edit |
| --- | --- |
| The one-line identity | `description:` in `_config.yml` **and** `subtitle:` in `_pages/about.md` |
| Home page text, photo, affiliation | `_pages/about.md`; photo is `assets/img/prof_pic.jpg` |
| Profile links (add ORCID, Google Scholar, ResearchGate when ready) | `_data/socials.yml` (remove the `#` in front of a line) |
| Publications | `_bibliography/papers.bib`; `selected = {true}` puts a paper on the home page |
| Research cards | one file per card in `_projects/`; images in `assets/img/research/` |
| News | one small file per item in `_news/` (copy an existing one) |
| CV page | `_data/cv.yml`; the PDF is `assets/pdf/Bouzidi_CV.pdf` (LaTeX source in `_cv_source/`) |
| Colours and fonts | the "Personal brand" block at the end of `assets/css/main.scss` |

## Before going live, check

- Two news dates are estimates: `_news/2026-03-acs.md` and `_news/2026-09-ca12o12.md` (marked `# CHECK`).
- Add the ORCID iD and Google Scholar ID in `_data/socials.yml` once they exist.
- After launch, add the site to Google Search Console and submit `https://<your site>/sitemap.xml`.

## Preview on your own computer (optional)

Requires Ruby 3.3 and ImageMagick:

```
bundle install
bundle exec jekyll serve
```

Then open http://localhost:4000.
