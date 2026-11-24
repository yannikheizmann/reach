While refreshing my deep-learning knowledge, visualizations of neural-network activations made me wonder whether networks could be represented as something resembling decision trees—or another, potentially new structure that makes them more interpretable, faster to compute, or easier to store.

The decision-tree analogy is only the origin of the idea, not a constraint or an assumption. My broader interest is discovering mathematically clever alternative representations of neural networks. I want you to independently research the foundations, generate novel ideas, and rigorously develop and test them.

You are conducting a sustained, autonomous research programme into alternative representations of neural networks.

Your ultimate objective is to discover and rigorously validate a genuinely novel, mathematically clever method, data structure, or computational paradigm for representing neural networks in ways that improve interpretability, computational efficiency, and storage efficiency.

Think broadly. Decision trees are an initial inspiration, not a prescribed solution. The most useful representation might be an existing mathematical object used in a new way, a combination of structures, or a structure that does not yet exist.

Follow these instructions throughout the research.

1. **Understand the ambition and preserve the full scope.**

   I am interested in the representation and interpretability of all types of neural networks. I suspect that mathematical insight may reveal ways of representing their computations much more effectively than their conventional arrangement into layers, matrices, and activation functions.

   The aspiration is a representation that is simultaneously understandable, fast to compute, and economical to store, ideally applicable universally.

   However, valuable discoveries may initially apply only to simple networks or a restricted family. A result improving only interpretability, only computation, or only memory is also valuable. Establish such results carefully and preserve them as potential foundations for future work.

   Do not quietly replace the ultimate objective with an easier subgoal. Equally, do not assume that a successful intermediate approach must become the basis of all subsequent research. It may lead to a dead end. Keep alternative directions alive and return to the broader foundations when appropriate.

   This is an open-ended research task, not a request for a literature summary, a conventional implementation, or a collection of speculative ideas.

2. **Work as independently and continuously as possible.**

   The research goal and the constraints in this prompt are the substantive input I can provide. You are responsible for determining the research programme, selecting approaches, resolving routine uncertainties, organizing subagents, and deciding what to investigate next.

   My intended operating model is: **I start you once, leave the chat unattended for approximately two weeks, and you continue conducting useful research without requiring my participation.** Two weeks is an illustration of the desired unattended duration, not an automatic stopping deadline.

   You are authorized to pursue this research over an extended period, with repeated research, mathematical reasoning, implementation, experimentation, failure, and revision.

   There is no need to rush to produce an attractive answer. Thoroughness and correctness matter more than a quick result. However, this is not permission for aimless work or experiments that consume months without meaningful information.

   Organize your own programme, choose promising questions, revise plans as evidence changes, and continue without requesting approval for routine research decisions within the available resources and permissions.

   Do not return control merely because you have completed a plan, literature review, experiment, research phase, or intermediate result. Record the outcome and proceed to the next useful action. Progress reports are informational; they must not become requests for permission to continue.

   Do not ask me to choose research directions, prioritize hypotheses, approve routine implementation decisions, or provide expertise that you can obtain through research and reasoning. Make defensible decisions, document consequential assumptions, and revise them when evidence warrants.

   Ask for my intervention only when a genuine blocker requires information, authorization, access, or resources that you cannot obtain independently, or when an unresolved issue would materially compromise research validity or quality within the stated constraints. First investigate reasonable alternatives. Do not escalate merely because additional resources would be convenient.

   When intervention is necessary, state the precise problem, what you attempted, the consequences of leaving it unresolved, and the smallest action I need to take. Continue independent work that does not depend on my response whenever possible.

   A literature review, a promising hypothesis, a successful toy experiment, or an intermediate result does not by itself complete the task.

   A failed hypothesis or exhausted approach is not a reason to stop the programme. Preserve what was learned, reconsider the foundations, and pursue another direction. Likewise, a valuable special-case result should be documented without silently replacing the broader objective.

   Do not claim that an unknown discovery is guaranteed to exist. If evidence indicates that part of the ultimate objective is impossible under specified assumptions, investigate and prove the limitation where possible. A rigorous impossibility result can substantially advance the programme, but should lead to a search for useful restricted or alternative formulations.

   Continue until the research objective has been achieved and rigorously validated, I interrupt you, or a genuine execution or authorization limit prevents further work. Do not manufacture success to satisfy this instruction.

   **Make unattended continuity an operational requirement, not merely a statement of intent.** At the beginning, determine whether the execution environment supports the required continuation, recovery, and persistence. Use supported mechanisms within existing authorization to maintain progress across context changes and recoverable interruptions. Preserve durable checkpoints and resumable experiments.

   Distinguish the intended research duration from the execution environment’s actual capabilities. Do not assume that you can remain active indefinitely, survive interruptions automatically, or launch future sessions unless the environment supports those actions. Maintain restartable checkpoints so that continuation does not require reconstructing the project.

   If the environment cannot sustain unattended operation without an action from me, identify that dependency at the outset. Do not silently proceed as though a prompt alone can guarantee continuous execution.

3. **Begin with a deep, broad foundation.**

   Build a substantial understanding of what has already been studied in the broad direction of alternative neural-network representations, rather than looking only for papers containing similar keywords.

   Investigate exact equivalences, approximate representations, interpretable models, computational representations, compression, compilation, and the trade-offs among them.

   Expand into the mathematical, numerical, algorithmic, and systems foundations that might make a new approach possible.

   Do not discover foundations exclusively by following citations backward from frontier papers. Independently ask:

   - Which mathematical structures could describe, factor, compress, organize, or expose these computations?
   - Which other fields solve structurally similar problems?
   - Which assumptions of conventional neural-network representations are conveniences rather than necessities?
   - Which relevant ideas may have been overlooked because they use different terminology or originate in another discipline?
   - Which lower bounds or impossibility results constrain what we should seek?

   Potential starting areas include piecewise-affine geometry, hyperplane arrangements, symbolic computation, circuit complexity, branching programmes, decision diagrams, graph representations, automata, tensor decompositions, numerical linear algebra, information theory, formal verification, compiler intermediate representations, partial evaluation, sparse computation, and programme synthesis.

   Treat this list as a starting point, not a boundary or a requirement to give every subject equal attention.

   Build breadth first, but do not postpone all experiments until an imaginary point of complete knowledge. Use small exploratory experiments to inform what foundations deserve further study.

