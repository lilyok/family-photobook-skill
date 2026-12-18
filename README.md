# Family Photobook for Codex

Turn dated notes and photos into a travel diary, a family yearbook or a collection of conversations. A single line about a day out is enough. Give each memory a date or a month, and Codex can match photos, design pages and find printers that deliver to your city.

**[Install](#install) · [Start a book](#start-a-book) · [Read the skill](skills/family-photobook/SKILL.md) · [Print checklist](skills/family-photobook/printing.md) · [Date helper](#try-the-date-helper)**

## Sample layouts

Each mockup pairs a cover with one inside page. The artwork is AI-generated and the entries are fictional. The same entries appear in the [sample notes](#start-a-book) below.

### By the Sea · Travel diary

A full-bleed cover and a single photograph give a two-sentence memory a whole page.

![By the Sea cover with a striped parasol beside a page dated 14 July 2025 showing two sandcastles and a short note about the tide.](by-the-sea.jpg)

### After the Curtain · Days out

An illustrated cover introduces the puppet that appears on the theatre page. The date, title and journal entry sit below the stage photograph.

![After the Curtain cover with a rabbit marionette beside a page dated 8 March 2025 about a puppet show.](after-the-curtain.jpg)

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

Put `notes.txt` and a `photos/` folder in a **private project**. Write in the language you want to keep. A heading can cover several entries. Leave a blank line between separate memories.

```text
8 March 2025
The rabbit lost an ear during the bow. We clapped until it came back.

14 July 2025
We built two castles before lunch. By sunset the sea had taken one back.

August 2025
Took the ferry to the island for the first time.

Picked blackberries on the walk home.
```

The two August notes share a month. Their exact days can stay unknown. Try this prompt to turn a file like this into a book.

```text
$family-photobook Use notes.txt and photos/ to make an A4 portrait yearbook.
Keep my wording. Group the entries by month and choose one or two photos
close to each event. Show six design options at low resolution, each with
a cover and the same inside page. Wait for me to choose.
```

### Mix notes and conversations

You can also include quotes or dialogue alongside ordinary notes.

```text
June 2025
The first rainy walk in the new boots.

M: My boots are thirsty.
P: How can you tell?
M: They keep finding puddles.
```

For this example, add “M means Max and P means Pat. Emphasize Max's words.” The opening sentence stays a journal entry. Include a birth date only if you want ages in the book.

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
python3 skills/family-photobook/timeline.py 2025-06
```

Use the month alone to rank pictures with `--photos`. To add ages, include `--birth 2023-06-12`. With that birth date, June spans **23 to 24 completed months**. An exact story date such as `2025-06-11` gives 23. For a birthday on a missing calendar day, the helper uses the last day of that month.

Save this fictional example as a UTF-8 file called `index.csv` to try photo matching.

```csv
file,date
photos/puddle.jpg,2025-06-09
photos/sunset.jpg,2025-07-01
photos/unknown.jpg,
```

```sh
python3 skills/family-photobook/timeline.py 2025-06 --photos index.csv --limit 8
```

Photos inside the month tie at zero days. July 1 is one day away. Blank dates are counted and skipped. The helper reads the index only. Codex still needs to inspect the actual photos for relevance and print quality.

Run `python3 -B -m unittest -v` from the repository root for the offline tests.

## Privacy

Keep private photos, notes, indexes, vendor orders and album links outside this public repository. Use only the finished pages needed by the chosen printer. Check exported images for location metadata before sharing. All names, quotes and dates in the examples are fictional.
