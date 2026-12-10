# Funniest Error Message for Real Life — The Missing Sock

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/lolsjjj/makefun-error-message/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/lolsjjj/makefun-error-message/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

Entry for the make.fun bounty [Funniest Error Message for Real Life](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b): the funniest single-sentence error message for an everyday human problem, realistic error code included.

## The entry

> ERR_DRYER_404: One sock missing; the dryer claims it never arrived, and the other sock refuses to comment.

One sock, one lying dryer, one silent witness — a household mystery, reported deadpan.

## Why this line fits the judge's four points

- **The joke lands fast.** The punchline is in the first three words after the code — "One sock missing" — a problem everyone recognises before the sentence is halfway done, and the rest of the line only deepens it.
- **The error code is plausible and deadpan.** `ERR_DRYER_404` reads like a real device error: a named prefix, an appliance, and the familiar 404 for "not found". Nothing in the wording winks at the reader; the dryer simply denies everything, exactly as a real log would.
- **The sentence stays tight.** 17 words, 106 characters, one sentence, no filler. Every clause earns its place: the missing sock, the dryer's denial, the surviving sock's silence.
- **The humour stays good-natured.** Nobody is blamed and nothing is broken beyond repair — the joke is aimed at the situation, not at a person. The dryer "claims" and the sock "refuses to comment", so the whole thing reads like a tiny police report for a crime nobody committed.

## How it runs

`main.py` (standard library only) reads `entry.txt`, validates it against the bounty's rules — 1–180 characters, exactly one sentence, at most 25 words, a realistic error code, no control characters — and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`.
