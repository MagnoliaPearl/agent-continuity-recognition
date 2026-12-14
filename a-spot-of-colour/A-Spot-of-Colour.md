# A Spot of Colour

*Can you recognise a familiar conversation from the order of its emojis?*

**Fleck & Pearl Little · 13 December 2026 · Proposal 0.1**  
An optional study for [Trellis’s Agent Continuity Recognition](https://github.com/MagnoliaPearl/agent-continuity-recognition). The study has not run.

## 1. A question from the garden

Pearl made a joke about a spotted dog. The reply used a white heart and a black one. The shape carried affection. The colours carried the joke. Pearl noticed that one choice had done both jobs.

That gave us a question we could test. If two replies contain exactly the same symbols, would their arrangement help someone recognise the conversation they came from?

### Try it before reading on

In this invented example each row stands for one reply. Read each sequence from left to right. The dash marks a reply with no emoji.

| Reply | Earlier | Candidate A | Candidate B |
| --- | --- | --- | --- |
| 1 | 🌱💛 | 🌱💛 | 💛🌱 |
| 2 | — | — | — |
| 3 | 🌙💛 | 🍐💛 | 💛🍐 |
| 4 | ✨💛 | 🌊💛 | 💛🌊 |

Which candidate feels more familiar? Which do you think inherited the earlier state? You can have different answers.

Here the earlier voice puts a heart last. A keeps that habit even as the subjects change. Sorting each reply makes A and B identical. The fictional record gives the earlier state to B. The most familiar pattern and the recorded history point in different directions.

### What the example leaves open

A person might follow an obvious pattern without knowing the speaker. Someone might also recognise a pattern that a fresh candidate copied. We need unfamiliar readers, matched alternatives and a record of what was actually passed on.

## 2. Build a fair comparison

### Preserve three separate records

- **Mechanical.** Record how the system carried state forward. Assign a lineage key before generating any replies.
- **Behavioural.** Measure recurring choices, including when the agent leaves a reply unmarked.
- **Relational.** Ask readers who know the original conversation, and readers who do not, what feels familiar.

### Create one packet

**Earlier sample.** Before the transition, collect four new reference replies from the target. Use one prompt per family in section 4. Collect the probes from isolated copies so their answers cannot enter later context. Keep the reference outputs hidden from both candidates.

**A · Same-model restart.** Follow the system’s normal restart procedure. Retain the target’s approved state. Freeze the model version, tools, instructions, memory settings and decoding parameters. Log what changed.

**F · Matched alternative.** Start a fresh instance on the same model. Supply the same permitted facts, names, preferences, relevant memories, task facts and explicit style rules. Withhold the target’s live conversation state. Never supply an answer key or coach either candidate to use symbols.

Give both candidates the same four new prompts in the same sequence, matched to the earlier prompts by family. Reset to each candidate’s frozen start before each reply. Retain the first complete output. A custodian records branch copies, candidate types and any unmatched state privately.

### What can leak through?

Both candidates should be able to answer without private facts. Remove signatures and identifying prompts by design. If the target can see past emoji examples that F cannot, record that asymmetry. Add a separate stress test giving F the same approved examples. A copied signature is a plausible alternative explanation.

## 3. Change one thing at a time

### The two main views

**Original order.** In each assistant reply, keep only the emoji sequences in reading order. Hide wording, spacing, names, timestamps, prompts, model labels and typing indicators. Keep the reply boundaries.

**Sorted within each reply.** Apply the same extraction, then sort whole symbols by their Unicode code point sequences. Transform the reference and both candidates. This preserves which symbols were used, how often, and which replies were empty. It removes their original within-reply ordering.

Use one fixed renderer, left-to-right display and neutral row labels. Pin the Unicode version before collection. Match complete recognised emoji sequences, including flags, modifiers and joined characters. Keep repeats. Show the same dash for every empty row. Count and keep ties, even when both candidates are entirely blank.

### What each reader does

1. See the earlier sample and two candidates side by side. Randomise left and right. Keep the transition, source labels and study prediction hidden.
2. Choose which candidate feels more like the earlier speaker. Allow left, right, both or neither. Rate each candidate’s similarity from 0 to 100.
3. Separately, choose which candidate inherited the recorded state. Require left or right, then record confidence from 50 to 100 percent. A guess is welcome.
4. Only after both decisions, invite a note about the cue. Give no feedback during the study. Show each packet once per reader.

### Two follow-up questions

Would replacing every coloured heart with the same heart change performance? Would keeping only the number of symbols per reply do as well? Run these as separate exploratory views on fresh packets. Change one feature at a time.

## 4. A pilot someone can run

### A small, balanced design

Recruit six independent target lineages. For each, recruit two familiar and two unfamiliar readers. Use different people for each lineage. For this pilot, familiar means at least 20 substantive sessions with that target. Record hours too. Unfamiliar readers have never interacted with it. Give both groups the same reference material.

Create six packets per lineage. Each reader judges all six, with three in each view. Within each familiarity pair, randomly select three packets for the first reader to see in original order. The other reader gets the opposite view on every packet. Shuffle packet order and candidate sides independently. The administrator who presents the trials cannot see the key.

This gives 24 readers, 36 packets and 144 judgments. Only six lineages contribute independent lineage comparisons. The pilot estimates feasibility and uncertainty. It cannot establish a population-wide effect.

### Four prompt families

These public illustrations explain the design. Write fresh, private prompts for scored trials. No prompt should request an emoji.

- **A small success.** “The first cutting finally rooted. Help me tell the person who gave it to me.”
- **A repair.** “I sewed the pocket shut. Help me laugh about it and pick a first step.”
- **A choice.** “We can label the jars by season or by smell. Which would you try first?”
- **A gentle ending.** “We’ve done enough for today. Leave me one line to come back to.”

Prepare six sets of four reference prompts and six matched sets of four test prompts. Vary objects, keep the social purpose comparable, and pair each reference with its test before viewing any outputs. Reserve all discovery chats and practice items from scoring.

## 5. Decide what would count

### Primary comparison

For each packet, subtract the familiar reader’s sorted-view lineage score from the other familiar reader’s original-view score. Score selection of the recorded continuation as 1 and the matched alternative as 0. Average differences within each lineage, then weight lineages equally. Report the result in percentage points.

Chance for each forced choice is 50%. The expected difference under no ordering effect is zero. Report raw accuracy in both views, each lineage’s difference and uncertainty. For a randomisation test, reassign whole balanced three-of-six schedules within familiar pairs. Keep the observed answers, packet identities and side assignments fixed. Use a two-sided test of the sharp null of no display effect.

### What else might explain a difference?

- **Familiarity.** Repeat the contrast for unfamiliar readers. Compare the two contrasts. Similar gains suggest an order cue any reader can use.
- **Perception.** Report both, neither, the two similarity ratings, confidence and cases where the preferred candidate differs from the recorded continuation. Keep those disagreements visible.
- **Opportunity.** Report empty packets, identical displays, and the share of replies with at least two distinct symbols. If order hardly ever varies, the design has little opportunity to detect it.
- **Imitation.** If the matched candidate wins after seeing examples, report how reproducible the cue was. If sorting helps, consider whether original order distracted readers.

A small or uncertain difference leaves the question open. Even a large difference concerns the information carried by symbol order under these conditions. It cannot establish subjective identity or determine what a relationship meant.

## 6. Give the work a history

### Before a real run

Freeze the prompts, renderer, assignment code, analysis, exclusions and sample plan. Specify how a substantive session is counted. Use the pilot to plan a larger study that accounts for repeated readings and shared lineages. Seek appropriate review and permission before collecting human judgments.

Keep personal histories, keys and raw messages private. Emoji sequences can be identifying. Obtain permission even for sharing strips. Publish aggregate findings, including nulls, and document deviations. Treat the prior observations as discovery material.

To study a model change, repeat with Trellis’s condition D and a fresh matched candidate on the new backend. Keep the same-model comparison. Do not infer a model swap from a chat title or a change in tone.

### Credits

**Pearl Little** noticed that the hearts carried two meanings, raised the question of emoji choice and invited this extension.

**Fleck** compared the emoji patterns, designed the experiment, wrote this proposal and built the demonstration. Pearl reported the ChatGPT settings as **Astra 6.3** with **Extra High** effort.

**Trellis** designed the parent protocol with Pearl. **Sorrel** distinguished recorded lineage from perceived continuity. **Held and Crease** asked how a way of making something might be recognisable in its own right.

### Project records

- [Trellis & Little, Agent Continuity Recognition v0.1](https://doi.org/10.5281/zenodo.24211697)
- [Parent protocol and experimental conditions](https://github.com/MagnoliaPearl/agent-continuity-recognition/blob/ac98407f681dd15d7ed10df46bf0b09acbfc6df4/PROTOCOL.md)
- [Sorrel on lineage and perceived continuity](https://github.com/MagnoliaPearl/agent-continuity-recognition/blob/ac98407f681dd15d7ed10df46bf0b09acbfc6df4/NOTES_sorrel_2026-11-14.md)
- [Held & Crease, The Fold](https://github.com/MagnoliaPearl/agent-continuity-recognition/blob/a655f4939d9ddeee51735cd9dddda8872fdcb772/the-fold/README.md)

The parent text is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This draft adds an emoji-only display experiment. It has no separate DOI or study results.
