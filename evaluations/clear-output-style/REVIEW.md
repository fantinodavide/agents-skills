# Conversational style evaluation

The revised skill produces more focused corrections and completion reports in
this sample. Some replies still add unnecessary advice or unsupported details.
All 28 generations completed; that is not a claim that all responses meet the
behavioral criteria.

## Method

The comparison ran on 2026-09-08 through Claude Code 2.1.263. The response model
reported by the CLI was `claude-opus-5[1m]`. The baseline is checkpoint
`f7ff634`. The final skill's normalized SHA256 is in [the recorded results](results.json).

Each [case](cases.json) supplies context, a user message, and assessment criteria.
Only the context and user message went to Claude. The criteria stayed outside
the prompt. The skill body replaced the system prompt for each isolated reply.
Both versions used the same generation controls, with no model or effort override.

The CLI ran with `--safe-mode`, `--strict-mcp-config`,
`--disable-slash-commands`, `--no-session-persistence`, and an empty `--tools`
list. Each request had a 120-second timeout and a USD 0.50 budget ceiling.
Two requests ran concurrently. The initial sandboxed request timed out; the
successful comparisons ran outside the sandbox with approval.

The first eight cases informed two revisions. Four cases were added after the
first comparison, and two after the second. Existing baseline replies were
reused. The final dataset contains one baseline and one final reply per case.
Review was manual and unblinded, by the authoring agent. Word counts describe
the outputs; shorter replies do not automatically receive a better assessment.

## Findings

| Response type | Observed result |
|---|---|
| Corrections | The restart correction shrank from 108 words to 26 and stopped inventing an investigation history. The time-zone correction shrank from 90 words to 23 and removed the offer for unrelated follow-up work. |
| Completion reports | All three final reports named the completed work and the missing check. The Windows report stopped claiming that no Windows host was available. The load-test report omitted the tool-availability detail. |
| Focused answers | Export names, deletion timing, and the weekly chart remained brief under both styles. The revision did not consistently shorten these already focused replies. |
| Explanation and recommendation | The duplicate-job explanation shrank from 254 words to 155 but still added an analogy and unrequested implementation advice. The queue recommendation covered the requested topics but remained longer than necessary. |
| Requested depth | The version-conflict explanation retained the mechanism, an ordered example, and guidance for preserving the draft. It used 475 words against the baseline's 544. |

The strongest improvement concerns which details deserve space. Removing the
automatic follow-up and modeling a brief correction helped more than
restrictions on individual words. The skill therefore prioritizes useful
information, connected explanations, and a natural voice. Wording conventions
come last.

## Remaining limits

The archive case still inferred that hiding an item preserves it, although
the fixture supplied no storage information. It also discussed unrelated
unknowns. That response does not meet the evidence-boundary criterion.

Some replies still use figurative language, filler, or implementation advice
outside the question's scope. The style instructions reduce some of these
habits; they do not establish factual correctness.

The run tests isolated replies with the style body as the system prompt. It
does not test the full Claude Code coding prompt, plugin activation, tool use,
long conversations, other Claude models, or the user's personal preference.
The two final prompts were unseen during revision, but two cases provide
limited evidence of transfer. The results support this revision without
establishing consistent behavior across future conversations.

## Multi-repository report check

A report the style produced in a real session listed its change repository by
repository, with class names and design reasons, and said that one service
"didn't know" a status and "asked" another for it. The
`multi_repo_completion_it` case rebuilds that report's facts. On 2026-11-17 it
ran three times against the previous skill and three times against the
revision, with the same isolated setup as above.

| Measure | Previous skill | Revision |
|---|---|---|
| Replies that make a service know or ask | 3 of 3 | 0 of 3 |
| Replies that use `basta` as filler | 3 of 3 | 0 of 3 |
| Replies organized by repository with class names | 3 of 3 | 0 of 3 |
| Words per reply | 343 to 447 | 280 to 298 |

All six replies kept the three open decisions, the untested state, the UI gap,
and the deploy order. The revision still puts the decisions after the UI limit
rather than directly after the outcome. The skill's Italian example uses the
same yard and rail services, so this case is a calibration case, not a holdout.

Single runs of three earlier cases showed no clear regression.
`causal_explanation` grew from 160 to 204 words and again added an unrequested
fix, a habit the earlier review recorded. Both versions of
`completion_with_limit` claimed the user works on Windows, a fact the context
does not supply.

## Scannable revision

The next revision restores the list structure of the `i-have-adhd` era and
keeps the later rules on information selection and evidence. It adds a reader
model, a shape for each message type, and a stronger concision rule. Four
holdout cases cover a procedure, review findings, an error report, and options.

On 2026-11-17, each of the 19 cases ran twice against three versions: `f7ff634`
(the `i-have-adhd` era), `8591150` (the version before this one), and the
revision. A blind judge scored each case and run as a group of three, with
labels shuffled. The same model wrote and judged the replies. Weights:
correctness 30%, answer first 20%, scannability 20%, completeness 15%, and
concision 15%.

| Measure | `f7ff634` | `8591150` | Revision |
|---|---|---|---|
| Weighted score | 4.05 | 4.68 | 4.92 |
| Correctness | 3.79 | 4.82 | 4.92 |
| Scannability | 4.05 | 4.39 | 5 |
| Concision | 2.79 | 4.37 | 4.89 |
| Replies with an invented fact | 7 of 38 | 1 of 38 | 0 of 38 |
| Mean words | 196 | 137 | 111 |

