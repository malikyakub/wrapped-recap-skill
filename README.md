# Wrapped Recap (Claude Wrapped)

A Claude skill that turns what Claude knows about a person into a personal recap: a tap-through flip card in business card shape, plus a styled PDF.

Works for any profession: teachers, nurses, designers, lawyers, founders, drivers, students, developers.

**Concept by Malik Yakub. Built with Claude.**

## What you get

- A flip card (3.5 x 2 ratio). The first face is only a quote. Each tap reveals the next step: top character, the next four characters, superpower and weakness, top projects, tools and skills, a story timeline of the year, awards, signature move, roast and toast, tier, a note from Claude, a shareable tagline, and a recap with a Download PDF button.
- A styled PDF with one page per step, credit included.
- Honest by design: every step needs real evidence, steps without evidence are skipped, and the tier bars are labeled as an estimate.

## Install

1. Download `wrapped-recap.skill` from this repo.
2. In Claude on the web, open the skills or plugins upload page and upload the file. Your organization must allow custom skills.
3. Start a new chat and say "Claude Wrapped".

Note: skill names cannot contain the word "claude", which is why the skill is called `wrapped-recap`.

## Build the PDF yourself (optional)

```
pip install -r requirements.txt
python make_pdf.py example-data.json my_wrapped.pdf
```

`example-data.json` is a fictional person. Replace it with your own data, following `data-schema.md`.

## Files

In this repo the files sit side by side so they are easy to browse. Inside the `.skill` file they sit in folders:

| In this repo | Inside the skill folder `wrapped-recap/` |
| --- | --- |
| SKILL.md | SKILL.md |
| flip-card.html | assets/flip-card.html |
| example-data.json | assets/example-data.json |
| make_pdf.py | scripts/make_pdf.py |
| data-schema.md | references/data-schema.md |

## Privacy

The skill only uses what the person shares or what Claude already has access to for that person. It leaves out sensitive details and asks before printing contact information.

## License

MIT. Keep the copyright notice and the credit line.
