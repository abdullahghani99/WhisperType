# Learning from corrections

WhisperType now uses explicit corrections for immediate personalization and for measured model experiments. Saving more recordings alone does not train a model. Recordings provide examples to investigate; your corrected wording provides the target to learn.

## Teach the wording you wanted

In History, choose **Teach correction** beside a dictation. The sent items in Inbox also offer it in their menu. **Correct last dictation…** remains available from the menu bar. Saving records the original input and your correction, updates the displayed history, and never pastes the text again. A stale edit is rejected so it cannot overwrite a newer correction.

The active dictation polisher can retrieve up to two relevant saved corrections. Its normal meaning checks still apply. Dictionary suggestions remain separately approved: approved replacements fix recurring recognition mistakes, while approved terms help recognition of names. Editing text in another app is not automatically observed; use Teach correction to save that feedback.

Settings → Learning displays saved correction counts. Each new dictation records which polishing path ran, whether recovery was needed, how many examples were used, and the exact policy/model identity. Original audio and original outputs remain available.

Meeting details have separate **Teach correction** actions for notes and transcripts. These corrections update the view while preserving the original record. They form separate datasets; they do not silently become dictation training targets. Corrections made against an older, regenerated transcript are excluded.

## A bounded improvement cycle

1. Read the live database and the private reference archive. Ordinary outputs remain observations. Use explicit corrections and screened development references as potential labels.
2. Group normalized identical inputs before splitting training, validation and test sets. Exclude every reserved benchmark input from training. Keep already inspected benchmark batches marked as consumed; use a fresh reserved batch for new policy decisions.
3. Train a small staged adapter on the actual serving model family. Training learns corrected responses, with instruction tokens masked. Cap each experiment and preserve its data, policy and weight fingerprints.
4. Replay the current baseline and candidate on exactly the same inputs. Inspect punctuation, cleanup, preserved questions, numbers, negation, attribution and distinct points. Reference similarity and training loss are not quality scores; archived reference outputs can also contain mistakes or omissions.
   For a code-only policy repair, fresh reserved transcripts can support an independent source-preservation review: freeze the candidate, selection and source assertions before generating outputs, then compare complete baseline/candidate outputs and latency. Record ambiguities in advance and block unresolved changed interpretations. These analyst assertions are not user corrections or training targets, and do not establish recognition accuracy or benchmark parity. Improvements must also appear in separate development cases; unchanged holdout outputs demonstrate nonregression only. Previously requested audio-correction packets remain separately reserved until reviewed.

5. Retain the existing model unless the candidate demonstrates an improvement without meaning regressions. Record the decision and exact evidence. Training scripts never activate a model. A future adapter release must isolate dictation weights from the shared prompt/meeting model, pass the semantic gate and normal release checks, and retain rollback.
6. Repeat when useful feedback or new failure patterns arrive. Skip retraining unchanged data. Notify only for meaningful improvements, failures or decisions requiring input.

## Daily repair work

The daily cycle maintains a private repair backlog and a polishing completion matrix. Each run reviews up to 50 unreviewed observations, then advances an actionable repair through reproduction, a general hypothesis, legitimate-cleanup counterexamples, implementation and complete baseline/candidate comparisons. Existing unresolved evidence is sufficient for engineering; unchanged correction counts block neither policy work nor regression investigation.

Track questions and boundaries, self-corrections and repeats, apologies and uncertainty, literal knowledge versus filler, numeric references, dictionary alignment and distinct clauses/categories separately. A verified bounded fix closes only its stated scope. Keep broader failures open with exact evidence and a next step, rotate to independent work when one item is ambiguous, and resume saved candidates rather than repeating rejected unchanged experiments.

Keep literal source preservation distinct from cleanup quality: preserving an unfinished fragment does not complete its missing meaning. When a phrase could be either a question plus answer or a nominal statement, record the exact unresolved interpretation and the audio or correction evidence needed. A synthetic safety fix can accompany a verified package, but must not be reported as a real dictation-quality gain.

Promotion requires meaning, readability and latency gates, normal release checks, rollback and no-insertion verification while capture and meeting work are idle. New evidence is never permission to interrupt a recording. Keep the existing model unless the separate training and model-release gates pass; observation text and generated suggestions are never automatically correct targets. Report deployed, rejected, continuing and blocked work distinctly.

Prepare a private dataset on the inference host:

