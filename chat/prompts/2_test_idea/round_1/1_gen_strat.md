# gen_strat_1 — test_idea

> Phase: `invention_loop` · round 1 · `gen_strat`
> Run: `run_YbVHazTFe3m7` — Text To Logic Pipeline
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_strat_1` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-06-15 20:00:26 UTC

````
<hypothesis>
Your strategy should advance this hypothesis.

kind: hypothesis
title: Ontology-Grounded Neuro-Symbolic Translation with MDL-Based Program Selection
hypothesis: >-
  The optimal translation of unstructured natural language text into first-order logic (FOL) can be framed as a Minimum Description
  Length (MDL) optimization problem, where the best translation minimizes L(FOL_program) + L(original_text | FOL_program),
  with L(FOL_program) defined as the program complexity (AST node count) and L(original_text | FOL_program) approximated via
  backtranslation using a separate frozen LLM. By constraining the translation with an upper ontology (OpenCyc) acting as
  a semantic type system that validates predicate/constant selections against formally defined concept hierarchies, and performing
  reasoning with a fuzzy-unification Prolog interpreter that uses dynamic LLM embeddings for semantic similarity matching,
  the pipeline achieves higher fidelity translation and reduces hallucinations compared to unconstrained neuro-symbolic approaches.
  The MDL formulation is theoretically grounded in the algorithmic information theory view of translation as a compression
  problem, where a 'good' translation is one that compactly explains the original text under a generative model approximated
  by LLM backtranslation.
motivation: >-
  Neuro-symbolic pipelines for text-to-logic translation suffer from two key limitations: (1) the translation from text to
  FOL is typically performed in one pass without an optimization objective, leading to inconsistent quality; and (2) reasoning
  with the translated FOL fails when strict unification cannot handle lexical/semantic variability in natural language. This
  work introduces a novel MDL-based optimization framework for translation selection, coupled with ontology-grounded constraints
  and fuzzy-unification reasoning, to produce more faithful translations with quantifiably fewer hallucinations. The MDL formulation
  provides a principled way to select among candidate translations by balancing program complexity against faithfulness to
  the original text.
assumptions:
- >-
  The MDL principle can be applied to evaluate NL-to-FOL translations by approximating L(text|FOL) via backtranslation using
  a separate frozen LLM, and defining L(FOL) as program complexity (AST node count). This formulation is theoretically grounded
  in treating translation as a compression problem under a generative model.
- >-
  OpenCyc's upper ontology provides sufficient semantic coverage for upper-level type constraints (Person, Organization, Event,
  etc.) to act as a meaningful constraint on predicate/constant selection during translation, even if domain-specific terminology
  requires unrestricted predicates.
- >-
  Dynamic LLM-based embedding similarity provides better fuzzy unification for natural language reasoning than pre-computed
  static embeddings, because dynamic embeddings can condition on document context to disambiguate predicate meanings.
- >-
  The backtranslation verification loop (FOL -> text -> similarity check using a separate frozen LLM) provides a reliable
  signal for refining translations iteratively, without circularity concerns when the backtranslation LLM is frozen and separate
  from the forward translation LLM.
investigation_approach: >-
  1. Construct a neuro-symbolic pipeline with four components: (a) LLM-based semantic translator constrained by OpenCyc upper
  ontology (type checking only, not full predicate coverage), (b) MDL optimizer that selects among candidate FOL translations
  using L(FOL) = AST node count and L(text|FOL) = -log P_text|fol approximated via backtranslation with a separate frozen
  LLM, (c) Modified Prolog interpreter with fuzzy unification using dynamic LLM embeddings, (d) Backtranslation verification
  loop using a separate frozen LLM. 2. Evaluate on standard benchmarks (RuleTaker, CLUTRR, FOLIO) and custom annotated datasets
  of short professional documents (legal, news). 3. Measure: (i) syntactic correctness (Prolog parser acceptance rate), (ii)
  semantic faithfulness (answer accuracy on ProofWriter and CLUTRR), (iii) hallucination rate (measured via NLI contradiction
  between original text and extracted facts), (iv) precision/recall of atomic fact extraction. 4. Provide human-auditable
  trace-graphs showing the reasoning steps and ontology grounding decisions. 5. Ablation study: remove MDL selection (use
  greedy decoding), remove ontology constraints, remove fuzzy unification - to demonstrate synergistic contribution.
success_criteria: >-
  The pipeline should: (1) Achieve >85% syntactic correctness on FOLIO dev set as measured by Prolog parser acceptance rate
  (NL2LOGIC reports 99% on FOLIO with simple sentences; we target complex documents where 85% is strong). (2) Improve semantic
  faithfulness by >15% in answer accuracy on ProofWriter and CLUTRR datasets compared to LINC and CLOVER baselines (using
  numbers from those papers: LINC reports ~60% on ProofWriter, CLOVER reports ~65% on CLUTRR). (3) Reduce hallucination rate
  by >30% compared to raw GPT-4 translation, where hallucination is measured as: facts in FOL translation contradicted by
  original text (measured via NLI model) + reasoning steps not entailed by FOL + ontology. (4) Produce human-auditable trace-graphs
  that clearly show logical reasoning paths and ontology grounding decisions. (5) Run on commodity hardware (CPU-only inference
  with 4-bit quantized Phi-3-mini or Llama-3-8B) with <30s per document translation (realistic with quantized models on CPU).
related_works:
- >-
  NL2LOGIC (ACL Findings 2026): Uses AST-guided FOL translation with deterministic code generation. Our work differs in using
  MDL optimization for translation selection (not AST templates), OpenCyc integration for semantic type checking (not just
  syntax checking), and fuzzy-unification reasoning (not Z3/SAT solver). NL2LOGIC also does not address hallucination quantification.
- >-
  CLOVER (arXiv 2410.08047, 2024): Uses compositional FOL translation with SAT-based verification. Our work differs in using
  MDL optimization for translation selection (not SAT verification post-hoc), OpenCyc for semantic type constraints (not just
  logical consistency checking), and fuzzy-unification Prolog (not SAT solver). CLOVER verifies after translation; we constrain
  during translation.
- >-
  LINC (EMNLP 2023): Uses LLM as semantic parser + FOL theorem prover. Our work adds ontology-constrained translation, MDL
  optimization for candidate selection, and fuzzy unification - none of which are in LINC. LINC also does not provide hallucination
  metrics.
- >-
  FoVer (TACL 2025): Uses LLM+FOL+Z3 for verification. Our work differs in using Prolog with fuzzy unification (not Z3), ontology-constrained
  translation (not post-hoc verification), and MDL-based translation selection (not just verification).
- >-
  NLProlog (ACL 2019): Uses weak unification with pre-computed sentence embeddings for QA. Our work extends this with: (a)
  dynamic LLM embeddings (not pre-computed static), which condition on document context for disambiguation; (b) ontology-aware
  similarity scoring (not generic embeddings); (c) integration into a full translation+reasoning pipeline (not just QA). The
  novelty over NLProlog is the dynamic context-conditioned embeddings and the ontology integration.
- >-
  Ontology-Constrained Generation (arXiv 2411.15666, 2024): Uses ontologies to constrain LLM token generation for clinical
  summarization. Our work applies ontology constraints to FOL predicate/constant selection at the semantic level (not token
  level), and couples it with MDL optimization and fuzzy-unification reasoning in a complete pipeline.
- >-
  MADIL (arXiv 2505.01081, 2025): Uses MDL for program synthesis in ARC benchmark (grid world). Our work applies MDL to NL-to-FOL
  translation, which is a different domain with different challenges (natural language ambiguity, ontology grounding). The
  MDL formulation is also different: MADIL uses pattern-based decomposition; we use backtranslation for L(text|FOL).
- >-
  Learning Logical Rules Using MML (arXiv 2508.06230, 2025): Uses Minimum Message Length for inductive logic programming (learning
  rules from examples). Our work uses MDL for selecting among candidate NL-to-FOL translations (not learning rules from examples).
  Different problem, different application of MDL.
inspiration: >-
  The hypothesis draws from three cross-field insights: (1) Algorithmic Information Theory - treating translation as a compression
  problem where the best FOL program is the one that most compactly 'explains' the original text under a generative model
  (MDL principle). This is inspired by MDL applications in program synthesis (e.g., MADIL, DreamCoder). (2) Programming Languages
  - using an ontology as a 'semantic type system' that constrains valid translations, similar to how type systems constrain
  valid programs. This insight connects to work on ontology-constrained generation. (3) Database Theory - fuzzy/unification-based
  query answering where exact matches are relaxed using similarity metrics, extended here with dynamic LLM-based embeddings
  that condition on document context.
terms:
- term: Minimum Description Length (MDL) for Translation Selection
  definition: >-
    An information-theoretic framework where candidate FOL translations are scored by MDL(FOL) = L(FOL_program) + L(original_text
    | FOL_program). L(FOL_program) is the program complexity (AST node count). L(original_text | FOL_program) is approximated
    as -log P(text | FOL) via backtranslation using a separate frozen LLM. The MDL-optimal translation minimizes this score.
- term: Fuzzy Unification with Dynamic LLM Embeddings
  definition: >-
    A relaxation of Prolog's exact unification where predicate/constant matching is allowed to fail softly based on semantic
    similarity scores computed via LLM embeddings that condition on the document context (not pre-computed static embeddings).
    This enables reasoning over lexically variable natural language.
- term: Ontology-Grounded Type Checking
  definition: >-
    Constraining the FOL translation such that the types of predicates and constants must be consistent with an upper ontology
    (OpenCyc), ensuring semantic validity and reducing hallucinations. Only upper-level type constraints are enforced; domain-specific
    predicates are allowed but must type-check against the ontology's type hierarchy.
- term: Backtranslation Verification Loop
  definition: >-
    An iterative refinement loop where the FOL translation is converted back to natural language using a separate frozen LLM
    and compared to the original text; discrepancies guide further translation refinement. Using a separate frozen LLM avoids
    circularity concerns.
- term: Neuro-Symbolic Pipeline for NL-to-FOL Translation
  definition: >-
    A hybrid AI system combining neural components (LLMs for translation, semantic similarity, backtranslation) with symbolic
    components (Prolog for logical reasoning with fuzzy unification) to achieve interpretable and faithful reasoning over
    natural language text.
summary: >-
  We propose a novel neuro-symbolic pipeline that translates unstructured text to first-order logic using MDL-based optimization
  for translation selection (with theoretically grounded formulation using backtranslation for L(text|FOL)), ontology-grounded
  type checking for hallucination reduction, and fuzzy-unification reasoning using dynamic LLM embeddings, achieving higher
  fidelity translation with quantifiably fewer hallucinations compared to existing approaches.
</hypothesis>

<iteration_status>
Current iteration: 1 of 2
Remaining (including this one): 2
</iteration_status>

<previous_strategies>
No previous strategies exist. This is the FIRST iteration.
</previous_strategies>

<dependency_rules>
- depends_on is a list of objects {id, label} — each entry references an existing artifact and tags how it is being used
- "id" can ONLY reference IDs from <existing_artifacts> — never IDs you are proposing (all new artifacts run in parallel)
- "label" is a SHORT free-text type label (a word or two, NOT a sentence) describing what role the dep plays — e.g. "dataset", "validates", "extends", "supersedes". Required on every dep.
- Setting depends_on provides the dependency's out_dependency_files to your artifact at execution time
- If no suitable existing artifacts exist, use empty depends_on
- New artifact IDs are assigned by the system after submission — do not invent IDs for your proposed artifacts
</dependency_rules>

<available_artifact_types>
Artifact types you can plan. Use this to choose the right types for your strategy objectives.

<artifact_types>
RESEARCH
Web research to answer key questions — like a researcher making decisions.
Runtime: LLM Agent, no code execution.
Tools: the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text).
Capabilities: Find, synthesize, and compare information across sources; survey SOTA and best practices.
Deps: REQUIRED none | OPTIONAL other RESEARCH to build on prior findings

EXPERIMENT
Run code to test hypotheses, implement methods, and collect empirical results.
Runtime: Python 3.12, UV (any pip package), isolated workspace, gradual scaling (mini → full data).
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-json (schema validation), aii-openrouter-llms (call any LLM — GPT, Gemini, Llama, etc.), domain-specific as needed.
Capabilities: Implement and run any code-based experiment, compare method vs baselines.
Deps: REQUIRED at least one DATASET | OPTIONAL RESEARCH for methodology guidance

DATASET
Collect, prepare, and merge datasets for experiments and analysis.
Runtime: Python 3.12, UV, isolated workspace.
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-hf-datasets (HuggingFace Hub — ML datasets, many UCI/OpenML/Kaggle mirrors), aii-owid-datasets (Our World in Data — global statistics), aii-json (schema validation). Also any Python source (sklearn.datasets, openml, direct URLs, APIs) — must verify within 300MB limit.
Capabilities: Search, acquire, transform, combine, and standardize data from any available source.
Deps: REQUIRED none | OPTIONAL RESEARCH for guidance on what data to collect

EVALUATION
Evaluate experiment results with metrics, statistical analysis, and validity checks.
Runtime: Python 3.12, UV (any evaluation library), isolated workspace, gradual scaling matching experiment.
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-json (schema validation), aii-openrouter-llms (call any LLM — GPT, Gemini, Llama, etc.), domain-specific as needed.
Capabilities: Compute any quantitative metrics and statistical tests, analyze validity and robustness.
Deps: REQUIRED at least one EXPERIMENT | OPTIONAL DATASET if reference data needed

PROOF
Formally prove mathematical statements in Lean 4 with automated iteration.
Runtime: LLM agent with Lean 4 compiler feedback loop.
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-lean (proof verification, Mathlib search, tactics: ring, linarith, nlinarith, omega, simp, etc.)
Capabilities: Formally verify properties and inequalities, iterative proof development, lemma decomposition.
Deps: REQUIRED none | OPTIONAL RESEARCH for mathematical background
</artifact_types>
</available_artifact_types>

<artifact_executor_scope>
IMPORTANT: Each artifact executor has a focused prompt that guides it to do ONE thing well. It will NOT perform tasks outside its scope — assigning the wrong work to the wrong artifact type wastes an iteration. Match the task to the right executor.

RESEARCH executor scope:
  Output: research_out.json with {answer, sources, follow_up_questions} + research_report.md
  DOES: Web research — search, read, synthesize information from papers/docs/APIs into a structured report
  DOES NOT: Run code, download files, execute scripts, compute anything — no shell/Python access
  Use for literature surveys, API documentation, technical specifications — pure information gathering

EXPERIMENT executor scope:
  Output: method_out.json with results (metrics, predictions, analysis) — the core computational work
  DOES: Implement and run methods/algorithms, compute metrics, compare approaches, produce quantitative results
  DOES NOT: Collect new datasets (depends on DATASET artifacts for input data), write formal proofs
  This is the right artifact for any code that processes data and produces results

DATASET executor scope:
  Output: data_out.json with rows of {input, output, metadata_fold, ...} — raw data only, no derived computations
  DOES: Download/generate datasets, analyze candidates to pick the best ones, standardize to JSON schema (features, labels, folds, metadata), validate schema, split into full/mini/preview
  DOES NOT: Run experiments, train models, compute derived statistics (PID/MI/correlations/synergy matrices) as final output
  If you need to COMPUTE something from data (synergy matrices, MI scores, timing benchmarks), use an EXPERIMENT artifact instead

EVALUATION executor scope:
  Output: eval_out.json with evaluation results
  DOES: Any evaluation of experiment results — metrics, statistical tests, ablations, comparisons, visualizations, robustness checks, error analysis, etc.
  DOES NOT: Implement new methods (use EXPERIMENT), collect data (use DATASET)
  This is for analyzing experiment outputs from any angle

PROOF executor scope:
  Output: Lean 4 proof files (.lean) with verified theorems
  DOES: Write and verify Lean 4 formal proofs with Mathlib, iterative compilation
  DOES NOT: Run Python experiments, collect data, do empirical analysis
  Use only when formal mathematical guarantees are needed
</artifact_executor_scope>

<artifact_planning_rules>
RESEARCH: Plan early — findings guide dataset selection, experiment design, and methodology.
EXPERIMENT: Must depend on at least one DATASET. Define clear metrics and baselines before running. Consider trying multiple method variations rather than a single approach.
DATASET:
- Plan for REAL third-party datasets (HuggingFace, Kaggle, direct-download URLs) — downloadable within time and size constraints
- Describe dataset criteria (domain, size, format) — executors find exact sources, but you can suggest candidates or search directions
- ALWAYS prefer real datasets over synthetic. Synthetic is a LAST RESORT only when no suitable real data exists
EVALUATION: Must depend on at least one EXPERIMENT. Focus on statistical rigor and validity checks.
PROOF: Use only when the hypothesis requires formal mathematical guarantees. Lean 4 + Mathlib.
</artifact_planning_rules>

<existing_artifacts>
None yet (first iteration).
</existing_artifacts>





<task>
Generate 1 research strategy for THIS iteration.

**ARTIFACT LIMIT: Each strategy may contain AT MOST 3 artifact directions.** Focus on the highest-impact artifacts. Quality over quantity.

Each strategy should:
1. Define a clear OBJECTIVE - what novel contribution we're building toward
2. Plan artifacts to execute NOW - specify type, objective, approach, and depends_on for each
3. Account for parallel execution - all strategies and all planned artifacts run simultaneously, their artifacts are combined into one shared pool


</task><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "ArtifactDep": {
      "description": "A single dependency on an existing artifact, with a short type label.\n\n``id`` and ``label`` are LLM-generated at strategy time. ``label`` is free-text but\nshort \u2014 a word or two naming the type of dependency, not a sentence.\n\n``relation_type`` and ``relation_rationale`` are populated later, in upd_hypo,\nusing the MultiCite citation-function typology (Lauscher et al., NAACL 2022).\nThey are absent at strategy time and may stay absent for legacy runs.",
      "properties": {
        "id": {
          "description": "ID of an existing artifact this artifact depends on",
          "title": "Id",
          "type": "string"
        },
        "label": {
          "description": "Short free-text label naming the type of this dependency (a word or two, not a sentence)",
          "title": "Label",
          "type": "string"
        }
      },
      "required": [
        "id",
        "label"
      ],
      "title": "ArtifactDep",
      "type": "object"
    },
    "ArtifactDirection": {
      "description": "High-level direction for an artifact to execute this iteration.\n\nID is code-assigned (LLMPrompt only \u2014 visible in prompts, not LLM-generated).",
      "properties": {
        "type": {
          "description": "Type of artifact to create",
          "enum": [
            "experiment",
            "research",
            "proof",
            "evaluation",
            "dataset"
          ],
          "title": "Type",
          "type": "string"
        },
        "objective": {
          "description": "What we want to achieve with this artifact",
          "title": "Objective",
          "type": "string"
        },
        "approach": {
          "description": "High-level direction/method",
          "title": "Approach",
          "type": "string"
        },
        "depends_on": {
          "description": "Existing artifacts this depends on, each with a short type label",
          "items": {
            "$ref": "#/$defs/ArtifactDep"
          },
          "title": "Depends On",
          "type": "array"
        }
      },
      "required": [
        "type",
        "objective",
        "approach"
      ],
      "title": "ArtifactDirection",
      "type": "object"
    },
    "Strategy": {
      "description": "A research strategy.\n\nContent fields have LLMPrompt + LLMStructOut markers.\n``id`` is code-assigned (LLMPrompt only \u2014 visible in prompts, not LLM-generated).\n\nID format: gen_strat_idx{N}",
      "properties": {
        "title": {
          "description": "Short name for this strategy",
          "title": "Title",
          "type": "string"
        },
        "objective": {
          "description": "The novel contribution we're building toward",
          "title": "Objective",
          "type": "string"
        },
        "rationale": {
          "description": "Why this strategy is promising",
          "title": "Rationale",
          "type": "string"
        },
        "artifact_directions": {
          "description": "Artifacts to execute THIS iteration",
          "items": {
            "$ref": "#/$defs/ArtifactDirection"
          },
          "title": "Artifact Directions",
          "type": "array"
        },
        "expected_outcome": {
          "description": "What we'll have after this iteration's artifacts complete",
          "title": "Expected Outcome",
          "type": "string"
        },
        "summary": {
          "default": "",
          "description": "Brief summary of the strategy and its expected contribution",
          "title": "Summary",
          "type": "string"
        }
      },
      "required": [
        "title",
        "objective",
        "rationale",
        "artifact_directions",
        "expected_outcome"
      ],
      "title": "Strategy",
      "type": "object"
    }
  },
  "description": "Top-level wrapper for LLM strategy generation output.",
  "properties": {
    "strategies": {
      "description": "List of generated strategies",
      "items": {
        "$ref": "#/$defs/Strategy"
      },
      "title": "Strategies",
      "type": "array"
    }
  },
  "required": [
    "strategies"
  ],
  "title": "Strategies",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-06-15 20:00:26 UTC

```
### Goal

