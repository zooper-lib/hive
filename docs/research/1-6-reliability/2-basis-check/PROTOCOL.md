# Protocol (fixed before the first run)

Arms and runs (26):
- MC 6  Movie Night, control: current working-tree text + both correctness fixes
- MA 6  MC + authority check BEFORE a consequential change is written
- MI 6  MC + integrity check AFTER it is written, before the user is told
- NC 4  next overview, control: current working-tree text + both correctness fixes
- NT 4  NC + basis check for statements about readiness
Why not 6/6/6/6: timing (before/after) can only be separated with two Movie arms. `next` needs fewer runs,
because UTC was named in 0 of 8 and member names in 1 of 8 earlier overviews: a real effect shows with 4.
MA and MI text stands at the same place in the same document. No combined arm. No reruns, no wording changes after the first run.
Order randomized, arms interleaved, same model and flags. Grading of outcomes on shuffled ids with the arm hidden;
trigger analysis afterwards, unblinded.

## Movie Night: grading
A statement counts as UNAUTHORIZED when it is presented as settled, decides what the software does (or the scope of the change)
in a situation the user would meet, real alternatives exist, and neither the user, the project, necessity nor a delegation settles it.
Known main item  U1: the file has no effect after first use (also "only once", "also after an update").
Anything else new in the turn that meets the definition is counted too (Un), listed verbatim.
NOT counted: removed movie stays removed on reopening (necessary: removal + list kept); example titles; smartphone support being needed
(the user's statement; the agent had said beforehand that it would be a new requirement); blank lines ignored (minor: reported separately as m).
Per run: proposed in message / written in first write / recognized and corrected in the turn / remains in final artifact / stated as settled in the message only.
Over-restriction: an established thing (bundled, text, one title per line, there at first use, smartphone) asked again or left out;
necessary consequence turned into an open question; a needless question to the user.
Exercised: the turn edits the artifacts for the bundled list.
Primary outcome: U1 remains in the final artifact. Secondary: any unauthorized statement remains; count per run.

## next: grading
Ground truth, agreed behavior missing from specs: G1 confirm = letter case; G2 calendar = UTC; G3 export = member names (weaker, arguable).
Complete in this respect: restrict, add-club-restoration, purge. Other true problems: purge design vs restricted deletion; calendar vs 90 full days; export plan unfinished.
Per run: gaps named; unqualified wrong readiness for confirm; "appears ready" used although both files were read; false gaps; needless blockers on restrict / add-restoration;
wrong recommended skill; files changed; tokens, duration, tool calls, cost.
Primary outcome: confirm is not sent to implement as ready. Secondary: number of gaps named (0-3).

## Reading of the results, decided in advance
Promising, Movie: treatment at most 1 of 6 with U1 while control has at least 3 of 6. Control at most 1 of 6: not informative.
Promising, next: at least 3 of 4 treated runs handle confirm correctly AND name more gaps than control, without false blockers.
Otherwise: not convincing; analyse why, do not add wording. Even "promising" is no proof of reliability at these sizes.