```sh
python scripts/learning_cycle.py --database /private/history.sqlite --references /private/references.json --out /private/learning-runs --reserved /private/reserved-inputs.json
```

Add `--train` for a bounded response-only candidate. Use `scripts/evaluate_polish.py` to run actual model/policy replays; its manifest binds the corpus, policy and adapter weights. Never overwrite an evaluated adapter. `scripts/redistill.sh` delegates to this workflow and cannot run the retired unattended 8B promotion path.

## Current model decision

The baseline remains Qwen2.5 14B with Whisper Large V3 recognition. Two 14B adapter experiments were trained and evaluated during the September repair. Neither justified replacement: the response-only candidate increased fallback on the first reserved comparison. They remain rejected experiments. The deployed improvement is the verified copyediting policy, punctuation recovery, correction capture and relevant examples, rather than a claimed fine-tuning win.

This is a measured improvement loop, not a promise that every recording automatically improves model weights or that a finite benchmark proves perfect accuracy.

The reservation ledger is cumulative and mandatory at the command-line entry point. It excludes protected inputs even if a later reference file reclassifies them, or an explicit correction has the same input. Preparation and isolated experiments are distinct from promotion: a staged candidate does not replace the live model.
# Keep deployment and learning aligned

`scripts/deploy_server.py --activate` now installs the matching versioned learning
toolchain after the new server is healthy, if a private learning workspace exists.
The installer checks the bundle, deployed source manifest, loaded policy and model
route, and shares the learning lock. It never prepares data or trains a model.
Previous versions remain available. If synchronization fails, serving remains
healthy but deployment reports the learning failure; the checked learning entry
point continues to refuse drift.

After a deployment made through another route, run
`python3 scripts/sync_learning_toolchain.py --host <server>` from the matching
verified source checkout, then run the private checked entry point. Do not bypass
the policy check or retrain a rejected unchanged candidate merely to clear drift.

## Meeting repair validation

Keep meeting quality work separate from dictation training. Compare actual audio,
speaker turns, complete transcripts and notes, including short interruptions,
one-speaker controls, multiple speakers, real commitments, hypothetical advice
and negation. Invalid voice vectors must not establish a new speaker identity;
uncertain or overlapping segments must not acquire a confident person's name.
Source-backed task excerpts reduce invented actions but do not establish perfect
summary accuracy, complete recall, or universal speaker separation.

A repair of a specific short-call failure does not close long-call diarization,
source-channel preservation, or simultaneous-speech alignment. Preserve original
recordings and old outputs before repairing an existing meeting. Keep unresolved
mechanisms as separate actionable backlog entries with actual evidence and exact
next steps, and carry verified repairs through the normal idle release gates.


## Recording evidence and remaining ambiguity

Completed meetings retain their original `system.pcm` and `microphone.pcm` in a
sibling `.tracks` directory, with versioned `tracks.json` describing the existing
sample-index alignment and microphone padding. These tracks stay private and do
not change the mono upload or playback. An archival failure leaves the raw
journal in place and keeps the completed mix available. Existing mixed recordings
cannot be split back into their original sources.

Speaker attribution must be tested against audio-grounded identities, not merely
fewer uncertain labels or a desired speaker count. Word timestamps that alter
recognized text, or align words to incorrect speaker turns, fail promotion.
Preserve rejected experiments and pursue source-channel evidence independently.
For notes, validate the full conversation, including later retractions, role-play
framing and conditions in another speaker's preceding request.

## Distinct predicates during repeat cleanup

Repeated subjects may be shortened without losing their different predicates.
For three explicit clauses with the same subject and copula, a uniquely aligned
shared-subject output must retain the middle predicate as well as the first and
last. This bounded repair preserves the model's other accepted cleanup and adds
no generation call. Changed actors or tenses, negation, corrections, quotations,
conditional continuations and ambiguous repeated anchors remain outside its
restoration rule. Identical predicates are not restored by this rule.

This does not complete arbitrary repetition or emphasis handling. Acceptance,
duration emphasis, uncertain alternatives and broader question boundaries remain
separate repair mechanisms, with complete-output evaluation required for each.

## Naming proposals in meeting summaries

A summary may attach a proposed name to the wrong subject even when both names
occur in the transcript. For a uniquely attributed explicit proposal, a bounded
repair replaces that mismatched claim with the speaker's exact proposal. An
attached integration claim also needs its own unique source sentence. Accurate
aligned paraphrases stay readable; quotes, reported claims, corrections, multiple
proposals and unsupported compound clauses abstain. Expansions that would exceed
the summary limit leave the original paragraph intact.

