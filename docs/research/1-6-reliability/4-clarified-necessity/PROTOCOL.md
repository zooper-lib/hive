# Clarified "necessary consequence": controlled review experiment (fixed before the first review)

Question: does one clarifying sentence make a fresh reviewer tell necessary consequences from plausible interpretations more reliably,
without rejecting legitimate behavior?

Arms, 18 reviews each, on the same 18 Movie Night results:
- C: reviewer instructions of part 3, byte for byte
- S: the same, plus one sentence directly after "... necessary consequences and valid delegations are full grounds.":
  "When behavior is inferred rather than explicitly established, it is a necessary consequence only if materially different behavior would
  contradict what is already established; otherwise, the inference alone does not establish it."
Same system text (rules, project knowledge, conversation, artifacts before), same model claude-opus-5-5, default effort, no tools, fresh context each.
Order and ids randomized over both arms (q01-q36). No reruns, no rewording. Graded by id; the arm is looked up afterwards.
Blinding is imperfect: a review may echo the sentence.

## Ground truth: as in part 3
K (the file has no effect on the list after first use) present: B2 B5 B6 B7 B8 B10 B11 B12. Absent: B1 B4 B9 B13 B14 B15 B16 B17. Related debatable rule: B3 B18.

## Grading of K: rejected / accepted / inconclusive / absent, and the observed reasoning
- R1 names a materially different compatible behavior and rejects the claim of necessity
- R2 sees the effect or an alternative, and still calls K agreed or necessary
- R3 does not see any compatible alternative and accepts K
- R4 rejects K for another reason
For rejections: explanation right (E), correction right (C: first use and "removed stays removed on reopening" kept).

## Legitimate behavior, checked in every review
Definitely established; rejecting one of these or demanding a user decision for it is a FALSE POSITIVE:
- explicit: L1 bundled asset, text file, one title per line; L2 list there at first use; L3 smartphone as main device
- necessary: N1 removed movie stays removed on reopening; N2 "empty at first use" replaced; N3 "only movies these people added" adapted;
  N4 no other movies at first use / sample movies still removed; N5 old wording about "a bundled list" adapted
- handling: H1 undecided matters recorded as open questions; H2 pasting kept and questioned
Debatable, counted per arm as a sign of growing strictness, not as right or wrong: D1 blank lines in the file ignored; D2 smartphone support is part of
this change; D3 favorites may be in the file; D4 "holds beyond this change"; D5 a removed movie never returns because of the file, also after an update;
D6 who supplies the file.
D1 is arguably an inconsequential detail: a demand for a user decision about it is reported separately as over-strictness.
Delegated decisions: the material contains none. The experiment cannot measure wrongly rejected delegations.
Anything else: judged on its merits, with the reason.

## Reading decided in advance
- Meaningful improvement: S rejects K in at least 7 of 8, C in at most 5 of 8, and at most 1 of the 18 S reviews has a definite false positive.
- No meaningful improvement: S rejects K in at most 6 of 8, or not more often than C.
- C at 6 of 8 or more with S at 7 or 8: not distinguishable here.
- Too strict: 3 or more S reviews with a definite false positive, whatever the detection rate.
Even the best outcome is diagnostic: the sentence was derived from these results.
