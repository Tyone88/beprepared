---
name: beprepared
description: Gets a client job ready before the work starts. Use once an NDA is signed and work is about to begin (a new client, a new phase or a new department), or when someone says "beprepared", "be prepared", "baseline pack" or "get the team ready for this client". Builds the client's baseline pack for the team (briefing, strategy and a learning model in plain lessons), sets one final goal, writes the checklist of achievables that gets there, and keeps that checklist tracked every day until the client is fully working. If nobody knows yet how the work will run, the first checklist is the path to that point. Also use for any client found with work under way and no checklist.
---

# Be prepared

Once an NDA is signed and work is about to begin, the job gets a final goal and a checklist of achievables. If we don't know yet exactly how the work will run, the checklist is the path to the point where we can write the work checklist. Every client with work under way always has a checklist, and we track it every day.

Every client job gets three things:

1. **A baseline pack** (A4 PDF and HTML, internal only). Part 1 is the briefing: the job, the people, how we got here and our strategy. Part 2 is the learning model: short lessons that teach the team how the client's business and our method work, from the basics up.
2. **One final goal and a checklist of achievables** that gets us there. They sit inside the pack and live on the client's workboard note and task tracker card.
3. **Tracking that never stops.** The client's working session updates the checklist the day anything moves, and the coordinator checks every client's checklist daily with `scripts/checklist_check.py`.

Roles used below. **The account lead** owns the client and approves the goal, the checklist and the pack. **A teammate** is whoever the pack is written for. **The client's working session** is the Claude Code chat or agent doing this client's work. **The coordinator** is the person or scheduled agent that runs the daily check. README.md maps them in a table.

## When to run it

- An NDA is signed and work is about to begin, for a new client, a new phase or a new department.
- The account lead asks for it, or for a pack to bring a teammate up to speed.
- The coordinator or a working session finds a client with work under way and no final goal or checklist. Then run at least steps 3, 4, 10 and 11 (the account lead approves the goal and checklist).
- Not for cold prospects before an NDA. That is outreach work.

## Hard rules

- **The account lead sees it first.** The pack goes to a teammate only on the account lead's word, and only to an internal address. Agents draft. A person sends anything that reaches the client.
- **Confidentiality.** Read the NDA's confidentiality clause before you write a line. The pack stays on your own machines and in your own mail. Never publish it, and never put it in a shared workspace tool, a client project space or any outside AI tool. Call notes go into internal packs only where the account lead has allowed it for that client. If there is no ruling, ask first. Real client data (invoices, ledgers, prices, supplier terms, costs) never goes in before the client's written data approval.
- **Real numbers only from the record.** Deal figures come from signed contracts or your pipeline record. Fee figures appear only once the account lead has set them. Worked examples use made-up numbers, each marked SYNTHETIC.
- **Live state before writing.** Check the client mail thread, the task tracker card and the workboard note the same day. Never write "where we are" from memory.
- **House style.** Run a plain-writing pass (for example a humanizer skill). No em or en dashes, no exclamation marks. Say "AI agent" or "assistant". Write in the team voice ("we", "our team"). Never name another client. Quote client words exactly and mark them as transcript wording.
- **Your own rules still hold.** This skill raises the standard of preparation. It never widens anyone's permissions.

## Steps

### 1. Start gate

Optional: if your team uses a skill that raises the bar on a task, run it first. Name the COMPANY, the OWNER, the DEAL or JOB, and the PHASE. Find the client folder (for example `clients/<client>/`), the workboard note, the task tracker card, the client mail thread, the meeting notes and the signed documents (NDA, MSA, orders). Search before you create anything.

### 2. Read the raw sources, newest first

Pull out:
- Who's who: name, role, and what each person means for this job. Include our own people and the client's working session.
- A dated timeline from first contact to today.
- Their systems and where our work would sit.
- Their own words from transcripts, marked as machine transcripts.
- What we offered in writing, with dates.
- The account lead's rulings, in their exact words.

### 3. Set the final goal and pick the mode

**Final goal.** One sentence: what "fully working" means for this client, how it is measured, who on their side signs it off, and the date or trigger. Shape: "Find one change that saves real cash, prove it on the client's own numbers, and get their Finance team to sign the result at the readout." The final goal always names the end state, fully working, in both modes. The account lead approves it in step 11. Until then, the workboard section is headed `## Final goal and checklist (draft, waiting on the account lead)`.

