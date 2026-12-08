# Dominican House website: notes for Claude

This folder is the **public** repo `cmiano1/Dominican-House`. Its only branch is `gh-pages`, which GitHub Pages serves at https://cmiano1.github.io/Dominican-House/. Pushing publishes the site, and everything committed here is visible to anyone.

**Related folder:** `../Dominican House` is the private companion repo. It has the project notes (`NOTES.md`), research, maps and photos. Read it for context about the house, but **never copy sensitive material from it into this repo**. That means:

- exact coordinates, or photos that still have GPS data,
- network or router details, or security weaknesses,
- passwords,
- people's phone or account details.

Strip GPS data (`exiftool -gps:all= file.jpg`) from any photo before adding it here. If unsure, ask the user.

## Working here

- **At the start of a session:** run `git pull`. The user works from two computers (Chroma and the field laptop).
- **Never hand-edit the generated HTML.** Edit the sources in `water/src/`, then build and check as described in `water/src/README.md` (`python3 water/src/build_all.py`).
- **Publishing:** offer to commit and push when the work is done, and don't push without asking, because pushing publishes the site.
- **Visibility:** keep the repo public. GitHub Pages on a free account needs a public repo.
