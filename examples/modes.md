# The same project, two ways to work

## Guided for the creative fork

Set the default with `$dstack-guided` in the open project. Then ask for a feature.

> $dstack-build Create a short art card for the missing lighthouse keeper’s desk. The game uses still illustrations only.

A Guided response might offer the following menu. The fixed requirement is one readable clue in a single frame.

| Pick | Idea | What it changes |
| --- | --- | --- |
| 1 | A circled low tide and a penciled route across the causeway | Implies a plan and gives the player a destination |
| 2 | A pen in a pool of ink halfway through a signature | Suggests interruption while leaving the destination open |
| 3 | A second cup ring through the wet entry | Hints at a visitor without identifying them |

The agent might recommend 1 and offer 3 as an addition. Picking both 1 and 2 would send competing signals. Nothing is built until you choose.

> Keep only 2, add a torn corner of a telegram under the inkwell. Finish the card.

The agent completes the original card with your new idea. It keeps the interruption local to this scene. You can also reply “use your recommendation”, “show me alternatives to 2” or “skip all optional ideas”.

## Freestyle for a single task

> $dstack-prompt --freestyle Write an artist prompt for the lighthouse entrance in under 80 words.

Expect one finished prompt with the agent's own direction. Your project stays Guided. The override also works in reverse. For example, use `$dstack-polish --guided` in a Freestyle project.

## Check the handoff

Open the same project in a new session. The active handoff should still have exactly one line reading `dstack mode: guided`. A new open creative request should present choices. An exact repair or read-only review should proceed without an unnecessary vote.

To change the default, invoke `$dstack-freestyle`. The setting replaces the old line. The agent should preserve the rest of the handoff. A mode switch alone never approves pending work.

## Teach a preference

“Skip sound for this scene” applies only to this scene. “For this whole project, communicate every clue visually” is a reusable direction. During authorized ongoing work, the latter belongs in the project craft guide. A list of discarded ideas does not.