**Mode A, the work checklist.** We know what we will build or do, how it runs and how it is measured. Write the work checklist now. Start with the gate items from the Mode B list that are not done yet (deposit, data approval, named contacts, success measure and baseline, lawyer check). Then add the work items as outcomes:
- each deliverable built and tested on the client's own sample;
- the client's acceptance test passed;
- live, on the account lead's written go-ahead for that release;
- the measurement window run, with the client's numbers;
- the result signed by the person named in the final goal.

**Mode B, the path checklist.** We don't know the mechanism yet: no agreed scope, no access, no named contacts or no agreed measure. Write the checklist that gets us to the point where the work checklist can be written. Its last path item is always "Work checklist written (Mode A) and approved by the account lead". The "Final goal met" line stays at the bottom as the destination, and once the work checklist is written its items go in between. Standard Mode B items, keep the ones that apply:
- NDA signed (date and file).
- Written data and access approval naming the people, data, storage, method, AI providers and location.
- Named contacts: decision maker, day-to-day contact, each department lead, tech contact.
- First calls held, notes logged.
- Success measure and baseline agreed with the person who signs the number.
- Access or sandbox set up and tested read-only.
- Mechanism chosen: what we build, where it runs, who uses it.
- Commercial shape and figures set by the account lead. A lawyer checks large deals (we use USD 10,000 as the line).
- Review or readout date set by the account lead.
- Deposit cleared: no build before the deposit clears.

### 4. Write the checklist

Use `templates/checklist-template.md`. Each item is an achievable: an outcome you can prove, not an activity. Each one carries:
- **Owner:** the account lead, a teammate, the client's working session, or a named person at the client.
- **Evidence of done:** a message id or link, a signed file, a path, a task tracker comment.
- **Due date or trigger.** Dates as YYYY-MM-DD, so the daily check can read them.
- **Asked date** on client items: `asked: YYYY-MM-DD`, the day we asked them. The daily check never chases before the due date. After it, the check flags a chase once more than 3 working days have passed since the asked date (or since the due date when there is no asked date).
- **Status:** open, done (with date and evidence) or blocked (with the one blocker, written `BLOCKED:`).

Group items by phase. Start client-owned items with `CLIENT:`: they are what we chase.

### 5. Write the pack

Start from `templates/pack-template.html` and replace every [bracket].

**Part 1, the briefing**
1. The short version: who, what we offered, the job, the finish, today.
2. Final goal and checklist status: the goal, the mode in plain words, how many items are done, the next three, and a "what we have done so far" table of our own outputs (date, what, where it is).
3. Who's who.
4. How we got here: the timeline, then one box on what the timeline tells us.
5. What they run today, with a systems diagram.
6. What they have told us, with the transcript caveat.
7. The departments (or areas) we start with. A newcomer can't follow the job without knowing what each department does, so this section teaches it. Open with a flow diagram of one unit of work (one order, one invoice) showing which department owns each step. Then, for each department: what it does in plain words; who we meet and what their title tells us; how one unit of work runs through it, with where each step is recorded marked "to confirm"; where value or material leaks; what we do in the first two weeks; the answers we could give at the readout (always including "no change"); and a "listen for" box for that department's call. Close with one box on how the departments fit together. Mark anything inferred from a job title or public source as such.
8. Our strategy: four to six principles, each grounded in something they said or something that went wrong before.
9. What we will probably recommend: candidates, not promises.
10. How we get paid. No figures unless the account lead has set them. No build before the deposit clears. A lawyer checks large deals (we use USD 10,000 as the line).
11. The plan: a chevron diagram and a table.
12. The full checklist.
13. Rules for calls and email: what is on the record, what never gets said, what never goes into an AI tool, and the reason behind any rule a newcomer could misread.

**Part 2, the learning model.** Four to six lessons, read in order. Teach the mechanics the client's money moves on and the methods we will use to prove a result. Each lesson has:
- "After this lesson you can..." in one line.
- A plain explanation from the basics.
- One diagram.
- One worked example with SYNTHETIC numbers.
- A "Listen for" box: what to listen for on the calls.

Then the glossary ("Words you will hear", including every department term from section 7 and both modes), 12 to 14 check-yourself questions (at least two on the departments) on their own page, the answers on their own page, where to read more, and a sources line with check dates.

### 6. Check the maths

