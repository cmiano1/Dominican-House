# The water site: how to change it, build it and publish it

Five pages, in `water/`:

| Page | File | Built from |
|---|---|---|
| Plan | `index.html` | `index.src.html` (English) + `es_strings.py` (Spanish) |
| Work guide | `work.html` | `work_content.py` (both languages) + `work_build.py` |
| Drinking water | `drinking.html` | `drinking.src.html` (English) + `drink_es.py` (Spanish) |
| At the house / En la casa | `casa.html` | `casa_content.py` (both languages) + `casa_build.py` |
| Journal / Diario | `journal.html` | `journal_content.py` (both languages) + `journal_build.py`, photos in `water/journal/` |

The plan explains the why, the work guide the how, En la casa serves the household, and the journal tells the
story of the work day by day, with photos and numbers, for the people the progress is shared with.

In front of them sits the **home page**, the repo-root `index.html` (https://cmiano1.github.io/Dominican-House/),
built by `home_build.py`: what the place is, the house photo, the latest status, four tiles (days of work, leaks
closed, problems found and fixed, the next job) and three doors, one per audience: following along (family and
friends), doing the work, and the household (Spanish first). It has no text of its own about the work: the status
line is the plan page's, the tiles are the journal's own, the next job and its link are the journal's "What's next",
and the "Updated" date is the journal's latest day, so it changes by itself after a build. See "The home page" below.

Status, job states, station chips, the day-by-day log and the shared numbers live in one file,
`site_data.py`, and reach the pages through the build. The journal reads them too: its job states, its
"still to do" list and its climb figure always match the work guide and the plan.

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
7. `journal_build.py`: the journal. After the work guide, because it checks that the work guide anchors
   it links to exist.
8. `home_build.py`: the home page, the repo-root `index.html`. After the journal, whose numbers it shows,
   and after every page it links to: it checks that each of its links and pictures resolves (the file, and
   the `#anchor` in it) and stops if one does not.
9. `sw_build.py`: the offline cache list. Always last, because it fingerprints the finished pages.
10. The QA harness (axe, overflow at 320 to 430 px, language carry-over, html-validate), if it is
   installed: it is looked for at `$WATER_QA`, else `/home/claude/orchestra/qa_check.py`. It checks the
   five water pages; the home page is not in its list (see "The home page").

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
at `work.html#log`, which links to the journal; the plan page hero links to the journal.

## Add a day to the journal

The journal (`journal.html`) has one card per work day, newest first, written in `journal_content.py`.
Every text is a pair `("English", "Spanish")`, with the same rules as everywhere else. After a work day:

1. **Photos.** Two to six per card. Put each one in `water/journal/` with
   `python3 water/src/journal_build.py --add-photo PHOTO.jpg dec9_valve` (add `--crop LEFT,TOP,RIGHT,BOTTOM`,
   in pixels of the original, to cut out feet or people). It turns the photo upright, makes it 800 px on its
   longest side and under about 150 KB, and strips the EXIF, so no GPS goes online. No identifiable faces.
   Photos already on the site (`site/`, `parts_lg/`) can be used as they are.
2. **The card.** A new `dict` at the top of `DAYS`: `date` (`'2026-12-09'`, or a tuple of days that go
   together), `title`, `story` (a few plain sentences), `found` (the "Found" callouts), `done` (the "Done"
   ticks), `chips` (data such as `(("7 in (18 cm)", "7 pulg. (18 cm)"), ("of water at the intake", "de agua en la toma"))`),
   `photos` (file, caption, line under it, options: `wide=True` spans two columns, `pos='50% 30%'` moves the
   square crop) and, for a walk with a GPS track, `map='journal/route_dec9'`. Only facts the project lead
   stated. Route maps are drawn outside the repo, because drawing one needs GPS positions, which never go in it.
3. **The walk.** A day tracked in SW Maps also goes in `WALKS`: minutes, photos, videos and the stops where
   work was done. The card's chips and its "where the time went" bar, and the tiles at the top, come from it.
4. **The rest.** What turned up goes in `PROBLEMS` (with `status='fixed'` and `on=` the day it was fixed, or
   `'next'`, or `'watch'`); other things done or left to do in `DONE_MORE` and `TODO_MORE`; and `NEXT`, the
   plan for the next trip, with its date in `as_of`.
5. **`site_data.py` as usual** (`STATUS`, `JOBS`, `LOG`), then `python3 water/src/build_all.py`.

What the journal takes from elsewhere, so the pages never disagree:

- The job names and step counts come from `work_content.py`; the job states and dates from `JOBS`. The five
  tanks under "Needed, done, still to do" fill by state: done is full, a started job is filled by the share
  of its steps in `JOBS[...]['steps']`.
- "Still to do" starts with the next step: `STATUS['next']` once `STATUS` is as new as `NEXT['as_of']`,
  otherwise the journal's own `NEXT`. "What's next" shows `NEXT` and its steps until `STATUS` is newer.
- A day in `LOG` that has no card in `DAYS` still shows, as a plain card with the log's lines.
- Links into the work guide are checked against the built `work.html`. An anchor that is not there falls
  back to the next one listed (`NEXT['link']` names `hillvalve`, then `leak`, the job's own page), or else to
  the top of the guide, and the build says so.
- A route map (`journal/route_dec5.jpg`, with `journal/route_dec5_es.jpg` for Spanish when it exists) that is
  not there yet is left out, and the build says so. A Spanish map loads only in Spanish.

## The home page

`home_build.py` writes the repo-root `index.html`, the site's front door, for the curious relative, for the
friends the link is shared with, and for the project lead while working. Its own words (the title, the few sentences about the
place, the door titles and the line under each link) are pairs at the top of the file, with the same rules as
everywhere else. Everything about the work comes from elsewhere, so it never disagrees with the water pages:

- the status line: `STATUS` in `site_data.py`, the same line as the plan page hero;
- the tiles: the journal's own, as the journal writes them. `TILES` names the three it shows, by their English
  label; if the journal drops or renames one, the build stops and says so. The fourth tile, the next job, is the
  journal's "What's next" (`NEXT` in `journal_content.py`, or `STATUS['next']` once that is newer), which also
  gives the first link of the "Doing the work" door, to the next job's steps;
- the latest journal entry (date and title) and the "Updated" date at the bottom: the journal's newest day;
- the length of the pipe: `FACTS['pipe_length']`; the house rule: En la casa's (`casa_content.py`).

So after a work day, the usual edits (`site_data.py`, `journal_content.py`) and `build_all.py` update it too.
The doors link to the water pages by relative address (`water/journal.html`, `water/work.html#log`...). The
household's door is written Spanish first: in the English view its English follows each Spanish line.

It has the same bar as the water pages (`sitebar.py`, with no tab current: the brand is current there) and the
same shared head (`pagehead.py`, page `'home'`), so a language chosen on it carries to the water pages and back.
It sits outside the offline cache's scope (`water/`): no service worker, no web app manifest, and `sw.js` does
not list it. The photo is the water site's own `site/house.jpg`. The QA harness checks the five water pages; to
check the home page with it too, add `'../index.html'` to the harness's page list.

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
- **Journal**: `journal_content.py`, pairs as on the work guide (see "Add a day to the journal").
- **The bar at the top** of every page: `sitebar.py`, five tabs. Below 600 px a label of two or more words
  breaks at its most even split, so all five fit at 320 px in two lines. The brand, a small house and
  "Los Mogotes", leads to the home page from every page. **The shared head** (description, preview, early
  language pick, service worker): `pagehead.py`, one entry per page, the home page included.
- **Home page**: the pairs at the top of `home_build.py` (see "The home page").

Then run `build_all.py`.

## How the offline cache refreshes

`sw_build.py` writes `water/sw.js`, which saves the five pages, the manifest, the icons and every image
on the first visit, so the guide works up the hill without signal. The journal's own photos and maps
(`water/journal/`) are the exception: they are saved the first time they are viewed, so the first download
stays small as the journal grows. The cache name carries a hash of all those files, the journal's photos
included: any change to a page or a picture makes a new version. A phone picks it up on its next
visit with signal, copies over the files that did not change instead of downloading them again, and
deletes the old version. Pages are fetched from the network first and fall back to the saved copy
after 3 seconds. That is why `sw_build.py` runs last, and why `sw.js` changes with every page change.
The home page, outside `water/`, is not saved: without signal, the brand in the bar does not open it.

## Publish

Commit the sources and the rebuilt files together, the home page (`index.html` at the repo root) included,
then push the branch GitHub Pages serves:

```
git add -A water README.md index.html
git commit -m "Water site: what changed"
git push origin gh-pages
```

The site updates at https://cmiano1.github.io/Dominican-House/ (home) and
https://cmiano1.github.io/Dominican-House/water/ a minute or two later.