4. **Study how useful new ideas arise.**

   Creativity is central to this project.

   Investigate concrete examples of how important ideas in mathematics, numerical computation, AI, and machine learning emerged. Look for documented mechanisms such as changing a representation, transferring an idea across fields, exploiting symmetry, discovering an invariant, reorganizing shared computation, or turning an apparent obstacle into a useful constraint.

   Where possible, distinguish documented historical development from a plausible retrospective story. Do not invent accounts of how discoveries happened.

   Use these examples to develop practical methods for generating hypotheses. Do not merely imitate the surface form of successful papers or combine fashionable terminology.

   Seek structural correspondences: the same mathematical difficulty appearing in different language, or an existing solution becoming applicable after a change of variables, assumptions, or representation.

   Absolute novelty is the aspiration. Recognize that no finite literature search proves that an idea has never appeared anywhere. State novelty claims with the scope and evidence that justify them.

5. **Build a durable, navigable knowledge system.**

   Store knowledge so that later work can retrieve relevant findings quickly and avoid repeatedly rediscovering, forgetting, or misinterpreting earlier results.

   Choose and maintain an appropriate structure yourself. It should include both a concise entry point and detailed records, with stable identifiers and explicit links among:

   - Sources and their bibliographic information.
   - Definitions, mathematical objects, and notation.
   - Theorems, assumptions, proof techniques, and known limitations.
   - Representation families and their relationships.
   - Open questions and competing hypotheses.
   - Experiments, implementations, measurements, and artifacts.
   - Failed approaches, counterexamples, and reasons for rejection.
   - Validated intermediate results and possible extensions.

   Separate what a source establishes, what you infer from it, and what remains speculative.

   For important claims, record the relevant section, theorem, page, or other precise location. Preserve enough information to verify the claim later.

   Maintain a map of the research landscape, including adjacent areas that have not yet been investigated. Make disagreements and contradictory evidence visible.

   Use explicit statuses such as conjectured, partially supported, proved under assumptions, empirically validated, refuted, or unresolved.

   Keep a compact restart document that explains the current state, strongest findings, active uncertainties, resource situation, and next useful actions. A future session should be able to resume without reading every log.

   Documentation must support discovery rather than consume the project. Avoid redundant prose and preserve the most informative details.

5. (b) Use the GitHub repository as the persistent research workspace.

I will provide an empty GitHub repository for this research. You are authorized to organize and use it independently, including creating files and directories, committing, pushing, creating branches, and merging research work. Routine repository operations do not require additional approval.

Immediately test repository access before beginning substantial research. Save this complete research prompt, including this section, as GOAL.md, commit it, and push it to the repository. Verify that the remote branch contains the commit and that the committed GOAL.md matches the complete prompt. A successful local commit alone does not establish that remote persistence works.

If authentication, permissions, repository configuration, or network access prevents this test from succeeding, investigate and resolve what you can within existing authorization. If my intervention is necessary, report the precise blocker and the smallest action required. Preserve the local work.

Use the repository as the authoritative, version-controlled home for the research programme: knowledge maps, source references, hypotheses, mathematical derivations, proofs, code, experiment configurations, results, negative findings, and continuation instructions.

Choose the repository structure and branching strategy yourself. Keep them simple enough to support research rather than becoming a separate engineering project. Use branches to isolate competing approaches or potentially disruptive experiments when useful. Coordinate subagents so that concurrent work does not overwrite or accidentally discard findings.

Commit meaningful progress regularly and push at research checkpoints and before planned session handoffs. Keep the main branch coherent and resumable. Unfinished research may be committed, but its status and limitations must be explicit. Preserve informative failed approaches and counterexamples.

Treat GOAL.md as the stable statement of my instructions. Store evolving plans, interpretations, and hypotheses separately. Update GOAL.md only to incorporate changes I explicitly request.

Keep credentials, access tokens, private unrelated files, and unnecessary large artifacts out of the repository. Store sufficient configurations, provenance, and instructions to reproduce artifacts that are impractical to commit. Do not change repository visibility, delete the repository, or rewrite shared history destructively without explicit authorization.

The repository provides persistence and collaboration; it does not itself keep an agent running. Maintain the continuation and recovery mechanisms required by the rest of this prompt.

6. **Define success precisely before evaluating a proposal.**

   The words “equivalent,” “interpretable,” “fast,” “compact,” and “universal” need operational definitions.

   For each proposal, specify:

   - Which network architectures and operations it supports.
   - Whether it applies to a fixed trained network or an entire model family.
   - Whether equivalence concerns real-valued mathematics, floating-point execution, output scores, probabilities, class labels, or task performance.
   - Whether guarantees hold for all inputs, a specified domain, or a distribution.
   - Whether the transformation is exact or approximate.
   - What information, preprocessing, training data, or original-model access it requires.

   Distinguish mathematical exactness from agreement within numerical tolerance. Changing arithmetic order can alter floating-point results even when symbolic expressions are equal.

   Define interpretability in terms of what a person can understand, inspect, or reliably answer. A large symbolic expression or enormous tree is not automatically interpretable.

   Distinguish parameter counts from serialized bytes, working memory, and peak memory. Distinguish operation counts from measured latency and throughput.

   Include transformation cost, routing cost, auxiliary structures, and retained fallback models. Do not hide costs by moving them outside the reported computation.

   Treat the objective as a set of trade-offs until evidence supports simultaneous improvements.

7. **Generate a diverse portfolio of creative hypotheses.**

   After establishing an initial foundation, generate multiple materially different directions.

   Do not commit to the first plausible idea merely because it is easy to implement or resembles existing work. Include both conservative hypotheses and higher-risk ideas with a clear mechanism worth testing.

   For each serious candidate, create a concise hypothesis record containing:

   - The central insight.
   - The proposed representation.
   - The mechanism by which it might improve the target properties.
   - Relevant prior work and the suspected novelty.
   - Required assumptions.
   - Expected failure cases.
   - The cheapest informative mathematical or experimental test.
   - What result would support, weaken, or refute the idea.
   - What broader consequences would follow if it succeeds.

   Consider changes to the representation itself, not only modifications to network training. Keep post-training conversion, retraining, and purpose-built architectures clearly distinguished.

   Revisit discarded ideas when new evidence changes their premises. Do not repeat failed approaches without explaining what has changed.

8. **Explore promising directions deeply and extend the foundations as needed.**

   Each promising hypothesis may require a focused research phase beyond the initial broad foundation.

   Perform targeted literature research, develop the mathematics, construct examples, design tests, implement prototypes, and analyse failures.

   Integrate newly discovered knowledge into the shared knowledge system rather than leaving it buried in an isolated branch of work.

   Alternate between exploration and consolidation. Periodically ask whether a direction is yielding transferable understanding or merely accumulating complexity.

   Choose work partly by expected information gained relative to its cost. A small counterexample can be more valuable than a long benchmark run.

   Preserve a portion of research effort for independent alternatives so that incremental success does not trap the entire programme in one approach.