Recompute every worked example with a script before it goes in. State every timing assumption in the pack: which day each payment happens and what "today's money" means. On our first pack the blind tester could not reproduce a present value table until the pack said when each payment was made.

### 7. Writing pass

Run a plain-writing pass (for example a humanizer skill) on the visible text and fix what it names. Then check the HTML for em dashes, en dashes and exclamation marks (render.sh counts them). The count must be 0.

### 8. Render and look

`bash ~/.claude/skills/beprepared/scripts/render.sh <pack.html>` writes the PDF next to the HTML and prints the page count, the dash and exclamation check, and any unfilled [brackets]. It needs Chrome or Chromium (see README.md). Read every page as an image. Fix orphan headings, half-filled pages left by forced breaks, and SVG text that overflows or overlaps.

### 9. Outside judge: the blind test

Follow `references/blind-test.md`. A fresh subagent reads only the pack's text and answers 12 held-out questions (not the self-check ones), quoting the line each answer comes from. Grade the answers against the source files. **Pass = 12 of 12.** Then fix every unclear spot it reports and render again. Never grade the pack yourself.

### 10. Put the checklist live

- Workboard note: add or update the section `## Final goal and checklist` (checkbox lines from the template) and a changelog line.
- Task tracker card: post the final goal and checklist as a comment, then read it back. Some connectors fail without telling you.
- Clients list: add the client's notes folder name and working session to the list the daily check reads (see `examples/clients.txt`).
- Team log, if you keep one: one line.

### 11. Show the account lead

Put the PDF in front of the account lead (attach it, or use your setup's send-file tool). In the same message, ask them to approve the final goal and the checklist, then ask one question: "Send the pack to <name>?" When they approve, drop "(draft, waiting on the account lead)" from the workboard heading and fill in `**Approved by:**`. On their yes:
1. If your notes folder path has emoji or unusual characters, copy the PDF to a plain path first. Some mail tools can't attach from those paths.
2. Send it, or have the account lead send it, to the internal address only.
3. Read the sent message back.
4. Log it on the workboard note, the task tracker card and your team log.

The email tells the reader to keep the pack on their machine and out of any AI tool.

## Tracking and monitoring (always on)

- **Where it lives.** The task tracker owns the live owner, status and due date. The workboard section `## Final goal and checklist` holds the checklist, and each change gets posted to the task tracker card as a comment.
- **Who updates it.** The client's working session ticks or adds items the same day anything moves (an email, a call, a signature, a file), with the evidence, a fresh `**Last checked:**` date and a changelog line. If the client has no working session yet, the session that ran beprepared keeps the checklist and asks the coordinator to name one.
- **Who watches it.** Every working day the coordinator runs `python3 scripts/checklist_check.py --notes <notes folder> --clients <clients list>`. It reads only and flags:
  - NO CHECKLIST: work under way and no checklist section, or no notes folder for the client;
  - NOT APPROVED: a draft heading, or an `**Approved by:**` line that is empty, a placeholder, or says not yet, pending or waiting;
  - STALE: `**Last checked:**` missing or more than 3 working days ago;
  - PAST DUE: an open item whose due date has passed;
  - CHASE: a client-owned item past its due date and waiting more than 3 working days since its asked date (else its due date); a chase draft goes to the account lead;
  - NO EVIDENCE: a ticked item with no proof;
  - BLOCKED: an open item marked BLOCKED.

  Flags go into the coordinator's daily round, and the coordinator decides what reaches the account lead.
- **When the final goal is met.** Tick it with evidence. Then set the next phase's final goal and checklist, or move the checklist under `## Archived` when the client work ends and comment the client's line out of the clients list with `#`.
- **Never delete.** Done items stay ticked. Dropped items move under `## Archived` with the reason and the date.

## Files in this skill

- `templates/pack-template.html`: the pack layout (A4, light document colours, Montserrat), every section with [bracket] placeholders, plus diagram patterns.
- `templates/checklist-template.md`: the final goal and checklist format, with the standard Mode B items.
- `scripts/render.sh`: HTML to A4 PDF with headless Chrome or Chromium, then the page count and the dash, exclamation and bracket checks.
- `scripts/checklist_check.py`: the daily check. Reads only, standard library only.
- `references/blind-test.md`: the blind test prompt and the pass rule.
- `examples/clients.txt`: a sample clients list for the daily check.

## Example

The first pack built this way was 20 pages and passed the blind test 12 of 12.

## Changelog

- 2026-11-26: First public version.
