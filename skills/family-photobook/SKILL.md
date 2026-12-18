---
name: family-photobook
description: Create travel diaries, family yearbooks and photo albums from dated notes and photos, with optional quotes or conversations. Design proofs and prepare printer-specific files. Use also to compare photobook or booklet printing with delivery to a chosen city, prepare photo-only uploads, or revise an existing album.
---

# Family photobook

Start at the stage the user needs. A printer search can use an existing PDF or a page estimate. A cover revision needs no new design round. If the user asks only to record instructions or wait for notes, stop there.

## Set the brief

- Reuse the conversation and private project files for the language, exclusions, photo sources, recipients, size, budget and deadline. A date or month and a short note can form a complete entry. Ask for a speaker key only when labels need decoding and a birth date only when ages matter.
- Distinguish **concepts**, **editions** and **copies**. Six concepts for three recipients can mean six preview pairs, three finished designs and one copy of each. Track these separately.
- Preserve the book's original language, spelling of names and the writer’s voice. Write to the user in their preferred language. Keep personal inputs and all generated books in the user's private workspace, outside the installed skill and any public repository.
- For printer research, production files or a vendor editor, read [Printing and delivery](printing.md). If a printer is already selected, get its template before layout.

## Build one story list

1. Accept brief notes, journal paragraphs, travel memories, milestones, standalone quotes and conversations in any combination. Give each entry a stable ID, source location, date or month, original text and inclusion status. Keep edits separate.
2. Keep prose as prose. A short observation can stand alone as a caption. Do not invent dialogue, events, feelings or extra details to fill space. When conversation labels are present, expand them at the start of turns using the supplied mapping. Flag unknown speakers. Keep surrounding narration separate.
3. Carry a date or month heading through subsequent entries until the next heading or a clear section boundary. Reset the day on a month heading. Keep blank-line and topic boundaries between memories. Resolve missing years from clear context only. Keep unresolved material visible for review.
4. Order by year and month. Sort precise dates where possible and keep the source order for ties and ambiguous positions. A month alone never supplies a day. Group by month with year and age where useful. Preserve uncertainty in milestone notes.
5. Only when ages are requested or relevant, calculate completed calendar months on each known date. For a month that crosses an age boundary, use the month alone, an age range or “turned X on [day]”. Never give every story the end-of-month age. Use the bundled [timeline helper](timeline.py) for checks. Localize units and inflections.
6. Track corrections once for all relevant editions. Record removals, restored entries and edition-specific overrides separately. Reconcile every source ID with a page or a documented reason for omission. Check distinctive phrases against the rendered text before delivery.

## Match the photographs

Prefer an existing private photo index, originals or an authorized album. Use capture dates and album dates, flag conflicts, and ignore download times. Keep an unknown date blank. Use a local contact sheet to review candidate photos and remove duplicates. Never invent a missing event or substitute a generated likeness.

Choose one or two photos per story group when appropriate. Start with the event or month, then consider nearby dates. Match the setting and activity first. A stage, ticket or programme may tell the story of a theatre visit better than a portrait taken that day. Check usable resolution, crop and any people shown. A close date alone does not prove the event. State any material mismatch. For different gifts, rotate equally suitable shots while keeping the approved stories and requested cover portraits. Track reuse by photo ID, including alternate encodings.

The optional helper uses Python 3.9+ and the standard library. Resolve its path relative to this SKILL.md. It accepts an optional UTF-8 CSV with date and file columns. A blank photo date is allowed. Results rank by distance in days to the story date or month, with no preference within a month.

```sh
python3 timeline.py 2025-06 --photos /path/to/photos/index.csv --limit 8
```

Add `--birth YYYY-MM-DD` for an optional age range in completed months.

## Design and proof

- If the user wants options, make low-resolution pairs, each with a cover and the same representative inner page. Use real approved material where available. Show a numbered comparison at a consistent scale. Vary typography, layout, photo treatment and mood. If the user wants to choose, pause after the proofs.
- For short notes, try a photo-led page with a date and caption. For a longer journal entry, give the text a comfortable column and use photos at natural breaks. Separate independent memories with whitespace, even when they share a date.
- For dialogue, keep each exchange together with a larger gap between conversations than between turns. Emphasize the featured speaker consistently across editions. Keep speaker names clear without relying on color alone. Test representative pages at physical reading size.
- Keep the approved cover, photo and title together. Protect faces, page numbers and text from trim and binding. Use fonts that cover the source language. Add space or pages before shrinking type. Keep dates and speakers with their lines.
- Generate the actual requested files. Keep editable sources and a private table linking edition, story IDs, page, photo and crop. Distinguish PDF index, printed number and the editor's spread number. For a replacement, preserve unaffected content, rebuild dependent exports and check the changed page beside its previous version.
- Render every page. Inspect the sequence as thumbnails, then check all text and crops at readable scale. Compare the story list with the final pages of each edition, including repeated dates, removed passages, page breaks and the last entry. Report any unresolved issues.

## Hand off

Link the requested proofs, books, upload folders or vendor comparison. Identify the size, page count convention, copies, known costs and any unverified print constraints relevant to this task. Clearly separate saved drafts, cart items and placed orders. Keep private album links, credentials, GPS metadata and sensitive notes out of public examples and vendor searches.
