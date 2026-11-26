# The blind test (outside judge)

Never grade the pack yourself. A fresh agent that knows nothing about the client reads only the pack and answers questions it has not seen. If the pack can't teach a stranger, it can't teach the team.

## 1. Make the text copy

Strip the HTML to plain text in a scratch folder (diagrams become `[DIAGRAM]`):

```bash
python3 -I -c "
import re,html,sys
s=open(sys.argv[1],encoding='utf-8').read()
s=re.sub(r'<style.*?</style>','',s,flags=re.S)
s=re.sub(r'<svg.*?</svg>','[DIAGRAM]',s,flags=re.S)
s=re.sub(r'<(p|li|h1|h2|h3|tr|div|td|th)[^>]*>','\n',s)
t=html.unescape(re.sub(r'<[^>]+>','',s))
open(sys.argv[2],'w').write(re.sub(r'\n\s*\n+','\n',t))
" "<pack.html>" "<scratch>/pack_text.txt"
```

## 2. Write 12 held-out questions

They must not repeat the pack's own check-yourself questions. Write the answer to each from the source files first, so you can grade. Cover:
- two on people (who someone is and which call or task they are on);
- two on the final goal and the checklist (what "fully working" means, what is blocking the next item, who owns it);
- one on confidentiality (where the data sits, who can log in, what never goes into an AI tool);
- one worked sum with new numbers, using the pack's method;
- two "why" questions on the worked example (why an option wins or loses);
- two on terms from the glossary or lessons;
- one on money (the shape of the quote, who sets the figures);
- one on the next step right now (who is waiting on whom).

## 3. Run the subagent

Use the Agent tool (general-purpose), with this prompt:

> You are testing a training pack the way a new team member would use it. You know nothing about this company or project beyond what the pack says.
> Read ONLY this one file: <scratch>/pack_text.txt
> Rules: do not open any other file, search the disk, or use the web or any other tool. The pack is confidential and stays local. Answer each question only from the pack. If the pack does not give the answer, write "NOT IN PACK" and say what is missing. Do not guess. For each answer, quote the short pack line it comes from (under 20 words). For the maths question, show the working.
> Questions: <the 12 questions>
> After the answers, add up to 5 lines on anything that confused you or read as unclear to a newcomer (a term used before it is explained, a number that seems inconsistent, a step that is hard to follow). Quote the line. Keep the whole reply under 600 words.

## 4. Grade and fix

- Grade each answer against your source-file answers. **Pass = 12 of 12.** Any wrong or "NOT IN PACK" answer means the pack has a gap: fix the pack, not the question.
- Fix every unclear spot the tester lists, even when all 12 pass. On our first pack it found an unstated timing assumption, a term used only in an answer, an unexplained source, an undefined "full access" and a claim our files did not back.
- Render again and look at the changed pages.
- Report the score and the fixes to the account lead in one line.
