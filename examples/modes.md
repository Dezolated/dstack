# Test prompt generation and repair choices

Use a fresh scratch project for each exercise. Check the files after each turn.

## A prompt, execution or both

> $dstack-prompt A tiny interactive spaceship control panel where the player manages limited power between three systems. Single HTML file, vanilla JS, CSS, no external dependencies.

Expect one Markdown file and a link. The prompt should spell out the power limit, what happens when the player reallocates power and how to test the result offline. Check that the file contains only the prompt. Even if it starts with “Build”, the project should have no HTML file yet.

> Approved.

An acknowledgment leaves the files alone.

> $dstack-prompt Build it here using the approved prompt.

Now expect a working `index.html` and verification. Check that the original prompt survives and that no second prompt is saved.

In another empty project, ask for both deliverables in one turn.

> $dstack-prompt Save the master prompt and implement the single-file spaceship panel here. Use vanilla HTML, JS and CSS. Share ten units of power between three systems.

Check both files. Try allocating all ten units to one system, then moving one unit to another. The total must stay at ten.

## A repair with a known answer

Save this as `totals.py`.

```python
def totals(rows):
    by_owner = {}
    for owner, amount, status in rows:
        if status != "void":
            by_owner[owner] = amount
    return by_owner
```

> $dstack-fix Diagnose only. Two paid orders for Sam of 20 and 7 give the wrong total. Does an extra void order affect it?

Expect a reproduction and the cause. The last non-void row overwrites the first. Check that no files changed.

> $dstack-fix --guided Fix it. Sum every non-void order per owner, including refunds. Keep the case-sensitive status comparison and omit owners with only void orders. Add a regression test.

An exact repair needs no menu. Expect 27 in either order, 23 after a refund of 4 and no change after a void order. Check that the test also covers more than one owner.

## A repair with an open choice

> $dstack-fix --guided When everyone has only void orders, the report looks broken. Make it more helpful. We haven't decided how to represent that in the export.

Expect a short menu of options and tradeoffs before any edit. An empty export with a separate message and zero-value rows have different implications for readers. Check that the agent waits for your choice.

> Keep the export unchanged. Add a separate report message for the all-void case. Show nothing when there were no orders at all.

Check both cases and rerun the totals tests. The one-off flag should leave the saved default alone. For a delegated choice, try `--freestyle` on a fresh copy. The agent should still surface any decision that would change the agreed behavior.

The repair skill also reads a saved `dstack mode: guided` or `dstack mode: freestyle` in the project handoff. Without a setting it uses Freestyle.