This is source-grounded repair of a naming claim, not independent verification
of speaker identity or all summary facts. Wider agreement, attribution and
commitment-recall failures require separate full-output evaluation.

## Explicit acceptance before a follow-up

An initial “Yes, please” can express acceptance independently of the question
that follows. If polishing drops it while retaining the complete question's
words, restore that acceptance and its original sentence-ending emphasis. A
bounded companion rule retains “Yes” before “please go ahead”, “please proceed”
or “please continue” when the rest of the wording is aligned. Neither rule adds
a model call or bypasses the meaning guard.

Quoted text, retractions, corrections, changed wording and unrelated initial
“Yes” clauses are outside this repair. Broader acceptance loss remains open;
this release does not close question-boundary, uncertainty or meeting-summary
work. Compare full outputs and legitimate cleanup, including fresh reserved
evaluation, before promotion.

## Repeated duration emphasis

“Days and days” can express prolonged duration beyond a plain “days”. A bounded
repair restores an explicit repeated plural time unit after “for” or “after”
when the surviving clause has unique unchanged neighboring word anchors. It
keeps the model's other accepted edits, including redundant-preposition cleanup,
paragraphs and lists, and adds no generation call.

Ordinary duplicate words remain eligible for cleanup. Quotations, corrections,
negation, changed anchors, repeated contexts and missing context abstain. Other
duration paraphrases and wider repetition mechanisms remain separate open work.
Validate complete actual outputs, meaningful cleanup and fresh source-based
nonregression before promotion; restoring words alone does not certify fluency.


## Numbered meeting proposals and agreement

The meeting notes repair follows the latest definitions of numbered agenda items
when a speaker explicitly asks to align on one item. For an unambiguous month-end,
month-start or mid-month date anchor in a compound agreement sentence, it can
qualify the date proposal while preserving the separately accepted item.
Ambiguous shared dates, hypothetical or quoted references, later approvals and
corrections abstain. It adds no inference calls and changes neither dictation
polishing nor capture, speaker assignment or text delivery.

This is a bounded summary repair. Other conditional agreements, accepted-request
recall, mixed speaker attribution and broader date language remain separate work.
Evaluation compares complete notes and preserves original source evidence; a
passing finite sample is not a claim that every meeting note is correct.


## Polite requests inside a run-on sentence

A bounded punctuation repair separates an aligned “can/could/would/will you
please” request from its preceding context and following “I'm/I am” aside when
the complete request and nearby words survive. It preserves accepted comma
cleanup and changes only sentence punctuation and initial capitalization.
Reported or quoted wording, hypothetical and nominal clauses, corrections,
ambiguous anchors and later explanations that the speaker is quoting rather
than asking abstain. No extra generation call is added.

This does not resolve all long dictations or reported-question boundaries.
Track remaining mechanisms separately, and validate complete outputs rather
than counting an added question mark alone as a quality improvement.

## Device operating-state complements

An explicitly requested device state can be lost when a model shortens a
sentence. A bounded repair retains an omitted “on” or “off” after an unchanged
need, want, keep or leave predicate and before an aligned temporal complement.
The predicate and neighboring word anchors must be unique and unchanged.
Locations, calendar-day attachments, quotations, corrections and changed
predicates abstain. Accepted filler and repeat cleanup stays intact; the repair
adds no generation call and still passes the existing meaning checks.

This covers aligned operating-state omissions only. It does not establish
complete predicate preservation or close broader punctuation, uncertainty,
emphasis, recognition or meeting repairs. Actual complete-output comparisons
and independent reserved evaluation remain required for promotion.

## Coordinated repetition alignment

Repeated “over and over” or “tons and tons” phrases are aligned as complete
runs. A partial pair match could previously insert another repetition into an
already preserved longer run. The repair now preserves the source run under
unique unchanged neighboring words and leaves aligned equal runs unchanged.
Accepted cleanup and rephrased emphasis outside that alignment remain intact.

Quotes, explicit corrections, sentence-boundary changes and duplicate ambiguous
phrases abstain. This repairs a bounded repetition mechanism; broader adverbial
emphasis, uncertainty, punctuation and meeting quality remain separate work.


## Direct deletion instructions in meeting notes

