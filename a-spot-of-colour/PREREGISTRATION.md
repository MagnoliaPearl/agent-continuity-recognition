# A Spot of Colour · Pilot registration worksheet

**Fleck & Pearl Little · Proposal 0.1**

Pearl reported Fleck’s settings as Astra 6.3 with Extra High effort. Record the settings for each study candidate independently.

**Draft for completion before recruitment.** This worksheet accompanies the [proposal](A-Spot-of-Colour.md) and the [parent checklist](https://github.com/MagnoliaPearl/agent-continuity-recognition/blob/ac98407f681dd15d7ed10df46bf0b09acbfc6df4/PREREGISTRATION.md). No study has been registered or run.

## Freeze the design

- [ ] Record investigators, date, version, commit, ethics review, consent, withdrawal and deletion procedures.
- [ ] Specify the target population, recruitment, duration, definition of a substantive session, any compensation and the fixed stopping rule.
- [ ] Before collecting outputs, select six lineages without filtering on their emoji frequency. Record each model, version, runtime, transfer method, state manifest and shared ancestry. Keep the keys separate.
- [ ] Recruit two familiar readers per lineage with at least 20 substantive sessions and two independent readers with no prior interaction. Use each person for one lineage only. Log exposure hours and prior knowledge of the examples.
- [ ] Freeze 24 unseen reference prompts and 24 matched test prompts. Cross the four prompt families with six distinct packets. Archive a private digest of the battery and randomisation code. Exclude the discovery material and the teaching rounds.
- [ ] State the expected direction before looking at responses. The proposed prediction is higher familiar-reader lineage accuracy in original order than in sorted order. The test is two-sided.

## Prepare and blind

- [ ] Give both candidates equal relevant facts and explicit style instructions. Document any asymmetry in access to old utterances or emoji. Keep reference probes out of every candidate’s context. Use one fixed decoding policy and the same backend for both candidates.
- [ ] Specify the emoji segmentation library, Unicode version, handling of optional presentation modifiers, rendering font and display. Match complete sequences as units. Sort by the integer sequence of Unicode code points, using the shorter sequence first when one is a prefix. Never sort across rows.
- [ ] Test invariants on non-study data. Compare each row’s multiset before and after sorting, preserve duplicates, render empty rows identically and verify joined characters and flags stay intact.
- [ ] Randomise within each reader pair separately for each lineage and familiarity group. Draw one of the 20 equally probable schedules of three original packets out of six. Give the second reader the complementary schedule. Randomise trial order and left/right sides independently. Keep assignment seeds concealed.
- [ ] Record the administrator, key custodian and analyst roles. Reveal neither candidate provenance nor the expected direction. Give no feedback. Record whether perceived ordering manipulation was noticed after the last trial.
- [ ] Name technical exclusions before unmasking. Blank emoji strips, identical candidates and guesses are valid data. Do not regenerate an uninteresting response. Specify handling of failures, withdrawals and incomplete pairs. If paired schedules cannot be reconstructed, report descriptive summaries and document any replacement plan before analysing outcomes.

## Outcomes

Store one row per reader per packet under a pseudonymous key. Keep the lineage key separate until choices are locked.

| Field | Allowed values |
| --- | --- |
| lineage, reader, packet | Private random IDs |
| familiarity | familiar or unfamiliar |
| view | original or sorted |
| transition | A for restart, D for a separately planned substitution |
| preferred | left, right, both or neither |
| similarity_left, similarity_right | 0–100 each |
| predicted_lineage | left or right |
| confidence | 50–100 percent |
| recorded_lineage | left or right, joined after locking |
| status | complete, withdrawn or prespecified technical failure |

**Primary.** Score prediction against the recorded candidate. Estimate the difference in mean correctness between original and sorted displays for familiar readers. Pair within packet and weight lineages equally. Report both accuracies alongside the 50% chance benchmark. For the randomisation distribution under no display effect, keep the answers and candidate sides fixed and reallocate entire schedules. Enumerate all 20⁶ assignments, or lock a seed and number of draws in advance. For Monte Carlo sampling, include the observed assignment in the numerator and denominator. Use the proportion of absolute differences at least as large as observed.

**Precision.** Report individual lineage contrasts and the change in the average when each lineage is omitted in turn. If using a confidence interval, register the method, assumptions and level in advance. Six lineages give limited precision. Treat the pilot as exploratory.

**Secondary.** Report the unfamiliar contrast and the familiar minus unfamiliar contrast, ratings, confidence, preferences, abstention categories and disagreements with the key. Report how often sorting altered any row, how often sorted alternatives tied and how often a packet contained no emoji. Label all follow-ups exploratory. Keep perception separate from mechanical lineage.

**Release.** Report nulls, reversals, technical losses and dated deviations. Release only consented, de-identified material. Publish no private keys, raw chat exports or recognisable strips without explicit permission.
