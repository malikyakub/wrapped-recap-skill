# Data object for Claude Wrapped

One JSON object feeds both the flip card (`assets/flip-card.html`) and the PDF (`scripts/make_pdf.py`).
Any field may be left out. A step whose data is missing is skipped. The recap step is always added.

```json
{
  "name": "Full name as the person writes it",
  "period": "2026",
  "location": "City, Country (optional)",
  "quote": "One line that sums the person up",
  "character": {"name": "Top character", "trait": "One concrete sentence"},
  "characters": [{"name": "Second character", "trait": "Max 30 characters"}],
  "superpower": {"title": "...", "sub": "evidence"},
  "weakness": {"title": "...", "sub": "evidence"},
  "projects": {"label": "your own ranking", "items": [{"title": "...", "sub": "..."}]},
  "tools_label": "Your tools and skills",
  "tools": [{"group": "Group label from their field", "items": ["tool or skill"]}],
  "timeline": [{"when": "Feb", "text": "outcome that opens the story"}, {"when": "22 Nov", "text": "latest outcome", "highlight": true}],
  "awards": [{"icon": "ti-trophy", "title": "Playful title", "sub": "real moment"}],
  "signature": {"line": "The habit that defines how they work", "proof": "Proof: ..."},
  "roast": "Playful, real, kind",
  "toast": "Real compliment",
  "tier": {"name": "Rare", "line": "Why this tier", "bars": [{"label": "Pace", "pct": 90, "note": "delivers fast"}]},
  "note": "A short, honest note from Claude",
  "tagline": "Shareable line, no em dashes",
  "contact": ["only if the person shared and approved it"],
  "recap_headline": "Short closing line",
  "goal": "The person's own stated goal",
  "recap_tags": ["optional pills for the PDF recap"]
}
```

Limits: next characters (characters) max 4, shown as numbers 2 to 5 right after the top character, only ones with real evidence; projects max 4, tools max 3 groups with 6 items, timeline 3 to 6 items, awards 2 to 4, tier bars 3, contact up to 3 lines.
Award icons are Tabler icon class names (for example ti-trophy, ti-star, ti-coin, ti-rocket, ti-heart, ti-book, ti-bulb).
Tier names are playful tiers such as Common, Rare, Epic, Legendary. Pick the one the evidence supports.

`period`: the year the recap covers (default: the current calendar year; use "all time" if the person asks). It labels the first step, the story step, and the PDF header. Every timeline item must fall inside the period.