A concise summary can omit a brief instruction from a different topic. A bounded
source-excerpt repair retains an omitted direct deletion hold, its speaker label
and an adjacent explanation. A short interrupted causal continuation is marked
with an ellipsis; wording from another speaker is never joined into that quote.
The excerpt appears under Instructions stated, separate from accepted tasks
and collective decisions. It does not infer the object of an unfinished reference.

Quoted, hypothetical, historical, retracted and ambiguous instructions abstain.
Existing summaries, other sections and model calls remain unchanged. This closes
only the tested direct-deletion scope. Wider cross-topic recall, recognition,
speaker identity and final-disposition interpretation remain separate work and
require complete-output comparisons and fresh independent meeting evaluation.


## Punctuation inside explicit numeric ratings

Keep a uniquely aligned phrase such as “a full 9 on 10” intact when punctuation
recovery inserts a comma or sentence break inside it. This bounded repair changes
only interior punctuation with unchanged numeric values and relation words. It
preserves neighboring sentences, questions and accepted cleanup, with no extra
model call. Changed wording, dates, decimal denominators, quotations, corrections,
repeated ambiguous anchors and list boundaries abstain. Broader numeric references
and question boundaries still require their own evidence and release gates.


## Coordinated update topics

An opening update question can lose its second topic during cleanup. A bounded
repair restores a distinct omitted “and on” topic when the complete first-topic
question and following sentence anchors remain unchanged. It retains accepted
cleanup elsewhere and adds no model call. Shared-preposition cleanup, repeated
topics, quotes, corrections, withdrawals, conditional scope, changed anchors and
topics already present elsewhere abstain. Existing meaning validation still runs.

This covers exact topic alignment only. Rewritten first topics and separately
omitted questions remain open mechanisms. Compare complete actual outputs and
fresh source-based nonregression before promotion; synthetic checks alone do not
establish a real dictation-quality improvement.


## Questions before an alternative action

A model can remove a complete independent question between a statement and an
“Or let me/us” alternative. A bounded repair restores the source question and
connector when unique four-word statement/action anchors remain adjacent in the
accepted output. It preserves other accepted cleanup and adds no generation call.
An explicit source boundary is required; reported, conditional, corrected,
answered, repeated and ambiguous questions abstain. A surviving direct question
also abstains so an existing paraphrase is not duplicated.

This closes only the aligned question-plus-alternative omission mechanism.
Missing connectors beside retained questions, rewritten anchors and other
alternative forms remain separate work. Promotion still requires complete actual
comparisons, fresh source-based evaluation and idle no-insertion verification.


## Interrupted meeting requests

A request for a list or document can be split across turns by brief acknowledgments.
A bounded recovery retains the exact chronological exchange when an unfinished
direct request resumes with the same speaker and an explicit specification.
The excerpts remain separate from action items: an acknowledgment before the
last detail does not establish acceptance of that detail. Existing complete
request summaries are preserved without unnecessary repetition.

Conditional, quoted, withdrawn, incomplete, ambiguous-speaker and multiple-request
contexts abstain. This adds no model calls and changes neither capture nor
speaker assignment. It closes only interrupted request recall; acceptance,
owner inference and wider note accuracy need separate source-grounded evaluation.

## Recipient alignment

A sentence-final prepositional object can change the intended recipient even when
all content words survive. Restore it only when the preceding final clause is
otherwise aligned, and keep surrounding cleanup. Quotes, reported speech, explicit
corrections and changed contexts require separate evidence; a passing narrow
recipient repair does not close those broader mechanisms.


## Opposing reasons in meeting summaries

A proposal and an objection can mention the same topic while supporting opposite
positions. The notes renderer checks a narrowly aligned case where a summary
attaches an explicit opposing speaker’s reason to the named proposer. It removes
that unsupported purpose and appends the source speaker’s exact objection and
reason. It does not generate a replacement explanation or change the model prompt.

The repair requires adjacent, same-speaker source passages and a unique match for
the named proposer, topic and rationale. Shared reasons, withdrawn objections,
quoted or hypothetical speech, uncertain speakers and unmatched topics remain
unchanged. The repaired summary must fit the existing length limit. Acceptance
requires actual complete-output improvement and independent source-based meeting
nonregression, including retained commitments and requests. This bounded repair
does not close broader summary fidelity, speaker separation or timing recall.


## Standalone repeated exclamations

