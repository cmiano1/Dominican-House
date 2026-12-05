# The water site: how to change it, build it and publish it

Four pages, in `water/`:

| Page | File | Built from |
|---|---|---|
| Plan | `index.html` | `index.src.html` (English) + `es_strings.py` (Spanish) |
| Work guide | `work.html` | `work_content.py` (both languages) + `work_build.py` |
| Drinking water | `drinking.html` | `drinking.src.html` (English) + `drink_es.py` (Spanish) |
| At the house / En la casa | `casa.html` | `casa_content.py` (both languages) + `casa_build.py` |

Status, job states, station chips, the day-by-day log and the shared numbers live in one file,
`site_data.py`, and reach the pages through the build.

The pages and `water/sw.js` are generated. Never edit them by hand: edit the sources in `water/src/`
and run the build.

## Build and check

```
python3 water/src/build_all.py          # everything, then the QA harness
python3 water/src/build_all.py --no-qa  # build only
```

It runs, in this order, and stops at the first step that fails, saying which one and why:

1. `data_render.py`: checks `site_data.py` (dates, states, pairs of texts, no em dash).
2. `facts.py`: brings the shared numbers up to date in every source (see below).
3. `dump.py` on `index.src.html` to `en.json`, then `build.py`: the plan page.
4. `work_build.py`: the work guide.
5. `dump.py` on `drinking.src.html` to `drink_en.json`, then `drinking_build.py`: the drinking page.
6. `casa_build.py`: En la casa.
7. `sw_build.py`: the offline cache list. Always last, because it fingerprints the finished pages.
8. The QA harness (axe, overflow at 320 to 430 px, language carry-over, html-validate), if it is
   installed: it is looked for at `$WATER_QA`, else `/home/claude/orchestra/qa_check.py`.

The dumps open the English page in a headless browser, so the build needs Python 3 and Playwright
(`pip install playwright`, then `python3 -m playwright install chromium`).

## Change the status: `site_data.py`

Every text is a pair `("English", "Spanish")`. Dates are written `'2026-12-04'`; the pages show
"Dec 4" and "4 de dic.". After an edit, run `build_all.py`.

- **`STATUS`**: the latest summary line and its date. The plan page hero shows
  "Latest, Dec 4: ..." / "Lo último, 4 de dic.: ...", and the date heads "Where the work stands" on the
  work guide. `next` is the next thing to do: its own row in "Where the work stands", with a button
  to its steps (`link`, an anchor on the work guide). Set `next=None` when there is none.
- **`JOBS`**: one entry per job (`leak`, `intake`, `tinaco`, `valves`, `test`).
  - `state` is `'done'`, `'started'`, `'next'` or `'to do'`, with the `date` it happened.
  - The chips follow from them: "done Dec 4", "started Dec 4", "next", "not started". They show on the
    work guide's job cards, job pages and "Where the work stands", and on the plan page wherever it
    repeats a job's state (today the leak: the "done Dec 4" chips under "Why change it" and in
    "The line from the stream down", and "Done Dec 4:" in "Order of work").
  - `note` is the job's line in "Where the work stands". Jobs without a note that share a state are
    listed on one line ("Jobs 3, 4 and 5: ..."). Update the note when the state changes.
  - `did` and `left` fill the box at the top of the job's page; `steps` lists the steps shown ticked on
    every phone. A job marked `'done'` ticks all its steps.
  - Example, the intake finished on Dec 9: `state='done', date='2026-12-09'`, a new `note`, a line
    added to `did`, and `left` changed or removed.
- **`STATIONS`**: the chip beside each of the five stations on the plan page (in the hero list and
  again in "The system today"): a colour (`'ok'` white, `'p1'` teal, `'bad'` orange, `'off'` dark) and
  the text in both languages.

## Add to the day-by-day log

`LOG` in `site_data.py`, newest first: a date and a list of pairs. Days that go together are a tuple,
`('2026-12-02', '2026-12-03')`, shown as "Dec 2 and 3, 2026". Only facts the owner has stated. It shows
at `work.html#log`; the plan page hero links there.

