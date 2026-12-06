---
name: wrapped-recap
description: Build a personal "Claude Wrapped" for any professional (teachers, nurses, designers, lawyers, founders, drivers, students, developers, anyone) with a tap-through flip card in business card shape that turns what Claude knows about the person into characters (a top character plus the next four), top projects, a growth timeline, awards, a tier, a note from Claude and a shareable tagline, plus a styled PDF to download. Use this whenever the user says "Claude Wrapped", "wrap my year", "wrap my Claude usage", "turn my life or work into characters", "what characters am I", "my Claude recap" or "year in review with Claude", even if they do not say "flip card" or "PDF".
---

# Claude Wrapped

Concept created by Malik Yakub. Built with Claude. Keep this credit on every output (the PDF script adds it automatically).

The output is one fixed-size flip card (3.5 x 2 business card ratio). The first face shows only a quote. Each tap flips to the next step. The last face has a Download PDF button. A styled PDF can be generated from the same data.

This skill is for ALL kinds of professionals, not only tech people. Never assume the person codes, has a "stack", or works at a startup. Use their own field's words.

## Workflow

1. **Gather evidence** from, in order: saved memory and profile, the current chat, past chat search if available, connected apps the person has turned on. If there is little to work with, ask for a short bio (role, 3 to 5 things they work on, one goal) and build only from that. Ask one question at a time.
2. **Draft the data object** following `references/data-schema.md`. Every item must be backed by a real fact. If there is no evidence for a step, leave that field out: the card skips the step. Never invent facts, dates, numbers or achievements.
3. **Render the flip card** with the Visualizer: load the visualizer `read_me` module for mockup silently, copy `assets/flip-card.html`, replace `__DATA_JSON__` with the data object, and show it with `show_widget`. Do not narrate the setup. Before it, one short sentence. After it, one or two lines asking whether any step feels off.
4. **PDF**: when the person taps Download PDF or asks for the PDF, write the data object to a JSON file and run `python scripts/make_pdf.py data.json /mnt/user-data/outputs/<name>_claude_wrapped.pdf`, check the pages by rendering a few to images, then call `present_files`. If the Visualizer is not available, skip the card and give the PDF only.
5. **Iterate** on feedback. When the person corrects one point, update that point only. A comment on one step is not approval or rejection of the others.

`assets/example-data.json` is a complete example. Use it to see tone, length and structure, never copy its content for someone else.

## Period and story timeline

- Cover one period. Default to the current calendar year (for example 2026). If the person wants another range, or "all time", use that. Put it in `period`.
- The timeline step is a short story of the period: 3 to 6 real milestones, in order, from the opening of the story to the latest outcome. Highlight the latest one.
- A milestone is an outcome with a date: accepted, shipped, completed, launched, won, promoted, certified, reached a final round. Not an activity ("started learning", "continues working") and not a future event. Three solid milestones beat six padded ones.
- Every item must be backed by evidence and fall inside the period. If evidence for a date is missing, ask once or leave that item out. Never invent dates.
- The one allowed future item is the person's own stated goal, shown in the recap, not in the timeline.

## Rules for characters and wording

- The top character gets its own step. The next four characters (numbers 2 to 5) get one step right after it, one short trait each. Show fewer than four if the evidence is thin, never pad.
- Characters are roles or traits of the person, not projects or events. Fold projects into the role that owns them. Merge overlapping aspects.
- Names are common and recognizable (Full Stack Developer, Teacher, Nurse Practitioner, Brand Designer), never vague (Builder). No "The" at the start.
- Descriptions are one short, concrete sentence about how the person acts. No vague adjectives, no examples in brackets.
- Top projects follow the person's own stated ranking. If they never ranked them, say "ranked by how often they came up" and do not claim it is their priority. Never rank by file dates.
- Be accurate and a little playful, never flattering. The weakness and roast must be constructive and based on a real pattern. The toast must be real, not generic praise.
- The tier and its three bars are Claude's estimate. Use plain neutral bar labels that fit anyone (for example Pace, Versatility, Resourcefulness, Impact) and always keep the disclaimer. Never present them as measured.
- The tagline is plain, ready for LinkedIn or a bio, with no em dashes.
- Group labels for tools and skills come from the person's field (for example Clinical, Admin, Tools for a nurse; Design, Delivery, Software for a designer).

## Honesty about data

Claude cannot see message counts, peak hours, busiest days, longest chat or connector usage counts. Do not guess these. If the person wants them, ask them to upload their Claude data export, inspect the files, compute the numbers with a script, and only then add an optional "usage stats" face. Say clearly where numbers come from.

## Privacy

- Do not put sensitive details on the card unless the person gives them and asks for them: health, money, immigration, religion, politics, sexual orientation, family details, ID numbers.
- Contact details appear only if the person shared them for this purpose. Ask before printing them. If none, omit the contact lines. Never use another person's contact details.
- Other people in the person's life are named only if the person brings them in.

## Size limits (the card is fixed size, text must fit)

quote 75 chars; top character trait 55; next character name 22, trait 30, max 4; superpower and weakness title 28, sub 56; project title 24, sub 26, max 4; awards title 18, sub 26, max 4; timeline when 10, text 38, 3 to 6 items; signature line 55, proof 60; roast and toast 80; tier line 50, bar note 26; note 220; tagline 110. Shorten rather than overflow.

## Language

Reply in the person's language. The card text follows the language of the person's own writing. The PDF script falls back to DejaVu fonts for non-Latin text when installed.

## Keep replies short

Default to a few lines. Explain longer only when asked.
