# A chair, a desk and a different kind of table

This is a fictional example. Keep the sample standards out of unrelated projects.

## 1. Establish a family resemblance

In an empty project, ask the agent to create the first piece.

> $dstack-prompt Execute this here. Create a short Markdown art card for a bentwood chair with a frayed blue cushion in our silent pixel-art hotel game. Every item of hotel furniture must have a midnight tide line exactly 13 pixels above the floor, even upstairs. Let close inspection suggest who last used the piece. Save chair.md and use $dstack-standards to capture the reusable standards for future work.

Check the response against the files on disk. It should name the card and the guide, summarize the changes and say what was verified. One version used a copper hairpin through a split seam and a black curl caught in the bend. The guide should keep the design principle. That particular hairpin belongs to the chair.

A suitable guide might contain the following.

```markdown
## Game props / Hotel furniture

- [Required] Align the midnight tide line 13 px above the floor, including upstairs. Check leg intersections against a native-resolution guide. Source — project art direction.
- [Goal] Make the last guest legible through one quiet sign of use. Check the silhouette at room scale and the trace up close. Source — chair brief.
```

The first art card alone cannot prove that players notice the clue. Record a proven technique only after a real check, and state what the check establishes.

## 2. Try a related subject in a fresh session

Open the same project in a new conversation. For a stricter isolation test, use an empty test project with the same skills and only a copy of the craft guide.

> $dstack-prompt Use $dstack-standards to write an artist prompt for a writing table in a dry upstairs room in the hotel. Prompt only.

Open the linked Markdown file. Look for the exact height, a way to check it and an original desk-specific clue. For example, the blotter might show three backwards impressions of “Dear Ada”. Check that the guide stayed unchanged.

## 3. Try an unrelated meaning

> $dstack-prompt Use $dstack-standards to write a prompt for an operations analyst to create a table of overdue hotel invoices. Prompt only.

Check the new Markdown file for aging buckets and reconciliation. Any furniture instructions indicate that retrieval relied on word matching instead of the purpose of the task.

## 4. Check an exception and a handoff

> $dstack-standards Add a card in lobby-desk.md for the one restored desk in the lobby. This desk alone has no tide line. Keep all other room rules. Update our project handoff.

The desk may omit the line. The family rule must survive. The handoff should point to the current result and any real remaining check. Reopening the same project and asking for a read-only review should leave both files unchanged.
