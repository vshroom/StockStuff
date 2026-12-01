---
name: capture
description: File anything the owner throws at the lab - a strategy idea, a link or article, a file dropped in raw/, a market observation, a decision, a spend - into the right wiki page in seconds, without evaluating it. Use when the owner says "I have an idea", "note this", "remember", pastes a link, or when raw/ has files waiting.
---

# Capture

Fast, no judgment. File it, confirm in one line, get back to what the owner was
doing. Turning an idea into a strategy is a separate step (`new-strategy`).

## Route it

| It is... | It goes to |
|---|---|
| a strategy idea | one row in the Inbox of `wiki/pipeline.md`: date, one line, source |
| an idea we already have (check the pipeline and the Graveyard) | no duplicate: add the new angle to that strategy's page or row, and say which one it matched |
| evidence about an existing strategy (a paper, a chart, a stat) | that strategy page's Notes, with source and date |
| an observation about today's market or the bot | today's `wiki/journal/` page if one exists, else a note in `wiki/status.md` for the next `daily-review` |
| a decision the owner just made | `wiki/decisions.md`, with the why |
| a lesson from something that went wrong | `wiki/traps.md`, under "Paid for" |
| money spent (data, APIs) | `wiki/ledger.md`, "Real money spent", with a "cancel if" for subscriptions |
| a new term | `wiki/glossary.md` |
| a link or file with no clear home | save it in `raw/` so it shows as waiting |

## Files waiting in raw/

1. Read the whole file.
2. File what matters using the table above, citing it as `raw/filed/YYYY-MM/<name>`.
3. Move it to `raw/filed/YYYY-MM/`. Never edit a source.

## Rules

- No scoring or critique during capture unless asked. Reply: "Captured to the inbox: <one line>."
- If it matches a KILLED strategy in `wiki/decisions.md`, capture anyway and
  mention the old decision in one line.
- No `wiki/log.md` entry per capture; the session wrap-up covers it.