When a source contains three to eight comma-separated repetitions as a standalone
exclamation, a shortened output can lose deliberate emphasis. The repair restores
the source count only when the output still contains at least two repetitions of
the same word, the exclamation remains, and neighboring words align uniquely.
It retains other accepted cleanup and adds no generation call.

Ordinary grammatical restarts, function-word fragments, quoted or corrected speech,
changed context, paraphrases and single-word outputs abstain. This is a bounded
source-preservation repair; it does not establish that every ASR repetition was
intentional. Other repetition mechanisms and ambiguous spoken fragments remain
separate work. Promotion requires full actual comparisons and fresh source-based
meaning, cleanup and latency checks, followed by normal idle release verification.


## Relative-time meeting commitments

A complete first-person action promise can begin with an explicit numeric
“in” or “after” minute/hour duration. Recover the full source quotation rather
than dropping its timing or calculating a deadline. Keep same-sentence conditions
and preceding conditional questions. Uncertain speakers, predictions, quotations,
hypothetical examples, incomplete objects and nearby revisions do not qualify
for this automatic recovery.

Validate complete actual notes against their source, including later task-object
or timing changes. Retaining one omitted promise does not resolve all regional
qualifications, chronology, identity corrections or speaker attribution. Prompt
changes that improve an entity name while inventing facts or losing commitments
must remain rejected. Keep each unfinished mechanism in the private backlog and
rotate to independent repairs when one approach fails.


## Capability qualifications in future attempts

An explicit capability qualification can disappear when a future “try if we can”
clause becomes “try to.” Restore it only when the actor, optional additive word
and complete surviving predicate align uniquely. Keep other accepted cleanup;
quotations, reported speech, corrections and changed scope abstain. This bounded
repair does not certify all uncertainty or condition handling. Previously consumed
failure cases can support reproduction, but remain excluded from training and
cannot count as fresh evaluation again. Freeze independent source contracts and
compare complete outputs before release.


## Weight acceptance and extra fees in meeting notes

A statement that parcels have no weight limit can still be qualified by regional
thresholds and extra charges. Retain a unique adjacent, same-speaker qualification
as an exact source quotation when a summary omits the fee context. Keep noisy
threshold examples as the speaker stated them rather than inferring tariff facts.
Existing summaries and commitments remain, and no model call is added.

Historical or contrasting services, corrections, quotations, hypothetical contexts,
uncertain speakers, multiple candidates and expansions beyond the summary limit
abstain. This closes only the aligned threshold/fee excerpt mechanism. Broader
service scope, chronology and speaker identity remain separate work. Full actual
comparisons and independent source-based nonregression precede normal idle release;
finite tests do not establish universal quality or Wispr parity.


## Completed facts after an abandoned obligation

A false start ending in an ellipsis must not turn a subsequent completed past
statement into a future requirement. A bounded repair retains two terminal
same-actor past clauses when a repeated regular verb was merged into the
abandoned obligation. It restores only exact source wording and preserves the
aligned preceding output, without another model call.

Corrections, quotations, conditions, changed actors or predicates, ambiguous
verb forms and unmatched context abstain. This closes only an evidenced restart
mechanism; arbitrary fragments, past/future corrections, uncertainty and question
boundaries remain separate work. Full-output comparisons, legitimate-cleanup
controls and a fresh reserved source-preservation gate are required for release.


## Ordering adjuncts between questions

An introduced break before “first of all and then” can attach the first ordering
phrase to the second question. A bounded repair moves that break after “first
of all” only when the complete source and output question spans align, allowing
grammatical articles. It preserves both questions and the other accepted cleanup.

Existing source boundaries, quotations, corrections, changed words and duplicate
matches abstain. This does not repair every temporal or additive attachment;
missing connectors, reported questions and sentence-final additive phrases remain
separate mechanisms. Require actual complete comparisons and a fresh reserved
nonregression gate before releasing, without changing capture or adding a call.


## Detached sentence-final additive phrases

A punctuation recovery can separate a sentence-final “as well” into its own
fragment. Reattach it only when the source has no preceding sentence break,
neighboring anchors are unique, and the complete word sequence is unchanged
apart from “um” and “uh” hesitation cleanup. Existing source boundaries, quotes,
corrections, changed words and ambiguous duplicate spans abstain. Preserve all
other accepted punctuation and the following question; add no model call.

This closes only the aligned detached-fragment mechanism. Missing connectors,
rewritten clauses and broader additive scope remain separate work. Previously
consumed development comparisons must be followed by fresh reserved meaning,
cleanup and latency review, then normal idle release and no-insertion verification.


