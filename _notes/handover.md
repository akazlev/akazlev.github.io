# Handover for a new session (written 9 December 2026)

## Setup
- Repo: github.com/akazlev/akazlev.github.io (Jekyll, GitHub Pages, minima theme). Clone it, work on a branch, open a pull request. M Alan merges each PR himself on the PR's Conversation tab.
- `git -c push.negotiate=true push -q -u origin BRANCH`, then open the PR with `gh api repos/akazlev/akazlev.github.io/pulls -f title=... -f head=BRANCH -f base=main -f body=...` (`gh pr create` failed).
- Run `python3 validate.py` from the repo root before every push. Target: "problems 0".
- Commits end with the Co-Authored-By and Claude-Session lines; PR bodies end with the Claude Code line and session URL (as the session's reminder gives them).

## Page conventions
- Front matter: `layout: page` and `title:`. No ": " in titles (use " - ").
- Moved pages carry `redirect_from:` listing their old URLs (jekyll-redirect-from is on).
- Internal links are absolute: `/folder/page.html` or `/folder/`. Footnotes `[^id]` must be unique per page.
- At most two directory layers for Kheper (Palaeos may go deeper, by M Alan's ruling).
- Text only; very few images (copyright, space). `_notes/` is not published.
- Licence CC BY 4.0 for M Alan's text; other authors keep their copyright (see `/authors/`). Restored pages end with a credit line: "Formatting by Claude Sonnet 5.5 (Anthropic); reviewed by M Alan Kazlev." Keep that line.

## M Alan's working preferences
- Australian spelling (Oxford, Macquarie where it differs). IAST diacritics on Sanskrit terms even if he types them plain.
- He uses speech-to-text: read garbled words charitably and flag them.
- Do things directly and ask only when unsure. Verify citations and page numbers yourself; leave unchecked ones flagged. Cut padding clauses ("Claudisms").
- Keep his chat residue in drafts unless he says otherwise. Keep similar pages separate and join them with "See also" lists.
- He works from his phone: keep replies short.

## Palaeos (next project)
- A new top-level folder `/palaeos/`, text only with a few thumbnails, written from scratch (no archive is available; palaeos.com and the Wayback Machine cannot be fetched from the workspace).
- Not a copy of the old site: Toby White, Chris Taylor and others co-wrote the original, so no old text is reused.
- External links are wanted: check each one before adding it.
- Plan: agree a tree with M Alan first (probably geological time and clades), then build a small seed section for him to judge before expanding.

## Where Kheper stands
- Restructure, citations, overlaps, placements and indexes are finished. See `_notes/structure.md`, `_notes/conflicts.md`, `_notes/citations_checked.md`, `_notes/todo_*.md`.
- Still wanted from M Alan: copies of The Aura, The Energy Bodies, Energetic Protection and Chakra Energies and Energy Balancing, if they turn up.
