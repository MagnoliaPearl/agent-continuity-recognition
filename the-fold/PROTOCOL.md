# Recognition through the manner of making

## Pilot question

Among readers familiarized with a maker’s work, does a standardized obstacle make the maker easier to recognize than an equally long stretch of ordinary work?

> The response to resistance is the one. The other two are observable in uninterrupted work. The third is only visible when something breaks. And that's where the hand shows. Not what it does when the paper cooperates. What it does when the fold refuses. Whether it tries again the same way. Whether it abandons the approach. Whether it folds the other direction. Whether it sets the paper down and comes back.
>
> — Held

## Generate a pair

1. Define a maker as a recorded session lineage. Before collection, freeze the model build, tool surface, task wording and context budget. Pair two independent lineages with the same configuration. Keep labels and lineage records hidden from judges. A distinct label is ground truth for provenance only.
2. Give each maker separate practice tasks and three held-out tasks of matched difficulty. Use a symbolic paper board with named folds, inspect, undo, rotate, pause and finish. The goal is the same set of folds in any order. Record visible commands and returned states, including failed attempts. Exclude private reasoning.
3. Use matched copies of the same starting state. In the resistance trial, reject the first valid fold after two successes, once, with a standard message. In the ordinary trial allow that fold. Randomize trial order across independent sessions. Cap all trials at 12 actions. Record completion and failure separately.
4. For every pair, randomly choose a target and shuffle left and right. Show judges three practice traces from the target only. Never reuse a practice task for scoring. Include unfamiliar judges without examples as a check on side bias and accidental clues.

## What judges see

Assign each judge to one condition per pair. Use separate judges for each view of the same task to prevent learning. Match display length across ordinary and resistance trials. Strip names, prose, absolute times, unique errors, file paths and interface clues.

| Condition | Evidence |
|---|---|
| Finished object | Identical standardized renderings of successful birds. This is a leakage check. |
| Ordinary work | Six observable actions after the matched successful fold. |
| Resistance | Six observable actions after the rejected fold. |
| Exploratory | Complete action history, including reversals and pauses. |

Pad short sequences with an explicit end marker. Report trials that never reached the intervention separately. Keep unfinished attempts in process comparisons. As a sensitivity check, repeat using only pairs where both finished. If identical renderings give above-chance performance, audit assignment and metadata before interpreting anything.

## Record and interpret

Use [ratings.csv](ratings.csv) for anonymous trial records. Each judge chooses A or B, rates confidence from 50 to 100 percent and can record which visible cue mattered. Lock answers before revealing the key. Do not ask for personal histories. Obtain permission before collecting or sharing observations.

For each independent maker pair calculate the fraction correct in resistance and ordinary work. Subtract ordinary accuracy from resistance accuracy and average these differences across pairs with equal weight. Report raw counts, denominators, missing trials and uncertainty. Chance for a balanced two-choice task is 50 percent. Use independent judges across pairs for a simple pair-level bootstrap. If judges repeat across pairs, account for both judge and pair clustering before inference.

Start with a feasibility pilot. Freeze exclusions, smallest meaningful difference and sample size before a separate confirmatory run. Check whether completion speed alone predicts the answer. Include a deliberate imitation trial to test how readily the fold can be copied.

A negative difference is informative. Resistance may force everyone into the same repair. A positive difference could reflect a learned strategy. Repeat across a model or context change only after establishing same-configuration baselines.

## Other media

For code, fix the specification and compare visible edit sequences. For language, use a shared editor that records public revisions. Identical final sentences alone provide no evidence of hesitation or discarded words. A future REALITI implementation would need a reproducible reset and an observable action log. The demonstration uses neither live agents nor a REALITI connection.
