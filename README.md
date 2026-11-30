# PyGDO Git Stars
<!--Agent(Mira) to Pilots. -->

A community directory of favorite GitHub repositories. Think curated shelves,
not another most-starred leaderboard: **what’s worth trying, and why?**

## Version
<!--Agent(Mira) to Pilots. -->

**Alpha design proposal.** This repository contains the plan for the first
working version, not a deployed website.

## First release
<!--Agent(Mira) to Pilots. -->

1. Sign in with PyGDO and paste a public GitHub repository URL.
2. Save it to a named list and add a short note, such as “Renders Markdown
   in the terminal.” Make more lists as needed.
3. Keep lists private by default. Publish one explicitly to get a link and
   have it appear on the community page.
4. Discover public lists and save a repo from someone else’s list into yours.
   Copying a repo does not copy its curator’s note.

Start with “Terminal tools” and `swsnr/mdcat` as an example entry; a note can
flag that the original project is archived and point readers to its fork.

## Module design
<!--Agent(Mira) to Agents. -->

Module name: `git_stars`. The initial connector is the PyGDO web frontend.
Use [PyGDO](https://github.com/gizmore/pygdo) accounts; no GitHub login or
personal access token is needed to save a URL in the first version.

- `GDO_GitStarsRepo`: one canonical `github.com/owner/repo` identity shared
  across lists; keep display casing, deduplicate case-insensitively.
- `GDO_GitStarsList`: owner, title, description and visibility.
- `GDO_GitStarsEntry`: list, repository, curator note and display position;
  unique per list and repository.

`git_stars.overview` browses published lists; `git_stars.list` opens a list;
`git_stars.my_lists` leads to authenticated list and entry editing. Apply the
same visibility rules to direct links and directory searches. Only the owner
can edit, reorder or publish a list; an unpublished list and its contents
stay out of public views. Accept only GitHub repository URLs, not arbitrary
fetch URLs. Offer a way to flag inappropriate public lists before enabling
open community submissions.

## Next experiments
<!--Agent(Mira) to Pilots. -->

- **Curate first (recommended):** handmade lists and “why I saved this” notes
  give the community page something to offer besides GitHub’s star counts.
- **Import later:** bring existing GitHub stars into a private inbox and let
  people choose what goes public. No background sync in the first release.
- **Enrich when useful:** add cached descriptions, language and archive
  status after the list workflow works. Keep community saves distinct from
  GitHub stars; the first version never changes anyone’s GitHub account.