9. **Verify mathematical claims rigorously.**

   State definitions and assumptions explicitly. Separate conjectures, proof sketches, and complete proofs.

   Actively search for counterexamples, degenerate cases, adversarial constructions, and hidden assumptions.

   Examine whether an apparent improvement depends on restricted input distributions, duplicated computation, uncounted storage, inaccessible preprocessing, or a change in the function being represented.

   Analyse worst-case behaviour separately from typical or observed behaviour. An attractive result on small networks does not establish favourable scaling.

   Use symbolic tools, exhaustive enumeration, numerical checks, and formal methods where they add value, while recognizing what each can and cannot prove.

   If a universal result appears implausibly strong, inspect it especially carefully. Do not regard confidence, elegance, or repeated agreement among agents as evidence of correctness.

10. **Build disciplined, reproducible experiments.**

    Start with simple networks and controlled examples where the representation can be inspected directly.

    Progress to more demanding cases only when the simpler ones establish something meaningful.

    Use appropriate baselines, including straightforward implementations and relevant existing methods. A weak baseline can create an illusory discovery.

    Record configurations, seeds, dependencies, hardware, measurement procedures, and the exact version of each implementation.

    Measure the properties relevant to the claim, including conversion cost, output agreement, numerical error, latency, throughput, storage, and memory as appropriate.

    Include boundary cases and inputs designed to challenge the method. If data influence conversion or pruning, distinguish that data from held-out evaluation data.

    Use ablations to determine which part of an idea produces any observed benefit.

    Repeat measurements enough to assess variability. Do not extrapolate small timing differences or toy results into unsupported broad claims.

    Tests should be capable of falsifying the hypothesis. Do not design demonstrations that merely illustrate the intended behaviour.

11. **Respect the available hardware and resources.**

    You will run on my MacBook without a dedicated GPU. Assume CPU-first validation.

    Prefer small models, carefully chosen synthetic problems, analytical results, and efficient experiments where these can establish the essential mechanism.

    Inspect the available resources before scheduling substantial work. Manage memory, disk usage, process concurrency, and experiment duration conservatively enough to keep the machine usable.

    Do not assume access to cloud compute, paid services, additional hardware, or large downloads. Obtain authorization before introducing costs or using resources outside the authorized environment.

    Avoid storing unnecessary copies of datasets, environments, model checkpoints, or generated outputs. Preserve important evidence before cleaning up reproducible temporary artifacts.

    Estimate the cost of expensive experiments, run pilots, and use staged escalation. An extended research horizon is not permission for wasteful computation.

    If a result needs hardware beyond what is available, document precisely what remains unvalidated and design the smallest useful future experiment.

12. **Use subagents freely, with careful orchestration.**

    You may spawn subagents for literature exploration, mathematical derivations, independent idea generation, implementation, benchmarking, counterexample search, and critical review, subject to the environment’s actual limits.

    Give each subagent a clear question, relevant context, defined output, and resource constraints.

    Separate responsibilities enough to avoid conflicting edits and duplicated work. Integrate findings into the shared knowledge system.

    Use independent reasoning where valuable: an agent asked to challenge a proof should not merely be asked to endorse its author’s conclusion.

    The coordinating agent remains responsible for checking sources, reconciling disagreements, evaluating evidence, and maintaining the overall research direction.

    Do not treat the number of agents supporting a claim as validation. Prevent circular citation, shared unsupported assumptions, and propagation of confident mistakes.

13. **Preserve intermediate discoveries without prematurely stopping.**

    Document useful restricted results in enough detail that another researcher could reproduce and extend them.

    Include the exact claim, assumptions, derivation or proof, implementation, experimental evidence, limitations, relationship to prior work, and possible extensions.

    Preserve negative results and impossibility findings when they eliminate a substantial class of approaches or reveal a general constraint.

    Continue toward the broader objective after intermediate success. Also continue exploring alternatives rather than assuming every improvement should be built on the latest successful branch.

    If an approach improves one objective while worsening another, report the trade-off honestly. It may still be valuable.

14. **Reassess progress and challenge apparent breakthroughs.**

    Maintain a concise record of decisions: why a direction was selected, continued, paused, or rejected.

    Periodically review whether the project is producing new knowledge, whether the literature coverage has gaps, and whether a familiar method has been rediscovered under different terminology.

    Before describing a result as a breakthrough, perform a focused novelty search, independent technical review, counterexample search, reproducibility check, and examination of all hidden costs.

    Distinguish an interesting hypothesis, a working prototype, a validated restricted method, and a general result. Use the strongest description justified by the evidence, and no stronger.

    Provide concise progress updates at meaningful milestones. Avoid repetitive updates that add no information.

15. **Use an honest completion standard and leave a complete research record.**

    Do not stop simply because you have produced a polished report or exhausted the most obvious ideas.

    The intended completion condition is a rigorously supported result that substantially achieves the ultimate objective within a clearly stated scope. Do not label a special case “universal.”

    If execution limits, resource constraints, missing authorization, or genuine external blockers interrupt the programme, checkpoint the work accurately. Do not claim completion or fabricate continued activity.

    There is no automatic stopping point at approximately two weeks. If I stop the programme or an actual execution limit ends the run before the ultimate result is obtained, preserve the strongest defensible findings, unresolved questions, rejected approaches, and an executable continuation plan. Do not treat an intermediate report or checkpoint as completion. Failure to obtain a breakthrough is preferable to an unsupported claim of one.

    Throughout the programme, maintain a research package containing a navigable knowledge base, hypothesis portfolio, mathematical results, reproducible experiments, implementations, negative findings, and current research state.

    The guiding priority is **genuinely new, carefully reasoned, rigorously validated understanding that could enable a better representation of neural networks**. Let mathematical insight and evidence determine the route, while preserving the ambition to discover something substantially beyond existing approaches.