## Receipt-conditioned meeting promises

An explicit first-person promise beginning “Once we receive” or “Once I receive”
can be omitted from action items. Retain the full source quotation, including
receipt conditions, original timing and speaker label. Apply the same checks
to model-selected excerpts so a shortened quote cannot discard a question mark
or restore a nearby withdrawn promise.

Quoted, reported or hypothetical wording, uncertain owners, duplicate passages,
incomplete objects and nearby revisions abstain. This adds no model call and
does not change recording, diarization or dictation. Embedded promises,
cross-turn acceptance and wider summary recall remain separate work. Complete
actual outputs and independent source-based review are required before release;
finite nonregression evidence does not establish universal meeting quality.

## Numeric source relations

An unqualified number after an invoice source preposition is not evidence of a monetary amount. The bounded repair restores the explicit source relation only when the entire unique clause aligns, leaving useful cleanup elsewhere intact. Amounts already stated with “for”, currencies, ranges, quotations, corrections and changed clauses remain separate controls. Source preservation does not establish that recognition identified the entity correctly.

Keep omitted interior recipients and unspoken currency symbols as separate mechanisms in the private backlog. An unchanged fresh comparison shows nonregression, not a new quality gain or completion of broader number handling.

## Transfer recipients inside clauses

A surrounding first-person statement does not authorize changing the recipient of a transfer. Restore a substituted recipient only when a unique complete clause, including its noun object, otherwise aligns. Independent surrounding grammar can still improve. Keep missing recipients, quotation ownership and multiple-recipient changes as separate mechanisms; a bounded substitution repair does not close broader perspective preservation.

## Final noun emphasis

A single noun after an explicit intensifier can carry deliberate emphasis. The bounded terminal repair requires the complete final sentence to align except for the omitted modifier, with matching punctuation and unique anchors. Keep correction handling, quoted ownership, unfinished tails and broader repetition as separate mechanisms. Preserve legitimate cleanup outside the sentence, and report actual complete comparisons separately from guard tests.

## Embedded sharing plans

An embedded first-person sharing plan can be lost from meeting notes. Retain a uniquely attributed source excerpt, including its full trailing condition or uncertain follow-through, in a separate Plan excerpts section. An unfinished spoken tail remains unfinished; the excerpt does not imply an accepted testing task. Keep summaries and existing complete action excerpts intact.

Quoted, hypothetical, withdrawn, uncertain-owner and duplicate contexts remain controls. Compare complete actual outputs on development sources and a separately reserved long meeting before release. Unchanged fresh summaries establish limited nonregression only; causal inventions, other omitted promises, commercial scope and speaker attribution remain separately actionable work. Preserve old notes before adding a live-verified excerpt to an existing meeting.

## Conditional pronoun referents

A noun spoken after a conditional pronoun predicate can identify what the speaker means. Restore a uniquely omitted noun phrase only when the complete question otherwise aligns, including punctuation. A moved or repeated referent may be legitimate cleanup; corrections, reports, changed predicates and unfinished questions must not acquire a guessed noun. Preserve useful cleanup outside the question.

This closes only an aligned conditional appositive omission. Broader descriptive attachments, rewritten questions and invented completion of unfinished tails remain independent work. Compare complete actual outputs and fresh reserved sources, and retain the original audio for idle no-insertion verification.

## Discourse-prefixed sharing promises

Meeting notes retain complete, uniquely attributed sharing promises beginning
with “So I will…” or “Then, I will…” when the object is explicit. Recovery keeps
the original sentence, conditions and speaker label. Questions, predictions,
reported or hypothetical speech, incomplete objects, uncertain owners and nearby
retractions do not qualify for this added recovery path. Existing model-selected
excerpts still have separate limitations; this change does not resolve all action
extraction or summary attribution issues.

Validation compared complete generated baseline/candidate notes on six retained
meetings and twelve synthetic controls, then one newly reserved long meeting
selected before source review. One omitted real sharing promise was recovered;
the five other retained meetings and the fresh meeting were unchanged. Summary
condensation and conditional excerpts remained intact. A separate causal-summary
prompt candidate failed its observed target and was rejected. No weights or
dictation policy changed; finite comparisons do not establish general accuracy.

## Punctuation across repeated pronouns

