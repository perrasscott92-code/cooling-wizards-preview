# Cooling Wizards website options

Four design previews for coolingwizardsheatingandair.com, each with the same seven pages
(Home, Services, Gallery, About, Blog, Contact, Terms) and the same content.

- `index.html`: the page that lists the four options
- `slate-flame/`, `hot-cold/`, `night-teal/`, `plain-teal/`: one folder per option
- `assets/`: shared photos, base styles and the quote-form script
- `logo/`: the CW logo in every version he needs (SVG and PNG), with a guide to which file goes where
- `tools/gen.py`: rebuilds every option's HTML from one list of content (`python3 tools/gen.py`)

Each option's look lives in its own `style.css`. Change wording, hours or services in `tools/gen.py`, then run it.

## Before launch
- Remove the black "Design option" bar at the top of each page (`chrome_top` in `tools/gen.py`) and the `noindex` tag (`head`).
- Paste the full Terms and Conditions wording; the page has summaries only. Add the fax number.
- Swap the quote form for a real form service (it opens an email for now).
- The gallery videos play from his current GoDaddy host; download and re-host them before cancelling it.
- The blog has placeholder rows only.