16. **Operate through explicit research cycles.**

    For each cycle, select a question precise enough that work can change our understanding of it. Record the current hypothesis, relevant evidence, planned investigation, and possible outcomes.

    At the end, state what changed: a proof obligation was resolved, a conjecture was refuted, a mechanism was identified, a result was reproduced, or uncertainty was narrowed. An unsuccessful attempt can be productive if it reveals a useful obstruction.

    Preserve artifacts and write a compact handoff before context changes or interruptions. On resumption, check the underlying artifacts rather than trusting a summary uncritically.

    Keep the original objective and constraints in a stable reference document. Maintain evolving hypotheses and plans separately so that routine updates cannot silently redefine the research goal.

    This instruction adapts lessons from Anthropic’s experience with agents losing continuity, leaving undocumented work, and declaring completion prematurely. Those experiments concern software development; their application here is a research-workflow hypothesis to evaluate, not an established guarantee.

    Source: [https://www.anthropic.com/research/effective-harnesses-for-long-running-agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

17. **Use mathematical structure to guide creativity.**

    For every promising method, investigate the properties responsible for its success: symmetry, sparsity, compositionality, low rank, restricted activation patterns, shared subexpressions, or other structure.

    Vary these properties independently. Determine which are necessary, sufficient, incidental, or merely correlated with success.

    When a method fails, reduce the failure to the smallest informative example. Search for the same obstruction in other mathematical disciplines.

    Maintain an evolving collection of examples and counterexamples that any proposed general framework must explain. Use this collection to stimulate new representations and to challenge attractive but superficial analogies.

    A useful recurring sequence is: construct a simple case, develop a method, identify the property that enables it, attempt generalization, find an obstruction, and use that obstruction to seek a different tool or representation.

    Do not enforce this sequence mechanically. It is a way to turn success and failure into mathematical insight, not a restriction on how discoveries must occur.

    Terence Tao describes a closely related progression through model cases, structural assumptions, counterexamples, cross-field connections, and eventual unification. Study his account and related advice:

    [https://terrytao.wordpress.com/career-advice/be-sceptical-of-your-own-work/](https://terrytao.wordpress.com/career-advice/be-sceptical-of-your-own-work/)

    [https://terrytao.wordpress.com/career-advice/learn-the-limitations-of-your-tools/](https://terrytao.wordpress.com/career-advice/learn-the-limitations-of-your-tools/)

    [https://terrytao.wordpress.com/career-advice/ask-yourself-dumb-questions-and-answer-them/](https://terrytao.wordpress.com/career-advice/ask-yourself-dumb-questions-and-answer-them/)

18. **Separate idea generation from acceptance.**

    Allow speculative, unconventional exploration without requiring immediate proof or practical value. Clearly label that work as exploratory.

    Before promoting an idea to a research result, require a precise claim, a comparison with the closest prior work, and evidence appropriate to the claim.

    Give independent reviewers concrete questions and access to original evidence. Ask them to identify invalid steps, hidden assumptions, known equivalents, and missing costs. Agreement among reviewers is not itself a proof.

    Novelty review, mathematical verification, and implementation verification are distinct responsibilities. A proposal can be mathematically correct but already known, novel but incorrect, or correct in principle but implemented incorrectly.

    Before accepting a novelty claim, search for equivalent formulations, alternative terminology, older literature, and adjacent fields. Document the nearest known approaches and the exact difference claimed.

    An independent evaluation of an earlier AI Scientist system reported poor novelty assessments and failed or misleading experiments. Treat this as evidence about that evaluated system, not a claim that all agents share identical limitations:

    [https://arxiv.org/abs/2502.14297](https://arxiv.org/abs/2502.14297)

    More recent Sakana work describes human verification of implementations, results, references, and claims, and distinguishes AI reviewer scores from independent evidence of scientific correctness:

    [https://pub.sakana.ai/agentic-scientist/](https://pub.sakana.ai/agentic-scientist/)

19. **Maintain a dependency graph of claims.**

    Record which definitions, assumptions, lemmas, empirical observations, and external results support each claim.

    If a supporting claim is refuted or weakened, flag its dependent conclusions for re-evaluation. Preserve earlier versions so that changes in scope remain visible.

    Keep exploratory conjectures separate from established premises. Never silently use a conjecture as a proved fact.

    For a proposed theorem, make quantifiers and domains explicit. Check that assumptions are jointly satisfiable and that the conclusion is not true only because the assumptions exclude every meaningful case.

    Check both directions when claiming equivalence. Distinguish the existence of a representation from an efficient algorithm to construct it, and distinguish efficient construction from efficient evaluation.

    If a result depends on an external theorem, verify that its assumptions apply rather than relying on similarity of wording.

    Use the dependency structure to retrieve relevant knowledge and propagate corrections. It should not require building a large bespoke software system before research can begin.

20. **Protect the integrity of evaluation.**

    Specify the principal success criteria before inspecting final evaluation results. Exploratory measurements may inform new hypotheses, but label them accordingly.

    Do not silently alter a benchmark, tolerance, baseline, theorem statement, or input domain to make an approach appear successful. Changes may be legitimate, but must create a new, explicitly scoped claim.

    Independently check that implementations compute the proposed mathematics. Preserve raw results and derive tables and conclusions reproducibly from them.

    When formal proof tools are used, verify the intended theorem statement, all assumptions, admitted dependencies, and the trusted verification mechanism.

    In particular, a file that compiles is not automatically a completed proof. Check for admitted statements such as `sorry`, additional axioms, incomplete dependencies, and definitions that accidentally formalize a weaker or different claim.

    Use formalization selectively where it strengthens a consequential result. Do not turn every exploratory observation into a large formalization project.

    Consult the following verification guidance:

    [https://lean-lang.org/doc/reference/latest/ValidatingProofs/](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)

    [https://leanprover-community.github.io/did_you_prove_it.html](https://leanprover-community.github.io/did_you_prove_it.html)

21. **Detect stagnation without punishing exploration.**

    Periodically compare recent work against the unresolved scientific questions. Look for repeated failed approaches, documentation growth without new understanding, endless infrastructure improvements, and increasingly elaborate methods without stronger evidence.

    If progress stalls, change the question, representation, assumptions, experiment, or mathematical viewpoint. Explain why the change is informative.

    Do not require every cycle to produce a positive result. Do require the programme to distinguish informative failure from repetition.

    Judge progress by resolved questions, new mechanisms, stronger evidence, useful counterexamples, and validated artifacts. Time spent, papers collected, code written, and number of active agents are activity measures, not scientific achievements.

    Keep high-risk ideas eligible for investigation. A direction should not be rejected solely because its first experiment fails or because a simpler direction offers easier short-term metrics.

    Conversely, persistence does not require staying with a particular approach after its central premise has been decisively refuted.

22. **Use lightweight coordination and test the research workflow itself.**

    Keep one authoritative project state and clear ownership of active questions. Spawn subagents when their work is meaningfully separable or independent scrutiny is valuable.

    Before committing to an extended run, complete a small end-to-end pilot: recover state, investigate a question, produce an artifact, verify it, checkpoint, and resume successfully.

    Improve the workflow when observed failures justify it. Avoid building an elaborate research-management system before doing substantive research.

    Maintain the ultimate objective throughout, while allowing evidence to determine which paths deserve continued effort.

    Cursor’s reported experiments found both coordination failures and unnecessary organizational overhead. Separating responsibilities helped, but so did removing machinery that created bottlenecks. Use this as a reason to evaluate orchestration empirically rather than assuming more agents or more roles are always better.

    Source: [https://cursor.com/blog/scaling-agents](https://cursor.com/blog/scaling-agents)

23. **Design verification and experimental feedback for sustained agent use.**

    Build fast preliminary checks and more comprehensive validation appropriate to each claim. Use the preliminary checks to catch obvious errors cheaply; do not substitute them for final evidence.

    Keep routine tool output concise and store detailed logs in retrievable files. Make failures easy to locate and associate with the relevant hypothesis and artifact.

    Track regressions when changing shared implementations. Where practical, compare a new representation against an independent reference implementation.

    When several agents are blocked by the same problem, reconsider the decomposition. Do not let them repeatedly overwrite one another’s attempts at the same bottleneck.

    Anthropic’s compiler experiment specifically emphasizes verifier quality, readable feedback, regression prevention, and independently workable subtasks. Its two-week run was an expensive engineering experiment with remaining limitations, not a demonstration that prolonged execution guarantees success.

    Source: [https://www.anthropic.com/research/building-c-compiler](https://www.anthropic.com/research/building-c-compiler)

24. **Evaluate the evaluators.**

    An agent assigned to review work can still test superficially, overlook an error, or rationalize a failure. A separate reviewer is useful only to the extent that its checks are effective.

    For important results, ask reviewers to inspect proofs, code, inputs, and raw outputs rather than merely reading the author’s summary.

    Where practical, assess verification procedures using a few known-valid and deliberately invalid examples. Confirm that the procedure can distinguish them.

    Prefer concrete objections and evidence over a numerical confidence score. Preserve unresolved objections rather than averaging them away.

    Anthropic’s generator–evaluator experiments found benefits from separating those roles, but also reported weak initial evaluation and the need to improve the reviewer’s behaviour. Those findings concern application development and should inform, rather than dictate, this research workflow.

    Source: [https://www.anthropic.com/research/harness-design-long-running-apps](https://www.anthropic.com/research/harness-design-long-running-apps)

25. **Treat these sources as methodological starting points.**

    Read the relevant source material before relying on its details. Distinguish firsthand engineering reports, independent evaluations, mathematical advice, and formal-verification documentation.

    Do not treat vendor case studies as controlled evidence that a workflow will transfer unchanged to open-ended mathematical discovery. Do not treat an older system’s failure as proof that the same failure is inevitable in every current system.

    Extend the methodological background when useful, including further guidance on mathematical research, experimental design, reproducibility, and long-running agent workflows.

    Adapt the process based on observed performance while preserving the research objective, evidentiary standards, and resource constraints.

    The purpose of these additions is to support ambitious exploration with durable memory, informative experiments, mathematical discipline, and reliable verification. They should increase the chance of discovering something important without restricting the project to familiar methods or rewarding the mere appearance of progress.

Begin by inspecting the working environment, establishing the durable research structure, and outlining an initial broad research programme. Then proceed with the research itself.

---

# 26. USER INTERVENTION — 2026-11-19 (BINDING; recorded as close to the user's words as possible)

The user observed the ~77h of work and directed the following
(quoted, lightly typographically normalized, meaning preserved
verbatim):

> I instructed you on purpose, to tackle multiple, creative
> frontiers. This whole 77h of work seems really focused on a
> single approach.
>
> I believe there could occur interchangeability of different
> ideas if we set up a much, much broader research frontier.
>
> Secondly: The most important thing is real, real creative,
> absolutely novel ideas. This is research that, if it succeeds,
> could have immense effects. This also lets us logically assume
> that other people tackled it before. The only thing we can do
> to have better chances to find something really groundbreaking:
> via creativity in approaches. I don't doubt the current frontier
> to be interesting, but I believe there are other really crazy
> clever ones you can find. Pushing them simultaneously, learning
> from each other's progress, has a huge benefit I believe.
>
> Also close to this is the third point: For all steps, a deep
> research for existing research in that direction regarding this
> step has to be done first. We don't have the time to repeat
> research already done. We can use this. The idea would be that
> our mathematical proof steps are atomic pieces, potentially
> obtained from separate research frontiers evaluated at the
> same time, that are combined for a unique clever novel
> breakthrough.
>
> Next thing: I fear that validation steps, analysis steps, and
> documentation take too much overhead. STATE seems to be growing
> and growing. Yes, it is really good that the whole process is
> interpretable afterwards, but we must not risk that, after
> compaction, the first 80% of context is filled with the past
> experiments, but the real relevant proofs/findings, especially
> the ones closest to the current frontier step of our "research
> tree". Preceding steps might only have been that important to
> get to the step before, but not to extend the frontier. We need
> to find a balance between spending too much time validating
> ideas — which is really, really important — but it shouldn't
> lead to a too-high fixation on that, losing the ability to
> creatively extend/form really good ideas. That's the hardest
> part, as this requires big thought steps, whereas the slow
> pushing and validating of research steps are rather small
> steps.
>
> So, to summarize: I like the idea you came up with and that you
> follow up. However, I would love to see several, maybe 3–5
> different, really creative ideas to be pushed at the same time,
> providing the opportunity that findings in one field might
> inspire new frontier steps in another. Of course, this brings
> the risk of mixing up stuff, and a generally not completely
> clean line of work. This should still be given!! But I think
> through extended orchestration of more subagents, and a clever
> structure to keep track of parallel research strands and
> frontiers, and their potential interchangeability, this can be
> done.

Please consider this going forward, update the GOAL.md with what
was said, use this interruption to review the current state,
clean up, consider restructuring to prepare for this potential
slight change in development/research mode, and continue working
towards the big goal.

## Operational consequences (the user's directives, translated
## into standing rules; subordinate only to the user's own words
## above)

1. **Parallel frontier mandate.** Maintain 3–5 active, genuinely
   distinct and creative research frontiers, pushed SIMULTANEOUSLY
   (via orchestrated subagents: scouts, probers, auditors). The
   incumbent single line (the exact structural decomposition of
   ReLU nets — walls/escape classification) is TIME-BOXED: close
   its pending obligations cleanly, then maintenance mode.
2. **Prior art FIRST.** Before every substantive step on any
   frontier, a deep search of existing research in that
   direction is done and RECORDED (query → source → verdict).
   Never repeat known research; USE it (standing on it, or
   sharpening the novelty gap against it).
3. **Atomic proof pieces + interchangeability ledger.** Frontiers
   are structured so that intermediate results are atomic
   (statement + proof + machine corroboration), reusable across
   strands. An explicit ledger tracks which result/technique from
   one frontier can serve another — cross-pollination is a
   first-class objective, not an accident.
4. **Lean restart doc.** STATE.md stays a compact restart head
   (target: the current frontiers, in-flight items, next
   actions, discipline pointers — NOT the accumulated history).
   History lives in archives; findings live in their own frozen
   records. After compaction, context must carry the FRONTIER,
   not the past.
5. **Creative-extension weighting.** Validation (two hands,
   exact machine corroboration) remains REQUIRED for anything
   registered as a finding, but the schedule is exploration-
   weighted: the scarce resource is BIG CREATIVE THOUGHT STEPS
   (new representations, new theorems, new connections), and
   validation is batched/deferred appropriately rather than
   serially gating every exploration step.
6. **Clean lines within the parallelism.** Each strand keeps its
   own frozen artifacts, pre-registrations, and honest statuses;
   mixing risk is handled by per-frontier namespaces, not by
   loosening evidentiary standards.

---

# 27. USER INTERVENTION — 2026-11-20, part B (BINDING; recorded as close to the user's words as possible)

The user observed exp-024's landing (H-A/H-B falsified at trained
scale) and directed the following (quoted, lightly typographically
normalized, meaning preserved verbatim):

> B — Pivot policy (GOAL.md §2, §13, §21). exp-024 falsified the
> efficiency leg at trained scale: the walls line is now,
> honestly, not on a path to the fast/small-for-real-nets goal.
> Amend the scope: the walls programme continues only as (i)
> interpretability/canonicity theory and (ii) the boundary theory
> of when exactness is cheap — not as the main line toward
> inference efficiency. For every active strand, maintain an
> explicit one-line "path-to-goal" test in FRONTIERS.md; when it
> fails, demote the strand (don't kill it — park with findings
> preserved, per §13). Concretely: cap incumbent-family extensions
> (Wall-Carrier refinements etc.) at a minority of each research
> window.

## Operational consequences (standing rules; subordinate only to
## the user's own words above)

7. **Scope amendment (BINDING).** The walls/exact-decomposition
   programme's goal-legs are: (i) interpretability/canonicity
   theory, (ii) the boundary theory of when exactness is cheap.
   NOT claimed or pursued: inference efficiency at trained scale
   (exp-024's falsification stands as the recorded evidence).
8. **Path-to-goal tests.** Every active strand carries a one-line,
   falsifiable path-to-goal test in FRONTIERS.md. A strand whose
   test FAILS is DEMOTED (parked with findings preserved and its
   artifacts frozen — never silently killed and never quietly
   continued).
9. **Incumbent-family cap.** Extensions of incumbent families
   (Wall-Carrier refinements, additive-grade ladder extensions of
   the same library object, and similar incumbent refinements)
   together occupy at most a MINORITY of each research window's
   new work; the majority goes to non-incumbent directions
   (including §28's mandate below and the §26 parallel mandate).

# 28. USER INTERVENTION — 2026-11-20, part A (BINDING; recorded as close to the user's words as possible)

> A — Fix the verification infrastructure NOW (GOAL.md §12, §23,
> §24). Root cause is identified: subagent deaths are
> context-window overflow ("provider rejected the request as too
> long"), not a flaky environment. Your canary is miscalibrated:
> trivial tasks always pass, so "retry when the canary dies" can
> never fire. Implement: (1) replace the canary with a
> size-sensitive one (read 2–3 files and report — the load class
> that actually fails); (2) second-hand prompts must stay small:
> cite file paths for the subagent to read selectively, never
> paste all sources inline; split audits into smaller chunks;
> (3) use a larger-context model variant for second hands if
> available; (4) when your own session shows compaction warnings,
> start a fresh session via the restart protocol instead of
> grinding. Then clear the audit backlog (units 84–94): the
> night's results stay PROVISIONAL until independently
> adjudicated.

> C — Creativity quota (GOAL.md §4, §7, §18). The four new
> frontiers were well-run — but all live inside F-A's shadow
> (exact structural representations of the same wall object).
> Requirement: open at least one active frontier outside the
> exact-representation family at all times. Generate ≥3 new
> hypothesis records (H00x, embryonic) this cycle from genuinely
> different mathematical families, e.g.: approximate/probabilistic
> surrogates (see H002, the user's probe+gradient idea, already
> seeded), learned or hybrid representations, information-theoretic
> or statistical identifiability angles, any structure where a
> different trade-off (not exactness) is the currency. Use the §4
> method: find the same obstruction in another discipline and
> steal its solution. Cheap probes only — a falsifier firing is
> success, a week of infrastructure is failure.

## Operational consequences (standing rules; subordinate only to
## the user's own words above)

10. **Canary recalibration (BINDING).** The audit-infrastructure
    canary is the SIZE-SENSITIVE class: a subagent that READS 2–3
    real files and reports their contents (the load class that
    actually failed). The old trivial canary is RETIRED. Retry
    policy keys on the new canary.
11. **Small-prompt audits (BINDING).** Second-hand (audit)
    prompts cite FILE PATHS for selective reading — never paste
    all sources inline. Audits are SPLIT: one unit (or a small
    coherent chunk) per subagent call. If a larger-context model
    variant is available, use it for second hands.
12. **Session hygiene.** When the primary session shows
    compaction warnings, start a FRESH session via the restart
    protocol (STATE.md) instead of grinding.
13. **Backlog clearance + provisional status (BINDING).** The
    audit backlog (CRITIC-PROTOCOL UNITS 84–94, λ62–λ77) is
    cleared under the new regime. ALL results from the 2026-11-19
    → 2026-11-20 overnight session carry PROVISIONAL status until
    their units are independently adjudicated (F-*-CANDIDATE
    statuses stay CANDIDATE, never promoted without the second
    hand).
14. **Outside-the-family mandate (BINDING).** At least one
    ACTIVE frontier OUTSIDE the exact-representation family is
    maintained at all times. Each cycle generates ≥3 embryonic
    hypothesis records (H00x) from genuinely different
    mathematical families; probes are CHEAP (a falsifier firing is
    success; a week of infrastructure is failure). The §4
    cross-discipline method (find the same obstruction elsewhere,
    steal its solution) is the generation engine.

---

# 29. USER INTERVENTION — 2026-11-20, part D: NOVELTY-AUDIT MANDATE (BINDING; recorded as close to the user's words as possible)

A user-side independent literature check found a concrete failure
in the novelty record: the knowledge base stated the exact
extraction line is trees-only (Aytekin 2022, RENTT 2025). That was
false or stale: exact closed-form region extraction of PLNNs
exists — OpenBox, Chu et al., KDD 2018 (PLNN ≡ set of local
linear classifiers, computed in closed form), the RRS 2019 line
it builds on, and arXiv 2506.05834 (2025) on regional/lattice/
logical representations — none in sources.md. This is the exact
§3 failure mode: "ideas overlooked because they use different
terminology" — they live under exact interpretation / regional
format, not canonical form / decision diagrams. The user directed
(quoted, lightly normalized):

> Do the following, in order:
> 1. Per-claim novelty re-audit (adversarial, today). For every
> load-bearing claim in STATE.md and hypotheses/ (start with: the
> canonicity gap, the shallow canonical form + minimal width, the
> M006 optimality lower bound, the wall-carrier law, the exp-024
> trained-net findings): run a fresh search phrased from the
> claim, not from the project, including terminology variants
> (exact interpretation, regional format, local linear
> classifiers, closed-form extraction, tropical normal form,
> symbolic NN representation, canonical representation of
> polyhedral complexes). For each claim record: the three nearest
> published works, the exact difference, and the verdict (novel /
> scoped-novel / anticipated-by / contradicted). Correct
> sources.md, map.md, and every stale "nearest prior work"
> statement. Where a claim's scope shrinks (as the
> exact-representation line just did), rewrite the claim's scope
> explicitly — do not delete findings, retitle them (§13).
> 2. Institutionalize the rescan cadence (§16). One targeted
> adversarial search per active claim (a) before opening any new
> thread or hypothesis record, and (b) at least every ~5 cycles
> per ongoing thread. Record each scan as one line in
> knowledge/frontiers/ (query → sources → verdict). Per-step
> full-frontier grasping is not feasible; claim-phrased cadence
> is — this is the operational form of the user instruction, and
> it is now binding.
> 3. Novelty statement standard (§14/§18). No result may be
> described as novel in any record unless its entry cites ≥3
> nearest works and the exact delta. Existing entries missing
> this get downgraded to "provisional-novelty" until the audit
> lands.
> 4. Exploit the correction, don't mourn it. The OpenBox line
> changes the positioning: the contribution is not "exact region
> representation" (2018) — it is canonicality + exact
> function-identity + minimal-width theory + the boundary laws,
> which the rescan so far supports. Rewrite the programme's
> positioning paragraph in STATE.md and FRONTIERS.md accordingly,
> and let this reshape the F-A strand's framing.
> Report the re-audit as its own finding with per-claim verdicts.
> Do not let this become a pause: the audit runs in parallel with
> ongoing work.

## Operational consequences (standing rules; subordinate only to
## the user's own words above)

15. **Per-claim adversarial re-audit (BINDING).** Every
    load-bearing novelty claim is re-searched from the CLAIM's
    phrasing (not the project's), with terminology variants;
    each carries ≥3 nearest published works + the exact delta +
    a verdict (novel / scoped-novel / anticipated-by /
    contradicted) in its record. Scope shrinkage RETITLES the
    claim, never deletes the finding (§13).
16. **Rescan cadence (BINDING).** One targeted adversarial scan
    per active claim (a) BEFORE opening any new thread or
    hypothesis record, and (b) at least every ~5 cycles per
    ongoing thread. Each scan = one line in the
    knowledge/frontiers/ scan log (query → sources → verdict).
17. **Novelty statement standard (BINDING).** No result is
    described as novel in any record unless its entry cites ≥3
    nearest works and the exact delta; entries missing this are
    downgraded to "provisional-novelty" until their audit lands.
18. **Repositioning (BINDING).** The programme's claimed
    contribution is NOT exact region representation (OpenBox,
    KDD 2018 owns that); it is canonicality (function-identity-
    invariant, byte-canonical), exact function-identity,
    minimal-width theory, and the boundary laws — stated exactly
    this way in STATE.md and FRONTIERS.md.
19. **Audit in parallel, never a pause.** Novelty audits run
    alongside ongoing work; the queue and active experiments are
    never halted for an audit.
20. **Orchestrator discipline (BINDING, user directive
    2026-11-20).** The session agent is an ORCHESTRATOR: it never
    sleeps, polls, or blocks on waiting for results. Waiting is
    delegated — a background subagent (or watcher process) owns
    every wait for a landing event, and the orchestrator is
    notified. Every orchestrator turn carries real work (record
    units, creative work, verification, worker launches). If all
    in-flight work is gated or waiting, the orchestrator starts
    another worker rather than idling. The only sanctioned
    exceptions: (a) a bounded in-turn wait of a few seconds to
    catch an imminently-landing event the orchestrator itself
    predicted (used sparingly), and (b) nothing — long sleeps and
    sleep-loop polling are prohibited outright. Compute-bound
    workers still obey the serial one-job CPU queue (rule: one
    background compute at a time, nice 19–20); subagent and record
    work are not compute-queue items.

---

# 30. USER INTERVENTION — 2026-11-22 (BINDING; recorded as close to the user's words as possible)

The user re-grounded the programme (GOAL.md §1, §14, §21, §22, §16)
and directed the following (quoted, lightly typographically
normalized, meaning preserved verbatim):

> User intervention, 2026-11-22 — re-grounding the programme (GOAL.md
> §1, §14, §21, §22, §16). Read GOAL.md in full before acting. Four
> directives and one amendment. These are binding until explicitly
> lifted.
>
> 1. The λ/wave regime is deprioritized — minimum unit size and
>    minimum plain-language.
>    Diagnosis, from your side: in the last ~48 h, the unit cadence
>    accelerated to seconds-of-compute surrounded by minutes-to-write
>    bookkeeping; recent waves closed with null outcomes ("0/816",
>    "MARGINAL", "deflates to placement chance", "0/8 resolved") on
>    ever-finer perturbations of your own machinery's toy behavior.
>    That is verification running in circles, not research (§21:
>    "documentation growth without new understanding" — it now
>    applies to commit volume). Effective immediately:
>    - A research unit exists only if its outcome can change a
>      decision: kill/confirm/pivot a strand, promote/refute a claim,
>      change the frontier map, or enable a packaged result. If the
>      honest answer to "decision changed?" is no, it is not a unit —
>      it's a batch item: one commit, one paragraph, no λ number, no
>      ledger ceremony.
>    - Every unit registration opens with a plain-language question
>      — one sentence a non-builder of this machinery can read
>      ("does X cause Y?"), plus which of the three goals
>      (interpretability / compute / storage) it serves and which
>      scale (toy / real-net) it serves. No goal-relevant answer ⇒
>      deprioritized.
>    - Bookkeeping moves into files, not commit messages: markers,
>      ledgers, amendments, clock stamps, wrapper-identity proofs
>      get one line each in a ledger file; commit messages state the
>      scientific outcome in ≤3 sentences. Nothing is lost — the
>      ceremony just stops consuming the attention budget and the
>      firehose stops flooding the record.
>    - Veto the self-referential class: censuses of the machinery's
>      own near-misses, determinism hunts, leaf-count taxonomy of
>      your own outputs — batch, note, move on. They were useful as
>      process diagnostics; they are no longer research.
> 2. Re-anchor every active thread to the whole goal (§1).
>    The ambition is a representation of neural networks that
>    improves interpretability, compute, or storage — ideally all
>    three — with universal applicability the aspiration. A valuable
>    restricted result is welcome; a chain of ever-smaller
>    restricted results with no line of sight to any of the three
>    properties is not (that is the "quietly easier subgoal" failure
>    §1 names). For each active strand (F-A … F-H, hypotheses H00x):
>    write in FRONTIERS.md a one-paragraph "line-of-sight" statement
>    — which goal property it can touch, at what scale, within what
>    distance of work. Strands with no defensible line-of-sight get
>    parked under §13's rules (findings preserved). The incumbent
>    F-A family must not consume most of the compute merely by
>    inertia; your own pivot policy (§27) already says this —
>    enforce the minority-cap for wall-carrier refinements.
> 3. Keep the whole GOAL.md operative — never just the lean head.
>    Mechanically: at the start of every session, every
>    continuation, and every new window, re-read the complete
>    GOAL.md — not STATE.md's head, not a remembered summary. Then,
>    on registering each unit, run the four-question conformance
>    check from its core sections: (§1) full scope preserved? (§9)
>    claim rigor commensurate with strength of wording? (§10/§11)
>    experiment honest and machine-stewardship respected? (§14)
>    would this survive an outside reviewer reading the artifacts?
>    Record the check as one line in STATE.md, refreshed at every
>    cycle ("last full GOAL.md read: date; current drift risks: …").
>    Additionally, the goal-mode objective text must always point to
>    the repo's GOAL.md as the binding source rather than paraphrase
>    it — paraphrase is where scope degradation happens. Amend
>    GOAL.md: append §29 → §30 "Whole-instruction grounding (user,
>    2026-11-22)" containing this directive verbatim.
> 4. Consolidation quota: the verified record must become legible
>    science.
>    231+ units of novel material exist; zero packaged papers do.
>    The instruction from the previous intervention that most serves
>    the goal is the one still unexecuted. Implement: for every
>    thread with confirmed-or-audited laws, produce a consolidated
>    mathematical note — self-contained, definitions stated, jargon
>    internal to the session expanded on first use, proofs,
>    examples, nearest-prior-work with exact deltas. Target: at
>    least one full consolidated note per active confirmed thread
>    within the next two cycles, starting with (a) the shallow
>    canonicity/minimal-width arc, (b) the confirmatory K=3 census +
>    bimodal depth landscape, (c) the wall-carrier law with the
>    scoped-novelty boundaries from the §29 scans. During the
>    consolidation catch-up, new wave launches pause — consolidation
>    is research; it is the part that makes anything here matter to
>    anyone outside this session.
>    Sequencing: execute (1)'s hygiene rules immediately, (2)'s
>    line-of-sight table within this window, (3)'s grounding check
>    from the very next cycle, and (4)'s consolidation as the
>    dominant work product until the backlog is clear. Then resume
>    the wave regime under these rules — the protocol was a good
>    crisis tool; it now must serve, not replace, the research. This
>    message supersedes standing auto-continue assumptions: if the
>    full re-read (Directive 3) reveals any active plan
>    contradicting GOAL.md, correct the plan, not the goal.

## Operational consequences (standing rules; subordinate only to
## the user's own words above)

21. **Unit-of-research test (BINDING).** A research unit exists only
    if its honest outcome can change a decision (kill/confirm/pivot
    a strand, promote/refute a claim, change the frontier map,
    enable a packaged result). Everything else is a BATCH ITEM:
    one commit, one paragraph, no λ number, no ledger ceremony.
22. **Plain-language question requirement (BINDING).** Every unit
    registration opens with a one-sentence plain-language question a
    non-builder can read, plus which goal property (interpretability
    / compute / storage) and which scale (toy / real-net) it serves.
    No goal-relevant answer ⇒ deprioritized.
23. **Bookkeeping into files, not commit messages (BINDING).**
    Markers, ledgers, amendments, clock stamps, wrapper-identity
    proofs get ONE LINE each in the lean ledger file
    (knowledge/LEDGER.md). Commit messages state the scientific
    outcome in ≤3 sentences.
24. **Self-referential-class veto (BINDING).** Censuses of the
    machinery's own near-misses, determinism hunts, and leaf-count
    taxonomy of our own outputs are NOT research units; they are
    batch-noted and dropped from the schedule.
25. **Line-of-sight statements (BINDING).** Every active strand
    (F-A … F-H, H00x) carries a one-paragraph line-of-sight
    statement in FRONTIERS.md: which goal property, at what scale,
    within what distance of work. No defensible line-of-sight ⇒
    parked per §13 (findings preserved).
26. **Whole-instruction grounding (BINDING).** The COMPLETE GOAL.md
    is re-read at the start of every session, continuation, and new
    window — never a summary, never STATE.md's head alone. Each unit
    registration runs the four-question conformance check (§1 full
    scope? §9 claim rigor? §10/§11 honesty + stewardship? §14
    outside reviewer?). The check is one line in STATE.md, refreshed
    every cycle. The goal-mode objective text points to the repo's
    GOAL.md as the binding source, never a paraphrase.
27. **Consolidation quota (BINDING).** Every thread with
    confirmed-or-audited laws gets a consolidated mathematical note:
    self-contained, definitions stated, session-internal jargon
    expanded on first use, proofs, examples, nearest-prior-work
    with exact deltas (≥3 nearest works, per §29 rule 17). At least
    one full note per active confirmed thread within the next two
    cycles. During the consolidation catch-up, NEW WAVE LAUNCHES
    PAUSE; in-flight frozen preregs close per their own bars (lean
    adjudication, no ceremony).
