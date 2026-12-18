---
name: family-photobook
description: Turn dated family notes, children's quotes and photos into chronological gift books, design proofs and printer-specific files. Use also to compare photobook or booklet printing with delivery to a chosen city, prepare photo-only uploads, or revise an existing album.
---

# Family photobook

Start at the stage the user needs. A printer search can use an existing PDF or a page estimate. A cover revision needs no new design round. If the user asks only to record instructions or wait for notes, stop there.

## Set the brief

- Reuse the conversation and private project files for the language, speakers, birth date, exclusions, photo sources, recipients, size, budget and deadline. Ask only about gaps that change the next deliverable.
- Distinguish **concepts**, **editions** and **copies**. Six concepts for three recipients can mean six preview pairs, three finished designs and one copy of each. Track these separately.
- Preserve the book's original language, spelling of names and the child's voice. Write to the user in their preferred language. Keep personal inputs and all generated books in the user's private workspace, outside the installed skill and any public repository.
- For printer research, production files or a vendor editor, read [Printing and delivery](printing.md). If a printer is already selected, get its template before layout.

## Build one story list

1. Assign each exchange or anecdote a stable ID, source location, date or month, speaker turns, context and inclusion status. Keep the raw text alongside the edited version. Expand speaker labels only at the start of turns using the supplied mapping. Flag unknown speakers.
2. Carry a date or month heading through subsequent exchanges until the next heading or a clear section boundary. Reset the day on a month heading. Keep blank-line and topic boundaries between conversations. Resolve missing years from clear context only. Keep unresolved material visible for review.
3. Order by year and month. Sort precise dates where possible and keep the source order for ties and ambiguous positions. A month alone never supplies a day. Group by month with year and age where useful. Preserve uncertainty in milestone notes.
4. Calculate completed calendar months on each known date. For a month that crosses an age boundary, use the month alone, an age range or “turned X on [day]”. Never give every story the end-of-month age. Use the bundled [timeline helper](timeline.py) for checks. Localize units and inflections.
5. Track corrections once for all relevant editions. Record removals, restored quotes and edition-specific overrides separately. Reconcile every source ID with a page or a documented reason for omission. Check distinctive phrases against the rendered text before delivery.

## Match the photographs

Prefer an existing private photo index, originals or an authorized album. Use capture dates and album dates, flag conflicts, and ignore download times. Keep an unknown date blank. Use a local contact sheet to review candidate photos and remove duplicates. Never invent a missing event or substitute a generated likeness.

Choose one or two photos per story group when appropriate. Start with the event or month, then consider nearby dates. Review the actual scene, age, expression, usable resolution and crop. A close date alone does not prove the event. State any material mismatch. For different gifts, rotate equally suitable shots while keeping the approved stories and requested cover portraits. Track reuse by photo ID, including alternate encodings.

The optional helper uses Python 3.9+ and the standard library. Resolve its path relative to this SKILL.md. It accepts an optional UTF-8 CSV with date and file columns. A blank photo date is allowed. Results rank by distance in days to the story date or month, with no preference within a month.

```sh
python3 timeline.py 2025-06 --birth 2023-06-12 --photos /path/to/photos/index.csv --limit 8
```

## Design and proof

- If the user wants options, make low-resolution pairs, each with a cover and the same representative inner page. Use real approved material where available. Show a numbered comparison at a consistent scale. Vary typography, layout, photo treatment and mood. If the user wants to choose, pause after the proofs.
- Keep each conversation together with a visibly larger gap between stories than between turns. Give the child's words a consistent distinct weight or type style in every edition. Keep speaker names clear without relying on color alone. Test a dense page, a short quote and a two-photo page at physical reading size.
- Keep the approved cover, photo and title together. Protect faces, page numbers and text from trim and binding. Use fonts that cover the source language. Add space or pages before shrinking type. Keep dates and speakers with their lines.
- Generate the actual requested files. Keep editable sources and a private table linking edition, story IDs, page, photo and crop. Distinguish PDF index, printed number and the editor's spread number. For a replacement, preserve unaffected content, rebuild dependent exports and check the changed page beside its previous version.
- Render every page. Inspect the sequence as thumbnails, then check all text and crops at readable scale. Compare the story list with the final pages of each edition, including repeated dates, removed passages, page breaks and the last quote. Report any unresolved issues.

## Hand off

Link the requested proofs, books, upload folders or vendor comparison. Identify the size, page count convention, copies, known costs and any unverified print constraints relevant to this task. Clearly separate saved drafts, cart items and placed orders. Keep private album links, credentials, GPS metadata and sensitive notes out of public examples and vendor searches.