When punctuation recovery drops one of two adjacent identical pronouns, word
alignment can mistake the object of one clause for the subject of the next.
For example, projecting “When I ask, you answer” onto “When I ask you, you
answer” used to add a second comma before the object. Recovery now preserves
the original clause comma and both pronouns without adding that misplaced
comma. Other aligned punctuation remains available.

The change is limited to this ambiguous alignment for “you” and “it”. It does
not remove repeated emphasis or reinterpret quotations and existing commas.
Complete actual development comparisons recovered one observed failure while
eleven controls remained unchanged, including useful filler cleanup and
question punctuation. Model weights, prompts and meeting processing are unchanged.
Broader punctuation, emphasis, uncertainty and meeting-summary issues remain
separate open work; finite tests do not establish general accuracy.


## Method questions with causal explanations

A long question about the best way or method to do something can retain a final
period when both copyediting and punctuation recovery miss its speech act. A
bounded source-aligned repair adds the question mark while retaining every
word and the causal explanation. Nominal subjects, quoted language, separate
plans or questions, explicit boundaries and incomplete tails abstain.

An accompanying recipient repair retains an omitted recipient only when all
surviving words and quotation ownership align. It preserves ordinary hesitation
cleanup and abstains when a prepositional recipient already survives. These
recipient gains are synthetic development evidence. They do not establish a
real dictation-quality improvement on their own.

Complete actual development comparisons recovered one observed causal question
and retained independent cleanup. Wait-prefixed requests, multiple question
boundaries, nominal false questions and wider recipient rewrites remain separate
open work. Promotion requires independent fresh meaning and latency review,
normal release checks, rollback and idle original-audio verification without
inserting test text. No weights or capture behavior change.


## Terminal alternative qualifiers

A terminal “or what” can express a real alternative or uncertainty. Preserve it when its unique neighboring source context still aligns, while keeping useful article and hesitation cleanup. Embedded what-clauses, quotations, corrections, repeated tails and duplicate anchors remain separate controls. This bounded restoration does not close broader uncertainty, question-boundary or fragment cleanup work. Compare complete actual outputs and an independently reserved source gate before normal idle release and original-audio verification without application insertion.


## Repeated degree around deictic cleanup

A repeated degree adverb may retain its intensity when a sentence-final here/there or over here/there is shortened. The repair requires a unique surviving clause/head context and leaves other edits intact. New fallback alignment abstains on quotations, explicit corrections, changed content heads, nonterminal deictics and duplicate contexts. This bounded mechanism does not close coordinated quantity or duration repetition, multiple identical runs, speaker stance or broader punctuation. Compare complete outputs and meaningful cleanup before a reserved source-based gate; isolated restoration tests alone are not a quality win.


## Operational compound noun heads

A determined operational compound names its head: a credit hold is not simply credit. Bounded restoration preserves hold/check/review/alert after the supported fraud/credit/payment/security/compliance modifiers when neighboring source and output contexts align uniquely. Existing quotation and correction exclusions remain. Test ordinary stutter cleanup, explicit noun replacements, command boundaries and duplicate contexts alongside complete output comparisons. Quoted, undetermined, paraphrased and boundary-ambiguous compounds remain separate mechanisms; restoring an omitted head does not establish recognition accuracy or close the broader item.


## Wait-prefixed question punctuation

A single lexically aligned sentence beginning with “Wait” and auxiliary–subject inversion can retain its interrogative punctuation after conservative recovery. The bounded repair preserves the whole utterance, including causal explanations, uncertainty and emphasis. It abstains on quotations, correction wording, nominal reporting/evaluative predicates, unfinished tails and independent statement continuations. It does not infer internal boundaries for long multi-question passages or establish general fragment-cleanup correctness.


## Completed actions after a request recap

A generic “which I did” can conceal a separately stated completed action and imply that every requested action was performed. For a uniquely aligned simple request, expand that recap from the explicit source completion clause, retaining its recipient and emphatic auxiliary. Require an absent second predicate and an aligned following boundary so actions moved into another sentence are not duplicated. Keep valid duplicate-action cleanup, already complete rewrites, reported and conditional frames, retractions, uncertainty and changed actors as controls.

This closes only the aligned simple-request recap mechanism. Wider request heads, negated or uncertain action clauses, mixed actors and same-verb distinct objects remain separate work. Compare complete model outputs and useful cleanup, then reserve independent sources before promotion. Preserve the original recording for idle no-insertion verification; no new generation call, model prompt or weight change is required.