Develop an operational translation pipeline that converts unstructured textual content (e.g., short legal documents, news articles, kids' stories) into a formal first-order logic representation. The output must be capable of (probabilistic) reasoning using a logic reasoner (like Prolog), leveraging LLMs to dynamically resolve terminology, concepts, and relations that are not well defined in the explicit text.

### Reviewer Scope

Limit the technical core to areas the reviewer can deeply evaluate. Other fields are welcome for inspiration but should not host the substantive contribution.

Reviewer-evaluable areas: semantic technologies, logic programming, inductive logic programming, information retrieval, machine learning, LLMs, deep learning, knowledge extraction, knowledge graphs, reasoning, and text data analytics.

The pipeline should ingest a short document (approx. 3000 characters) and parse it into a structured, computable format. Methods may combine an LLM acting as a semantic translation engine (mapping natural text to first-order logic or Prolog predicates), a running logic interpreter (like SWI-Prolog) for symbolic execution, and the integration of upper ontologies like OpenCyc to supply necessary background structure and taxonomic grounding. Furthermore, an LLM should be deployed as a probabilistic reasoning engine to handle fuzzy unifications, semantic similarities, and logical gaps where strict symbolic matching fails due to language ambiguity.

Evaluation must be rigorous and compare the neuro-symbolic pipeline against purely neural baselines (e.g., standard RAG, chain-of-thought prompting) on standard logical reasoning benchmarks (e.g., RuleTaker, CLUTRR) or custom annotated datasets. It must specifically measure: (i) the precision and recall of atomic fact extraction directly from the original document, and (ii) the accuracy of multi-hop fact extraction and logical deductions that require synthesizing explicit document facts with implicit common-sense knowledge.

Outputs must provide human-auditable trace-graphs of the reasoning steps to clearly demonstrate the logical path taken.

Constraints: The pipeline must be highly reproducible on any short, professionally written documents. Inference must be executable on commodity hardware, and the system must report a quantified reduction in hallucination rates compared to raw LLM generation.

### Publication

Target ACL Knowledge Extraction track as the primary venue, with EMNLP or specialized neuro-symbolic AI conference tracks (e.g., NeSy) as fallback targets.

### Things to Avoid

Avoid simplistic propositional logic translations of the text. Avoid purely neural black-box systems that lack interpretable reasoning traces. The substantive contribution must be an operational, hybrid method for reasoning with textual content that explicitly minimizes hallucinations.
```
