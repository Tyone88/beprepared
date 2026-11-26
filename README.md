# beprepared

A Claude Code skill that gets a client job ready before the work starts. Once an NDA is signed and work is about to begin, it builds a baseline pack that brings a teammate up to speed, sets one final goal, and writes a checklist of achievables that gets you there. Then it keeps that checklist tracked every day until the client is fully working.

We built it for our own client work and share it as it is.

## What you get

- **A baseline pack.** An A4 PDF (and the HTML behind it) for your team, never for the client. Part 1 is the briefing: the job, the people, how you got here, the departments you start with, what you have done so far and your strategy. Part 2 is a learning model: short plain lessons, each with a diagram, a worked example and what to listen for on calls, then a glossary and 12 check questions.
- **One final goal.** One sentence: what "fully working" means for this client, how it is measured and who signs it off.
- **A checklist of achievables.** Outcomes, each with an owner, evidence, a due date and, for client items, the date you asked. Mode A is the work checklist, for when you know how the work will run. Mode B is the path to that point, for when you don't yet.
- **A daily check.** `scripts/checklist_check.py` reads every client's checklist and flags what needs attention. It reads only and never writes.

Before the pack goes to anyone, it passes a blind test: a fresh agent reads only the pack and must answer 12 new questions, 12 of 12.

## Install

```bash
git clone https://github.com/Tyone88/beprepared.git ~/.claude/skills/beprepared
```

Then type `/beprepared` in Claude Code, or say "get the team ready for this client".

## The daily check

Keep one notes folder with one subfolder per client. Each client's workboard note (any `.md` file in that subfolder) holds the section `## Final goal and checklist`, written from `templates/checklist-template.md`. List the clients with work under way in a text file like `examples/clients.txt`, then run:

```bash
python3 scripts/checklist_check.py --notes path/to/clients --clients examples/clients.txt
```

Add `--today YYYY-MM-DD` to check as of another day. It needs Python 3.7 or newer and nothing outside the standard library. It prints one block per client and a last SUMMARY line, so a scheduled agent or a cron job can run it and pass the flags on.

| Flag | When it fires |
| --- | --- |
| NO CHECKLIST | Work under way and no checklist section, or no notes folder for the client |
| NOT APPROVED | A draft heading, or an `**Approved by:**` line that is empty, a placeholder, or says not yet, pending or waiting |
| STALE | `**Last checked:**` missing or more than 3 working days ago |
| PAST DUE | An open item whose due date has passed |
| CHASE | A client item past its due date and waiting more than 3 working days since you asked (or since the due date). Never before the due date |
| NO EVIDENCE | A ticked item with no proof |
| BLOCKED | An open item marked BLOCKED |

## Rendering the PDF

`bash scripts/render.sh pack.html` writes `pack.pdf` next to the HTML, then prints the page count and counts em dashes, en dashes, exclamation marks and unfilled [brackets]. It needs python3 and a Chromium-based browser that can print headless. It looks, in order, for:

1. the binary in `$CHROME`, if you set it;
2. Playwright's headless shell, in `~/Library/Caches/ms-playwright` (macOS) or `~/.cache/ms-playwright` (Linux);
3. Google Chrome or Chromium in `/Applications` (macOS);
4. `chrome-headless-shell`, `chromium`, `chromium-browser`, `google-chrome` or `google-chrome-stable` on your PATH.

The simplest setup is `npx playwright install chromium`, or point `CHROME` at any Chrome or Chromium binary. The browser runs with a throwaway profile, so your own profile is never touched. The template loads Montserrat from Google Fonts, so render with a network connection, or the PDF falls back to Arial.

## Roles

The skill talks about roles, not people or products. Map them to your own:

| In the skill | What it means |
| --- | --- |
| the account lead | The person who owns the client and approves the goal, the checklist and the pack |
| a teammate | Whoever the pack is written for |
| the client's working session | The Claude Code chat or agent doing this client's work |
| the coordinator | The person or scheduled agent that runs the daily check and decides what reaches the account lead |
| your task tracker | Wherever live owners, status and due dates are kept (any tracker with cards and comments) |
| the client's workboard note | One markdown note per client, in any notes app |
| the client mail thread | Your email thread with the client |
| meeting notes | Your call notes or transcripts |

Three rules we keep and suggest you keep too: agents draft and a person sends anything that reaches the client; no build before the deposit clears; a lawyer checks large deals (we use USD 10,000 as the line).

## Licence

MIT. See `LICENSE`.

Made by the Aion Development Partners team · aiondevs.io
