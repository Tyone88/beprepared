# [Client]: final goal and checklist

Paste this as the section `## Final goal and checklist` on the client's workboard note, and post it to the task tracker card as a comment. Replace every [bracket]. Until the account lead approves it, head the section `## Final goal and checklist (draft, waiting on the account lead)`.

**Final goal:** [One sentence. What "fully working" means for this client, how it is measured, who on their side signs it off, and by when or after what trigger. Same end state in Mode A and Mode B.]
**Approved by:** [name, date, their words or the message id]
**Mode:** [A: work checklist] or [B: path to the work checklist]
**Owner:** [account lead] · **Support:** [teammate] · **Working session:** [name] · **Task tracker:** [card id]
**Last checked:** [YYYY-MM-DD HH:MM, by whom] · **Done:** [x of y]

Item format, one line each:
`- [ ] [Achievable, written as an outcome] | owner: [name] | evidence: [what proves it] | due: [date or trigger]`
Done: tick the box and swap the due field for the date, `- [x] [Achievable] | owner: [name] | evidence: [proof] | done [YYYY-MM-DD]`
Blocked: `- [ ] ... | BLOCKED: [the one blocker, and who clears it]`
Client-owned items start with `CLIENT:` so they are easy to chase.
Asked: on a client item, add `| asked: YYYY-MM-DD` on the day we ask them for it. The daily check (`scripts/checklist_check.py`) never chases before the due date. After it, the check counts the wait from the asked date (from the due date when there is none) and flags a chase after 3 working days.
Write every date in `due`, `asked` and `done` as YYYY-MM-DD, with any note after it, so the check can read it. A trigger with no date ("after the approval") is fine until a date exists.

## Phase 1: [name, for example "Ready to start"]

- [x] CLIENT: NDA signed | owner: CLIENT [name] | evidence: signed NDA, [file path] | done [YYYY-MM-DD]
- [ ] CLIENT: [Achievable] | owner: CLIENT [name] | evidence: [proof] | asked: [YYYY-MM-DD] | due: [date or trigger]
- [ ] [Achievable] | owner: [name] | evidence: [proof] | due: [date or trigger]

## Phase 2: [name]

- [ ] [Achievable] | owner: [name] | evidence: [proof] | due: [date or trigger]

## Final goal met

- [ ] [The final goal, word for word] | owner: [who signs on their side] | evidence: [signed result, message id] | due: [date or trigger]

---

## Standard Mode B items (path to the work checklist)

Keep the ones that apply, in this order, and drop or archive the rest with a reason. In Mode A, start with the ones not done yet, then add the work items listed in SKILL.md step 3. In Mode B the last path item is "Work checklist written"; the "Final goal met" line stays at the bottom, and the work items go in between once they are written.

- [ ] CLIENT: written data and access approval signed, naming people, data, storage, method, AI providers and location | owner: CLIENT [name] | evidence: signed approval | due: [trigger]
- [ ] CLIENT: named contacts in writing (decision maker, day-to-day, each department lead, tech contact) | owner: CLIENT [name] | evidence: message id | due: [date]
- [ ] First calls held and notes logged | owner: [account lead] | evidence: meeting notes path, task tracker comment | due: [date]
- [ ] Success measure and baseline agreed with the person who signs the number | owner: [account lead] with CLIENT [name] | evidence: email or signed baseline | due: [trigger]
- [ ] Access or sandbox set up and tested read-only | owner: CLIENT tech contact, then the working session | evidence: test log | due: [trigger]
- [ ] Mechanism chosen: what we build, where it runs, who uses it | owner: [account lead] | evidence: their ruling, in their words | due: [trigger]
- [ ] Commercial shape and figures set | owner: [account lead] | evidence: their ruling | due: [trigger]
- [ ] Lawyer check (large deals; we use USD 10,000 as the line) | owner: [account lead] | evidence: lawyer's note | due: before signing
- [ ] Review or readout date set | owner: [account lead] | evidence: their ruling | due: [trigger]
- [ ] CLIENT: deposit cleared (no build before the deposit clears) | owner: CLIENT finance | evidence: bank receipt | due: before build
- [ ] Work checklist written (Mode A) and approved by the account lead | owner: the working session, then [account lead] | evidence: workboard section updated, their OK | due: once the items above are done

## Archived

[Dropped items, each with the date and the reason. Never delete.]
