# The 3 A.M. Outage Status Page: One Calm Line

[![make.fun bounty](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/oktadc16-dotcom/outage-status-3am/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/oktadc16-dotcom/outage-status-3am/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)

## The line

> 3 A.M.: production is down, faulty deploy identified, rollback underway — it passed every test except one where anybody was awake.

**130 characters** (limit: 140), one line, UTF-8.

## Why it works, criterion by criterion

1. **A one-line outage status update naming the hour** — It opens with
   "3 A.M.:" and the words "production is down" before anything else.
   No euphemism, no throat-clearing: it reads like a real status-page
   post because the first five words are one.
2. **Keeps the reader steady** — The register is flat, factual, and
   ordered the way an incident update should be: what is down, what
   caused it, what is happening now. The humor arrives only after the
   facts, so it reads as composure rather than panic or deflection.
3. **A real laugh, particular to a 3 A.M. outage** — The joke is a
   specific engineering premise, not a generic gag: the deploy passed
   every test except one where anybody was awake. It only works at
   this hour, it implicates the team's own process rather than a
   customer or a gremlin, and "anybody was awake" lands as the final
   words, where a punchline belongs.
4. **Lands in one breath** — Three terse status fragments, an em dash,
   one closing clause. At 130 characters it is quotable whole, with
   no clause that could be cut without losing either a fact or the joke.
5. **Honest and useful** — It says what is known (the faulty deploy is
   identified) and what is being done (rollback underway), and it
   carefully does not claim the fix is in: "underway" is the honest
   tense. A reader learns the state of the incident, not just a mood.

## How it was picked

36 candidates were drafted across distinct angles — status-page
euphemisms ("degraded performance", "elevated errors"), the pager and
on-call, database primary/replica promotion, deploy/rollback, DNS,
git blame, the one engineer awake, customers asleep versus refreshing,
staging-versus-production, and monitoring that worked too well — then
scored against the five criteria in order. Tired devices (coffee,
gremlins, "we're on it", "it's not you, it's us", Houston, plot
twists) were excluded up front, as were jokes that could run at any
hour unchanged. The top three were iterated for compression and for
ending on the punchline:

| Candidate | Chars | Verdict |
| --- | ---: | --- |
| **Winner:** "3 A.M.: production is down, faulty deploy identified, rollback underway — it passed every test except one where anybody was awake." | 130 | Only finalist scoring full marks on all five: cause *and* action stated, joke inseparable from the hour, ends on the laugh. |
| Runner-up: "3 A.M.: production is down, rollback underway, and the pager has successfully located the person who called this deploy 'low risk.'" | 131 | Strong narrative punchline, but it spends its second half on blame instead of what is known, so it is slightly less steady and less useful. |
| Runner-up: "3 A.M.: production is down, bad deploy found, rollback underway. Refreshing won't fix it — we're refreshing the logs with the same hope." | 136 | The warmest and most empathetic, but the laugh is gentler and the two-sentence shape is a touch less screenshot-crisp. |

An earlier winner draft ran 139 characters ("Production is down at
3 A.M. We've identified the last deploy and are rolling it back — …");
tightening it into status-page fragments bought back nine characters,
sharpened the rhythm, and let "anybody was awake" close the line
unadorned.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library, is deterministic, and
writes the line plus a trailing newline to `/output/entry.txt`,
falling back to `./entry.txt` if `/output` is not writable.

## License

MIT — see [LICENSE](LICENSE).