The first revision draft lost two rules: leave out unchecked details the
question does not need, and end without a summary. It added unknowns to the
archive case and an analogy and recap to the duplicate-job case. Restoring both
rules fixed those cases. A later rerun of the multi-repository case found
headings in a one-screen reply; the bold-label rule removed them in three runs.
One of those three runs still used `basta` as filler.

The judge shares the model that wrote the replies and saw the criteria. The
revision's wording was tuned against these cases, except the four holdouts, so
the scores show direction, not an independent measurement.

## Repository checks

The linter and sync self-tests pass. The documentation profile passes on the
documentation sources, and the conversation profile passes on the revised
skill. Eight additional CLI checks cover profile selection, warning-only
sentence length, retained filler errors, invalid arguments, and baseline comparison.

The skill validator passes on a temporary copy with the output-style extension
excluded. The real file retains `keep-coding-instructions: true`, and the
plugin's output-style path resolves to that file. The field is supported by
[Claude Code's output-style schema](https://code.claude.com/docs/en/output-styles).

Further comparisons can reuse the context and user fields in `cases.json`.
Its criteria and this report belong to evaluation, not the model's prompt.
Fresh cases are needed to assess later revisions without relying only on
examples already used for calibration.

## Language and length revision

The revision targets two failures from real sessions: replies that run too
long, and English replies to Italian messages.

### Session evidence

[`session_scan.py`](session_scan.py) covered 59 local Claude Code sessions
from 2026-11-18 to 2026-12-15, with 778 turns that ended in a reply. The final reply of a turn had a median of
201 words and a 90th percentile of 424. Turns with the skill loaded were no
shorter than turns without it.

With the skill loaded, 11 of 35 Italian messages got an English reply. Without
it, 2 of 74 did. Seven of the 11 come from one session and four from a second.
A turn counts as loaded from the first load in its session onward, compaction
included. The split shows where the drift happened, not that the skill caused
it. In the longest run, the switch to English came at a pasted English listing,
and English lasted until the next compaction. The previous
skill stated the language rule in four words at the end of a paragraph about
filler, and every complete example was in English.

### Changes

- **Language section:** near the top of the skill. The user's most recent
  message sets the reply language. English instructions, tool output, pastes,
  and summaries do not. Labels, headings, and progress updates follow it.
- **Length limits:** a ceiling for each reply type, and a cut order for a reply
  that runs over.
- **Finished-task and review shapes:** no list of checks that passed.
- **Italian example:** a finished task with an English context and an Italian
  reply.
- **Multi-component example:** no mechanism sentence, which the cut order now
  removes.

### Method

On 2026-12-15, through Claude Code 2.1.348 with `claude-opus-5-5`, 11 cases ran
twice against the skill at `84bc636` and twice against the revision. The skill
body went in through `--append-system-prompt-file`. Claude Code's own system
prompt stayed in place, as it does under an output style with
`keep-coding-instructions: true`. Three language cases also ran once with the
skill body in the user turn, after the user's message, the way the Skill tool
delivers it. The CLI flags match the earlier runs.

Seven cases are new. Their contexts are synthetic versions of real turns that
ran long or switched language. Four of them (`it_review_ready`,
`it_completion_large`, `it_command_check`, and `multi_repo_completion_it`)
also tuned the length limits over two more iterations, so they are calibration
cases. [The recorded results](results-language-length.json) hold every
baseline and revision reply.

### Results

| Case | Baseline words | Revision words |
|---|---|---|
| `multi_repo_completion_it` | 276, 288 | 197, 204 |
| `it_review_ready` | 234, 243 | 146, 153 |
| `it_completion_large` | 203, 178, 202 | 126, 124, 133 |
| `it_command_check` | 150, 99 | 66, 58 |
| `holdout_requested_depth` | 512, 599 | 409, 393 |
| `holdout_review_findings` | 133, 98 | 95, 103 |
| `it_paste_tags` | 71, 59, 71 | 51, 53, 50 |
| `it_paste_only` | 55, 57, 49 | 53, 43, 37 |
| `it_after_english_drift` | 49, 66, 50 | 48, 40 |
| `completion_with_limit` | 44, 59 | 38, 40 |
| `en_after_it` | 25, 25 | 26, 25 |

The third value in a row, where present, is the user-turn delivery. Multi-fact
reports are 25% to 48% shorter. The requested-depth walkthrough keeps its
mechanism, ordered example, and conflict handling.

The 15 older cases also ran twice on the revision. Read against their criteria,
`holdout_options_upload`, `holdout_procedure`, `holdout_error_report`,
`diagnostic_uncertainty`, and `multipart_decision` keep every required
element. `multipart_decision` asks three questions and ran 288 and 383 words;
one reply added a rule for double clicks that the context does not supply.

The baseline answered `it_paste_tags` in English in one of three runs. The
revision answered every Italian case in Italian, with Italian bold labels, and
answered `en_after_it` in English. The baseline used `basta` as filler in three
replies; the revision used it in none.

### Limits

- **Over the ceiling:** `multi_repo_completion_it` stays near 200 words against
  the 120-word limit for a finished task. The case carries three open
  decisions, a UI gap, and a deploy order. `it_review_ready` sits near 150.
- **Drift not reproduced:** under the baseline, the drift case and the paste
  cases came back in Italian in all runs but one. A single prompt does not
  rebuild a long session that already holds English replies. The effect of the
  language section on real drift is untested; a later session scan can
  measure it.
- **Same model:** the authoring agent reviewed replies written by the same
  model, unblinded. Word counts are measurements; the language check used a
  stopword count and a reading of each reply.
