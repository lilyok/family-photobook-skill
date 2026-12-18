# Family Photobook for Codex

Turn a folder of photos and a running list of things a child said into a book grandparents can read. Keep the original words, pair each story with photos from the same period and compare printers that deliver to the recipient's city.

**[Read the skill](skills/family-photobook/SKILL.md) · [See the print checklist](skills/family-photobook/printing.md) · [Try the date helper](#try-the-date-helper)**

## Install

Choose one method. The skill folder is [skills/family-photobook](skills/family-photobook).

### Ask Codex to install it

Paste this into Codex to install for your account.

```text
$skill-installer Install the skill at https://github.com/lilyok/family-photobook-skill/tree/main/skills/family-photobook
```

### Install in one project

Run these commands in the root of your private book project with Git and a POSIX shell. The copy step skips an existing installation.

```sh
git clone --depth 1 https://github.com/lilyok/family-photobook-skill.git
mkdir -p .agents/skills
test -e .agents/skills/family-photobook || cp -R family-photobook-skill/skills/family-photobook .agents/skills/
```

Open the project in Codex and type `$family-photobook`. If it does not appear, restart Codex. See the [official skill instructions](https://developers.openai.com/codex/skills/) for discovery and installation locations.

## Start a book

Put your notes and photos in a **private working folder**. Give Codex the paths, speaker key and any exclusions. A birth date is useful for exact ages. Keep the original language even when the instructions are in English.

```text
$family-photobook Use notes.txt and photos/ to design an A4 portrait gift.
M means Max and P means Pat. Max was born on 12 June 2023.
A heading applies to every following exchange until the next heading.
Show six low-resolution options, each with a cover and the same inner page.
Emphasize Max's words and separate conversations. Wait for my selection.
```

For example, a short notes file could contain two separate exchanges under one heading.

```text
June 2025
P: Where does the sun go at night?
M: To charge.

M: My boots are thirsty.
P: How can you tell?
M: They keep finding puddles.
```

A good proof keeps both conversations separate, expands the names and says “Max turned two on June 12” or simply “June 2025”. The exact days of these conversations are unknown.

### Make several gifts

> $family-photobook Finish designs 1, 3 and 5. Keep the same stories and use different photos from the same month where possible. Make one PDF per edition, check every page and tell me which print settings still depend on the supplier.

### Find a printer without uploading anything

> $family-photobook Compare a color booklet and a hardcover photobook delivered to Porto, Portugal. I have three different designs with 28 interior pages each, one copy per design. Prefer PDF upload. Include delivery, taxes, arrival estimates and direct sources. Keep the total under EUR 100. Research only.

### Adapt a finished book

> $family-photobook The chosen editor accepts only photos. Use its attached template to export numbered JPEG pages and a cover from edition 3. Check the margins, first spread and page order. Keep the PDF. Stop before upload.

You can start at any stage. Codex needs access to your chosen files and a suitable renderer for PDF work. Current price research requires web access. Vendor editing requires access to the service and your permission to upload. Preparing a cart does not authorize checkout.

## Try the date helper

The optional [Python helper](skills/family-photobook/timeline.py) runs offline with Python 3.9+ and no extra packages. Run this from the repository root.

```sh
python3 skills/family-photobook/timeline.py 2025-06 --birth 2023-06-12
```

The result spans **23 to 24 completed months**. An exact story date such as `2025-06-11` gives 23. For a birthday on a missing calendar day, the helper uses the last day of that month.

To rank photos, add `--photos /path/to/index.csv --limit 8`. Use a UTF-8 CSV like this fictional example.

```csv
file,date
photos/puddle.jpg,2025-06-09
photos/sunset.jpg,2025-07-01
photos/unknown.jpg,
```

Photos inside the month tie at zero days. July 1 is one day away. Blank dates are counted and skipped. The helper reads the index only. Codex still needs to inspect the actual photos for relevance and print quality.

Run `python3 -B -m unittest -v` from the repository root for the offline tests.

## Privacy

Keep private photos, notes, indexes, vendor orders and album links outside this public repository. Use only the finished pages needed by the chosen printer. Check exported images for location metadata before sharing. All names, quotes and dates in the examples are fictional.
