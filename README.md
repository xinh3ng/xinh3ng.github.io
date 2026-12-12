# xinh3ng.github.io

A personal research site: a home page, papers (one short page each), a blog, media, and an about
page. Each paper page carries the header tags Google Scholar and link previews read.
Plain Jekyll with no theme, built by GitHub Pages itself.

## Where the content lives

| Path | What it holds |
| --- | --- |
| `_config.yml` | Name, headline, bio, email, photo, current roles, profile links, navigation |
| `_papers/*.md` | One file per paper: intro, two highlighted results, abstract, versions, BibTeX |
| `_posts/YYYY-MM-DD-<slug>.md` | Blog posts; each has a kind, Notes or Takes |
| `_data/themes.yml` | Research themes; each paper names one |
| `_data/highlights.yml` | The number strip on the home page |
| `_data/industry.yml` | "Built in industry" cards on the home page |
| `_talks/` | Talks: one file each, listed on the Media page, each with its own page at `/media/<file name>/` |
| `_data/media.yml` | Press coverage (the Media page) |
| `_data/publications.yml` | Papers and articles without their own page |
| `_data/patents.yml` | Granted patents and applications |
| `_data/experience.yml` | Jobs, education, honors, service |
| `assets/pdf/<paper>.pdf` | The exact posted PDF of each paper |
| `assets/img/<paper>-figure-N.png` | Figures cropped from the posted PDF |
| `assets/img/<paper>-card.png` | 1200 x 630 link-preview cards, made by `tools/make-cards.py` |
| `_layouts/`, `_includes/`, `assets/css/site.css` | Page frame, paper page, shared pieces, the one stylesheet |

Text still marked `[XIN: ...]` is shown highlighted while `show_placeholders: true` in
`_config.yml`, and left out when it is `false`. Set it to `false` before launch.

A PDF or figure named in a paper's front matter appears on the page once the file is in place.

## Preview locally

With Docker, using the same Jekyll version as GitHub Pages:

```bash
cd githubio
docker volume create githubio-gems
docker run --rm -it -p 4000:4000 -v githubio-gems:/usr/local/bundle -v "$PWD":/site -w /site \
  ruby:3.3 bash -c "bundle install && bundle exec jekyll serve --host 0.0.0.0"
```

Then open http://localhost:4000.

## Add a paper or a new version

1. Download the posted PDF from Zenodo or arXiv to `assets/pdf/<paper>.pdf`, byte for byte.
2. Crop Figure 1 (and any key plot) to `assets/img/<paper>-figure-N.png`, with the caption copied
   from the paper.
3. Copy an existing file in `_papers/` to `_papers/<paper>.md` and fill it in. For a new
   version, add a line to `versions` and keep `date` as the first public date.
4. Run `python3 tools/make-cards.py` to remake the cards.
5. Push, then run URL Inspection on the new page in Search Console and request indexing.

## Write a blog post

Add `_posts/YYYY-MM-DD-<slug>.md` with `title`, `dek` (a one-line subtitle) and `kind: Notes` or
`kind: Takes`. Optional: `short_title`, `hook` (the sentence link previews show), `thumb` (a chart
for cards) and `card: /assets/img/blog/<slug>-card.png`. Set `math: true` to render LaTeX written
between `$$ ... $$`. Run `python3 tools/make-cards.py` for the card. The post appears at
`/blog/<slug>/`, on the home page and in the RSS feed at `/feed.xml`. The Blog menu item shows once
there is a first post.

## Add a talk or a press item

A talk is one file in `_talks/`; copy an existing one. Its body is the story, in Markdown, and
`order:` sets its place on the Media page (1 is first). `papers:` links it to paper pages, and
`slides:` or `video:` show once they exist. The talk's page is `/media/<file name>/`, and every
card has a Copy link button. Run `python3 tools/make-cards.py talks` for its link-preview card. A
press item is an entry at the top of `_data/media.yml`.

## Publish

The live site is https://xinh3ng.github.io, served by GitHub Pages from the root of `main` in the
public repository `xinh3ng/xinh3ng.github.io`. That repository holds only the built-from files: copy
this folder's contents into a clone of it and push. The clone commits as Xin Heng with the
account's private noreply address, and pushes over SSH, which signs in as `xinh3ng`:

```bash
git clone git@github.com:xinh3ng/xinh3ng.github.io.git ../xinh3ng.github.io   # first time only
git -C ../xinh3ng.github.io config user.name "Xin Heng"
git -C ../xinh3ng.github.io config user.email "22362993+xinh3ng@users.noreply.github.com"
rsync -a --delete --exclude .git --exclude _site --exclude .jekyll-cache --exclude Gemfile.lock \
  githubio/ ../xinh3ng.github.io/
cd ../xinh3ng.github.io && git add -A && git commit -m "Update site" && git push
```

Pages rebuilds a minute or two after each push.

## Checks before launch

- `show_placeholders` is `false`, and no page shows `[XIN: ...]`.
- View source on each paper page: each `citation_*` tag is present, with absolute URLs.
- validator.schema.org reports no errors for the JSON-LD.
- LinkedIn Post Inspector shows the title and card for each paper page.
- Lighthouse scores at least 95 for SEO and 90 for accessibility.
