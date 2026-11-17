# Technical documentation evaluation

This report covers v0.6.0, available at commit `69c9e7d`.
Later skill revisions are outside this comparison.

The revision produces shorter documentation in seven of eight cases, with no
storytelling. Some replies still add unnecessary detail or unsupported claims.
Generation success does not establish documentation correctness.

## Method

The comparison ran on 2026-09-08 against checkpoint `d051ac6`. Claude Code
reported the response model as `claude-opus-5[1m]`. Each version received the
shared rules, its skill body, and its worked examples in the system prompt.
Each user prompt contained the complete [fixture](panel_fixture.py), the
[case](cases.json) context and request, and an explicit concision instruction.
Assessment criteria stayed outside the prompt.

The CLI used safe mode, strict MCP configuration, disabled slash commands,
no session persistence, and no tools. Each request had a USD 0.50 ceiling and
a 120-second timeout. Two requests ran concurrently, without model or effort
overrides. All 16 fresh generations completed.

Two exploratory comparisons informed the revision. All eight cases were seen
before this final comparison, including those retaining `heldout_` identifiers.
Review was manual and unblinded, by the authoring agent. This run does not test
unseen tasks, plugin activation, tool use, or other models.

## Findings

Counts use whitespace-separated words, including Markdown and code.
Total output falls from 1,613 to 994 words; length alone is not a quality score.

| Task | Checkpoint → revision | Assessment |
|---|---|---|
| Directory correction | 160 → 63 | Returns a paragraph and distinguishes guidance from enforcement. Its exhaustive failure claim omits JSON parse errors. |
| Panel help | 181 → 77 | Preserves active settings on failure and routes correction to an operator. Error examples add avoidable length. |
| Failed reload | 275 → 111 | Distinguishes active settings from the invalid disk file. Adds an unsupported `panel.py` command. |
| CLI validation | 290 → 160 | Gives the command, output, exit status, and absence of changes. Drops the shell-specific exit-status command but retains excess detail. |
| Reference and page update | 281 → 216; 218 → 162 | Covers defaults, zero, reload timing, and valid examples. Still adds validation material and describes actual refreshes that the fixture does not perform. |

The API entry states the predicate and absence of refresh or timer-reset effects,
but adds a table that repeats the prose. Startup troubleshooting supplies the
correction, but incorrectly places validation before instance creation and adds
an unnecessary validation command.

## Targeted revision

On 2026-11-17 the skill gained four edits. Lookup values such as defaults,
outputs, and exit codes go in a table or labeled list. A procedure's final check
must come from the source. Software takes literal verbs. Handoff notes stay
outside the document, one sentence per discrepancy or verification limit. The
shared rules now state a paragraph's point in its first sentence, show two
collection entries only when the shape is unclear, and quote only errors the
reader must recognize.

Each of 12 cases ran twice against `d051ac6`, `24247df`, and the revision. Four
new holdouts cover a rate-limit reference, a CLI reference, Italian
troubleshooting, and the repository-scope rule. They supply source facts instead
of the fixture. A blind judge scored each case and run as a group of three, with
shuffled labels. Weights: correctness 30%, scope 15%, findability 20%,
completeness 20%, and concision 15%.

| Measure | `d051ac6` | `24247df` | Revision |
|---|---|---|---|
| Weighted score | 3.63 | 4.65 | 4.83 |
| Scope | 2.83 | 4.58 | 4.88 |
| Findability | 3.21 | 4.33 | 4.75 |
| Concision | 2.38 | 4.25 | 4.67 |
| Documents with an invented fact | 3 of 24 | 0 of 24 | 0 of 24 |
| Mean words | 326 | 194 | 156 |

A full rewrite tried first scored 4.56 and averaged 246 words. It added a reader
model and a shape rule for each section type, and it dropped the short example
and the concision anchors. Its documents repeated tables, appended writer
notes, and invented a log check to close a procedure. The targeted edits kept
the existing structure.

The same model wrote and judged the documents, and the eight fixture cases were
seen before this run. A two-case check of `todo-list` with the old and new
shared rules showed the same numbered shape and similar length.

## Verification

Fixture checks, linter and sync self-tests, skill validation, and repository
lint checks pass. All eight generated JSON examples parse and load through the
fixture. Recorded source hashes match the final files. [The results](results.json)
preserve complete replies and prompt hashes for inspection.

The revision improves scope and length in this sample. Generated documentation
still requires factual and editorial review.