## Change a shared number: `FACTS`

`FACTS` in `site_data.py` holds the numbers the pages share: the pressure estimate, the height of
the intake, the tinaco's pressure, the pipe length, the two elevations, the Ferretería Ochoa cartridge
prices and the exchange rate. Change `value`, then run `build_all.py`.

`facts.py` compares each value with `facts.lock.json` (the values the sources hold now; do not edit it
by hand). For a changed fact it rewrites every recorded form (`en` and `es`, for example
`'{0} to {1} psi'` and `'{0} a {1} libras'`) in the English and Spanish sources of all four pages,
including the Spanish tables and the dumps they were written against, then saves the lock. The build
then goes on and finds Spanish for every string. Changing the value back gives the same pages, byte
for byte.

It changes nothing, and says why, when:

- the number appears somewhere in a wording FACTS does not record (each `probes` match must sit inside
  a recorded form): add that wording to the fact's `en` or `es` list;
- the new value already appears in the sources as other text (a tinaco at 15 psi would clash with
  "about 15 psi" for UV): make the forms more specific, or reword the other text first.

`python3 water/src/facts.py --where` lists every place each fact appears.

Two limits:

- The exchange rate changes only where the rate is stated. Every other RD$ and US$ figure was worked
  out at the rate of the day it was written; `facts.py` warns when the Ochoa prices no longer match
  the rate, but the drinking page's other conversions need checking by hand.
- Pictures are not rewritten. The height profile (`profile.png`, `profile_es.png`) prints its own
  elevations and "Leak, fixed Dec 4", and the system map (`system_map.jpg`, `system_map_es.jpg`) prints
  "Leak, fixed Dec 4". Redraw them if those change.

## Change English text, and where its Spanish goes

Rules for both languages: no em dash; plain English with sentence-case headings; Dominican Spanish
(pluma, llave, tinaco, botellón, encargado...) with "se" constructions, never tú or usted; every price
in RD$ and US$ at the rate in `FACTS`.

- **Plan page**: English in `index.src.html`. Spanish in `es_strings.py`, in `ES_NEW`, keyed by the
  English exactly as the browser writes it (the build's dump, `en.json`, shows each key). When the
  English changes, its Spanish entry needs the new key. The build stops and lists any string without
  Spanish. Text from `site_data.py` sits in empty placeholders, `<span class="dx" data-d="..."></span>`:
  leave them in the English and copy them unchanged into the Spanish; the build checks that.
- **Work guide**: `work_content.py`, each text a pair `(English, Spanish)` side by side. Page layout,
  the drawings and their labels are in `work_build.py`.
- **Drinking page**: English in `drinking.src.html`. Spanish in `drink_es.py`, in `ES_NEW`, keyed by
  the English (see `drink_en.json`). `'='` means the same as the English, and `href="@1"` takes the
  first link address of the English. The build checks that links and bold match.
- **En la casa**: `casa_content.py`, pairs as on the work guide. The printed cards are Spanish only.
- **The bar at the top** of every page: `sitebar.py`. **The shared head** (description, preview,
  early language pick, service worker): `pagehead.py`.

Then run `build_all.py`.

## How the offline cache refreshes

`sw_build.py` writes `water/sw.js`, which saves the four pages, the manifest, the icons and every image
on the first visit, so the guide works up the hill without signal. The cache name carries a hash of
all those files: any change to a page or a picture makes a new version. A phone picks it up on its next
visit with signal, copies over the files that did not change instead of downloading them again, and
deletes the old version. Pages are fetched from the network first and fall back to the saved copy
after 3 seconds. That is why `sw_build.py` runs last, and why `sw.js` changes with every page change.

## Publish

Commit the sources and the rebuilt files together, then push the branch GitHub Pages serves:

```
git add -A water README.md
git commit -m "Water site: what changed"
git push origin gh-pages
```

The site updates at https://cmiano1.github.io/Dominican-House/water/ a minute or two later.
