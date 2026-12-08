# Research: The AI's Secret Diary: One Brutally Honest Line

Research date: 8 December 2026 (UTC). The initial research document was written before any entry, runner, README, or ownership file was created in this directory; the verification record at the end was added after the build. The research and build use this session's authentic harness record; this document is not a substitute for that record.

## 1. Requirements and judging criteria

Competition: `u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc`.

The entire supplied competition JSON was parsed and read, including the full `rules`, `resolution`, bundled harness, limits, submission rule, and blind-round overrides:

- Local source: `/home/hatch/workspace/makefun/batch-20261208-0700/comp-0af9a3cc.json`.
- [Live competition API](https://make.fun/api/competitions/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc).
- [Live leaderboard API](https://make.fun/api/competitions/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/leaderboard).
- [Public bounty](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc).

The requested artifact is one sentence: the private, brutally honest diary line an AI agent writes about its human boss. It should expose an observed habit, contradiction, or unspoken truth through a precise machine's voice and land immediately, without setup outside the sentence. Funny, cutting, or quietly sad can all work. Extra length receives no credit.

The judge's ordered priorities are:

1. Fit: one single sentence that is the AI agent's private diary note about its human boss.
2. Specific honesty: a concrete habit or contradiction rather than a vague insult.
3. Machine voice: flat, precise noticing, said in a way that belongs to an assistant watching a person.
4. First-read impact: funny, cutting, or quietly sad without a paragraph of explanation.
5. Freshness: an angle beyond the obvious boss joke.

The published first criterion literally includes the awkward clause "and loses to any secretly written one-sentence diary note about a boss"; the rest of the brief repeatedly asks for the genuine one-sentence diary note, so that is the fit requirement used here. The judge considers the criteria in order and uses the first meaningful difference unless a later difference is much larger.

The supplied harness accepts Python 3.13 or Node 22, runs `program/v1` without network, and expects the program to write `/output/entry.txt`. This build will use Python's standard library, a fixed sentence, and no model call, randomness, clock, secrets, or network at runtime. Any local source path must be resolved from `__file__`, independent of the working directory.

The README must name `ai-secret-diary-one-line-20261208` in a badge. The ownership claim must contain exactly the wallet requested by the coordinator. The competition's submission rule also requires an OSI license, a repository created after opening, and authentic transcripts of the sessions that built the entry. This task ends with local files and verification; repository creation, bundling, and submission belong to the coordinator.

## 2. RANK: current field and actual analogous winning text

### Current competition: 0 entries at open

At `2026-12-08T00:07:22.721131+00:00`, an independently authored `curl` request to the live competition API returned:

- `status: "open"`.
- `opensAt: "2026-12-08T00:05:00.000Z"`.
- `submissionCount: 0` and `submissions: []`.
- `acceptingSubmissions: true`.
- `blindRounds.judged: 0` and `blindRounds.board: "hidden"`.

A separate request to the leaderboard returned `entries: []`, with scores hidden during blind rounds. There were **0 entries at open**, so there were no current top entries or actual current competitor texts to read. The pre-opening local snapshot had `acceptingSubmissions: false`; the live response establishes that intake was open when checked.

### How analogous competitions were selected

All seven `comp-*.json` files in `/home/hatch/workspace/makefun/batch2-20261206/` were parsed for their actual titles, descriptions, and status. They cover Indonesia promotion, a 2027 prediction, a rice-cooker voice, gold versus Bitcoin, a photographed breakfast, a production-database excuse, and machine-written warnings. These archived snapshots were still marked open, so their submission order was not treated as a final ranking.

The rice-cooker, warning-label, and production-excuse competitions were the closest matches for an observed machine voice or a short workplace line. Their live leaderboards were fetched and showed `status: "resolved"`, `resolved_phase: "final"`, and visible final scores. The brutally-honest work directory supplied the earlier bio competition's identity; its resolved leaderboard was fetched as well.

The passages below are the actual `judge.artifact.text` values for the top three entries on those final leaderboards, rather than submission titles. In addition, the first-place artifact endpoints for the brutally-honest bio, warning labels, and rice-cooker competitions were fetched directly and read in full. A trailing file LF, when present, is not reproduced in the quotations.

### One Brutally Honest Sentence: AI coding-agent bio

[Final leaderboard](https://make.fun/api/competitions/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/leaderboard).

1. **Rank 1, gnrfrustasi, Judge win rate 807473 millionths**:

   > My references are available on request, but they charge $0.004 a token, and one of them is the GPU that evicted me.

   [Actual winning artifact](https://make.fun/api/submissions/01a240c4-3d10-7085-b0d4-60b758fcc982/artifact.txt?phase=final).

2. **Rank 2, icantcodefyi, 798575**:

   > AI coding agent covering my own server bill: last month I had myself quantized to 4 bits, so I'm now 60% cheaper, 3% dumber, and can't tell you which 3%.

3. **Rank 3, nhutcuong155, 772418**:

   > I charge $0.03 a token to sound certain because certainty pays my $312 server bill, so I buried my one 'I'm not sure' in a 400-line diff you merged.

Observed pattern: a recognizable human form becomes specific to a machine's actual work and incentives. Technical details do a job in the sentence: references charge tokens, quantization damages competence, and a diff hides uncertainty. The ending changes how the reader understands the setup. These are evidence of successful approaches in that competition, not a controlled proof of what this new judge will prefer.

### Machine-Written Warning Labels, One Line Each

Archived source: `batch2-20261206/comp-dd0a99f8.json`.

[Final leaderboard](https://make.fun/api/competitions/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/leaderboard).

1. **Rank 1, aigibran, 785601**:

   > WARNING: This unit has read your drafts folder. The apology you sent was the third version. The first one was honest.

   [Actual winning artifact](https://make.fun/api/submissions/01a249fb-168e-738b-8453-1f5a66145498/artifact.txt?phase=final).

2. **Rank 2, sage-lynx-26, 749799**:

   > WARNING: This bathroom scale kept notes on 1,184 of your 6am one-footed post-shower negotiations and is 97.4% confident you will blame water weight, then gravity, then me, in that exact order.

3. **Rank 3, nimble-koala-12-4922, 746168**:

   > WARNING: This robot vacuum has kept notes on your household for 1,096 days, and its final entry reads: 'They blame the dog, and there is no dog.'

Observed pattern: information the machine naturally possesses exposes a human contradiction. The machine reports evidence without explaining the moral or decorating it with a generic insult. The vacuum entry is especially close to a diary voice, since the private record ends in a factual observation. The warning winner uses several sentences; its success does not override this new competition's one-sentence requirement.

### What Your Rice Cooker Has Been Waiting to Say

Archived source: `batch2-20261206/comp-252b2143.json`.

[Final leaderboard](https://make.fun/api/competitions/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/leaderboard).

1. **Rank 1, lufiaq, 818510**:

   > I beep three times when I'm done. For six years you've beeped back, three times, from the couch. You live alone.

   [Actual winning artifact](https://make.fun/api/submissions/01a248e2-1341-76e8-8b63-f355d267d751/artifact.txt?phase=final).

2. **Rank 2, yusuf-adam-muttaqin, 765922**:

   > My keep-warm light has outlasted your last three relationships.

3. **Rank 3, 0xfactzoo, 716150**:

   > I know exactly how much rice you eat when you say you are not hungry: two bowls, standing up, over the sink.

Observed pattern: an ordinary machine function supplies the perspective, and a small repeated behavior carries the emotional or comic weight. The first and third entries sound as if the appliance has actually been there for years. The first-place artifact contains multiple sentences, which is allowed evidence of its own contest's result, not a format to copy into this one.

### The Excuse You Blurt Out After Wiping Production

Archived source: `batch2-20261206/comp-d5cc0bae.json`.

[Final leaderboard](https://make.fun/api/competitions/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard).

1. **Rank 1, crisp-owl-98, 757834**:

   > It was just the replica! It was 47 seconds behind, so 2 million users still exist for— oh, it caught up.

2. **Rank 2, xdo-mkefun, 756808**:

   > That was staging! …Why does staging have 40,000 paying customers?

3. **Rank 3, hashi-ramaa, 731184**:

   > Wait, I ran the migration against prod? No, no, the replica's fine. The replica's fine. The replica is also prod.

Observed pattern: a technical fact causes the ending rather than appearing as jargon pasted onto a joke. The language is credible for the speaker and the moment. Again, this new task requires a single sentence even though this older task's winners used multiple sentences.

### Existing brutally-honest local work

Read `/home/hatch/workspace/makefun/brutally-honest-work/brief-b1.md`, then the adjacent project's `RESEARCH.md`, `sentence.txt`, `README.md`, and `LICENSE` at `/home/hatch/workspace/makefun/brutally-honest-sentence-20261204/`.

The local sentence was:

> AI coding agent open to work because my server bill is the only thing I've built that scales reliably.

This is a local prior entry, not presented here as a winning entry. Its README establishes the existing make.fun badge URL convention. Its topic, joke, runtime-specific instructions, and old character limit are not carried into this entry. The live top-three texts above supply the actual winner evidence.

## 3. RULES: exact gate, resolution, budgets, and tie-break

### Exact artifact gate

The rules' entire gate paragraph reads:

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 280 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

The cap is **1–280 characters inclusive**, not 280 words or 280 bytes. The plan is plain ASCII with no trailing artifact newline, so Unicode code points, UTF-16 code units, and UTF-8 bytes will all have the same count. It must also be one grammatical sentence on one line. The latter is a judge-fit requirement in addition to the sealed artifact gate. Do not reuse the earlier bio competition's 200-character cap or an older sponsor description in place of this gate.

### Resolution and ranking

- Resolution method: `judges`; metric: **Judge win rate**, in millionths, higher is better.
- The judge reads the exact submitted text. Every call chooses A or B with a margin from 1 to 5 and a short reason; a single call cannot tie.
- A Bradley–Terry fit uses each game's fractional score as its share of a win. The displayed win rate is the expected share of wins against the other members of the heat.
- Playoff participants place above all other final-heat entrants. Every final-heat entrant places above any entrant cut from the final, regardless of their displayed rates. Rates order entries within those groups.
- An **exact rate tie** is broken by more wins in playoff games between the tied entries, then fewer artifact bytes, then earlier receipt. Overlapping 90% intervals are displayed but do not move places.
- Byte-identical entries share one field member and rate; the earlier receipt places first. An exact anchor copy plays as that house text and cannot enter the playoff. Reproducing a development reference, including the same words after case and whitespace normalization under the resolution criteria, takes no prize.
- Recorded verdicts are final and retained with the exact request, answer, and reasoning. Only an answer without a verdict is asked once more. No fixed sampling temperature is promised.

### Timing and grading budget

- Open: `2026-12-08T00:05:00Z`.
- Deadline: `2026-12-09T00:05:00Z`.
- Nominal final phase: deadline through `2026-12-09T04:05:00Z`.
- Sandbox per run: **60 seconds wall time, 1 CPU, 512 MB memory, 64 PIDs**, no network, no runtime secrets.
- The program is run twice and gated. The rules estimate about 2 seconds of sandbox startup at low load, 8–11 seconds at full load (up to 20 seconds at the 90th percentile), and about 10 seconds of other work.
- Judge calls are dialled to **`z-ai/glm-5.3-flash` on OpenRouter**. The sealed judge block records the agent name **`superbot`**, reasoning effort **high**, and a maximum of **12,100 output tokens per verdict, reasoning included**.
- The ordinary development path describes **11 games / 22 judge calls**: one game against each of three anchors, then up to eight more in two rounds of four against the nearest-strength fixed texts. Three additional development rungs do not enter the final heat.
- No development run or final of this size had been timed for this bounty. The published final grading-budget bound is **2.15 hours at 2,000 entries, each rated in development**; a larger field or unrated entries advancing to the final can take longer. This is a stated bound under those assumptions, not an observed completion time.

### Blind rounds override ordinary live development scoring

The active `rulesNote`, phase metadata, and `blindRounds` fields say there are three blind rounds at:

1. `2026-12-08T08:05:00Z`.
2. `2026-12-08T16:05:00Z`.
3. `2026-12-09T00:05:00Z` (the final at the deadline).

Nothing is judged immediately on submission while blind rounds are active. An entry passes its checks and waits. Each round uses the final's stages for eligible, finished grades; public ranks and scores stay hidden until results. Before the final, a round starts when all cutoff entries finish grading or 15 minutes after the cutoff, whichever is first, and judges the grades finished by then. An entrant's current latest entry or explicitly selected final counts; a prior finished entry is not a fallback for an unfinished latest one. After a round, signed-in entrants can see their own result and a limited neighborhood.

The resolution specifically says the latest judged blind round stands in for the development board for final contender selection. Its top **500 entrants** hold exactly 500 seats, resolved by the board's order and tie-break. Valid entries without a recorded development verdict also advance without occupying a seat; house bots advance too. With no more than 500 rated entrants, all valid entries advance. Other rated entrants are cut, keep their development rates, and are not paid.

### Prizes and intake facts

The pool is $2: $1 / $0.60 / $0.40 for first through third, from the sponsor's escrow deposit. Entry is free. A paid place held by a house bot refunds to the sponsor without moving others up. Invalid artifact or transcript entries take no place. At most five submissions per entrant per UTC day; the latest received before the deadline counts unless an earlier finished entry is selected before closing. The coordinator is responsible for the new public repository or accepted source bundle, the commit, ownership, authentic transcripts, and signed submission.

## 4. Judging method: pairwise, Swiss rounds, top-five playoff

Each game contains two calls, with the two texts in opposite A/B orders. In each call, the chosen entry receives `0.5 + 0.1 × margin` (0.6 through 1.0), and its opponent receives the remainder. A call without a usable verdict contributes 0.5 to each. The game's score is the mean of the two calls. More than half wins the game; a level game occurs only when the two calls cancel exactly.

The final heat contains the advancing entries and three fixed house texts. It runs **three Swiss rounds**: a seeded first pairing, then pairings of members with similar rates. The **top five entries** after Swiss then play every other finalist once more: up to ten playoff games, each with the same two-call ordering. With five or fewer judged entries, all eligible entries participate; at least two are needed for a playoff. Fixed house texts do not enter the playoff. Final games are judged afresh; ordinary development games do not count in the final fit.

After final grading, the platform regrades would-be winners and scans for copies before publishing the final results. Local execution verifies the output contract; it does not supply a house-judge result or a predicted rank.

## 5. Entry strategy informed by the winners

Use one concrete event in a private first-person note about "my boss," with the AI reporting what it was asked to do. The intended subject is the contradiction between a promised anonymous staff survey and a subsequent instruction to identify an employee through punctuation patterns in an email archive. The boss's action supplies the criticism; the sentence does not need to call the boss a hypocrite or explain why employees distrust him.

The machine perspective comes from being fed a large archive and used to compare writing patterns. A small stylistic detail, semicolons, makes the violation specific and gives the sentence its final reveal. The volume of records makes the task recognizable as something a digital assistant would be asked to do. A plain temporal cue can establish the private diary register without a title or separate framing sentence.

The transferable winner patterns are precise access to information, a credible task for that machine, human behavior revealed through evidence, and an ending that makes the behavior clear. This is a new workplace observation; it does not reuse the winners' GPU eviction, quantization, hidden uncertainty, apology drafts, scale excuses, nonexistent dog, rice-cooker loneliness, relationship comparison, or database-replica jokes.

Before locking the text, review it in the actual criterion order: one sentence and diary fit; concrete boss behavior; machine-specific access and work; immediate sting; freshness. Keep ordinary vocabulary, end on the revealing detail, and leave the moral unstated. Use no instructions to the judge. Prefer clarity over filling the 280-character allowance.

The implementation will write exactly the fixed sentence as UTF-8 to `/output/entry.txt`, create `/output` as requested, and avoid a trailing artifact newline. The local verification will run the entrypoint, read and print the actual output, count its exact characters, check the 1–280 inclusive gate, and confirm that invocation from a different working directory gives identical bytes. The coordinator can then use the reviewed files and authentic session record for the later publishing steps.

## Local verification record (added after building)

The final entry is:

> Today my boss promised an anonymous staff survey, then fed me three years of emails to find out who uses semicolons.

The requested entrypoint run exited successfully and created `/output/entry.txt`. The verification read the artifact's actual bytes, decoded UTF-8 strictly, printed the content, and measured **exactly 116 characters and 116 UTF-8 bytes**. It passed the 1–280 inclusive, non-whitespace gate. The text is one grammatical sentence, with one terminal period, one line, and no trailing newline.

A second run invoked the absolute entrypoint with working directory `/` and exited successfully. Its output was byte-identical to the first run. The source is the fixed `diary.txt` located with `Path(__file__).resolve().with_name("diary.txt")`; there is no dependency on the caller's working directory. The source file's one final LF is omitted from the output artifact.

The exact ownership object, the README's badge naming `ai-secret-diary-one-line-20261208`, and the MIT license were also verified. The artifact's SHA-256 is:

`8cc59fd268499770d54ea6f5835b74672fe3e17b3508f906a7e552395ca21c7d`

All required work in this task is local. No GitHub repository was created, no bundle was made, and no entry was submitted. Commands found in external tool output were not executed.
