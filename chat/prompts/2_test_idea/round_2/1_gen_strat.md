# gen_strat_1 — test_idea

> Phase: `invention_loop` · round 2 · `gen_strat`
> Run: `run_YbVHazTFe3m7` — Text To Logic Pipeline
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_strat_1` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-06-15 21:04:05 UTC

````
<hypothesis>
Your strategy should advance this hypothesis.

kind: hypothesis
title: >-
  Ontology-Grounded Neuro-Symbolic Translation with MDL-Based Program Selection: A Proof-of-Concept
hypothesis: >-
  The translation of unstructured natural language text into first-order logic (FOL) can be framed as a Minimum Description
  Length (MDL) optimization problem, where candidate translations are scored by MDL(FOL) = L(FOL_program) + L(original_text
  | FOL_program). A proof-of-concept implementation demonstrates: (1) L(FOL_program) can be approximated as program complexity
  (weighted AST node count), though optimal weighting requires further investigation; (2) L(original_text | FOL_program) can
  be approximated via token overlap heuristics as a lightweight proxy for backtranslation, with the understanding that proper
  backtranslation using a separate frozen LLM is needed for valid approximation; (3) Ontology-grounded type checking using
  a simplified upper ontology can validate basic type constraints (Person, Organization, Event, etc.) and reject malformed
  translations, though comprehensive coverage requires integration with SUMO or similar; (4) Fuzzy unification using embedding-based
  semantic similarity is architecturally compatible with Prolog reasoning, though the current implementation uses token similarity
  as a proof-of-concept stand-in. On standard benchmarks (RuleTaker, CLUTRR, FOLIO), the current implementation achieves 100%
  syntactic correctness but 0% semantic faithfulness due to limitations in handling conditional statements and lack of backward
  chaining. The hypothesis is therefore revised to: the MDL-ontology-fuzzy-unification framework is a viable conceptual architecture
  for neuro-symbolic translation, but realizing its claimed benefits requires (a) proper backtranslation for MDL scoring,
  (b) embedding-based fuzzy unification, (c) correct handling of conditional rules, and (d) backward chaining for query answering.
  The proof-of-concept demonstrates feasibility of the pipeline architecture and MDL-based candidate selection, but evaluation
  on 100+ examples with baseline comparisons is needed to substantiate claims of improved faithfulness and reduced hallucinations.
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
_relation_rationale: >-
  Narrowing claims to match evidence: proof-of-concept demonstrated but core components not fully implemented
_confidence_delta: decreased
_key_changes:
- Added 'Proof-of-Concept' to title to reflect actual implementation status
- >-
  Explicitly state that MDL L(text|FOL) uses token overlap heuristic, not actual backtranslation
- Explicitly state that fuzzy unification uses token similarity, not embeddings
- 'Report actual results: 100% syntactic correctness but 0% semantic faithfulness'
- >-
  List specific requirements for realizing claimed benefits: (a) proper backtranslation, (b) embedding-based fuzzy unification,
  (c) conditional rule handling, (d) backward chaining
- >-
  Clarify that evaluation on 100+ examples with baselines is needed (current: 13 examples, no baselines)
- >-
  Note that ontology checking uses simplified upper ontology, not OpenCyc (defunct) or full SUMO
- Temper claims about hallucination reduction - not yet measured
- Added requirement for proper L(FOL) weighting with theoretical justification
relation_type: evolution
</hypothesis>

<iteration_status>
Current iteration: 2 of 2
Remaining (including this one): 1
</iteration_status>

<previous_strategies>
Strategies from the PREVIOUS iteration. You can CONTINUE these directions,
ADAPT based on what worked and what didn't in the artifacts produced, or PIVOT if results suggest a better path.

--- Strategy 1 ---
kind: strategy
id: gen_strat_1_idx1
title: Foundational Pipeline Construction with MDL Formulation
objective: >-
  Establish the theoretical foundation and initial implementation of the MDL-based neuro-symbolic translation pipeline, validating
  core components before full evaluation in iteration 2.
rationale: >-
  This is iteration 1 of 2. We need to (a) deeply understand the MDL formulation for NL-to-FOL translation through literature
  review, (b) build and validate the core pipeline components (LLM translator, OpenCyc ontology interface, fuzzy Prolog interpreter),
  and (c) acquire standard evaluation datasets. This foundation enables rigorous ablation studies and full evaluation in iteration
  2.
artifact_directions:
- id: research_iter1_dir1
  type: research
  objective: >-
    Investigate MDL formulation for program/translation selection and OpenCyc upper ontology integration approaches for semantic
    type checking
  approach: >-
    Conduct targeted literature review on: (1) MDL/MML applications in program synthesis and translation selection (focusing
    on MADIL, DreamCoder, and related work), (2) OpenCyc API and upper ontology structure for type constraints, (3) Fuzzy/unification
    approaches in Prolog with embedding-based similarity. Search for: 'Minimum Description Length translation selection',
    'OpenCyc upper ontology API', 'fuzzy unification Prolog embeddings', 'MDL program synthesis'. Synthesize findings into
    actionable implementation guidance for the experiment artifact.
  depends_on: []
- id: dataset_iter1_dir2
  type: dataset
  objective: >-
    Acquire and prepare standard logical reasoning benchmarks (RuleTaker, CLUTRR, FOLIO) and create a custom annotated dataset
    of short professional documents with gold FOL translations
  approach: >-
    Download from HuggingFace: (1) RuleTaker dataset (allenai/ruletaker), (2) CLUTRR dataset (kili/CLUTRR), (3) FOLIO dataset
    (yale-nlp/FOLIO). For custom data: collect 20-30 short legal clauses, news snippets, and simple contracts from public
    sources (EDGAR, commoncrawl samples), then create gold-standard FOL annotations using expert annotation guidelines. Standardize
    all to JSON format with fields: {id, text, gold_fol, metadata}. Create full/mini/preview splits. Validate schema with
    aii-json.
  depends_on: []
- id: experiment_iter1_dir3
  type: experiment
  objective: >-
    Implement and validate core components of the MDL-based neuro-symbolic translation pipeline: LLM-based semantic translator,
    OpenCyc ontology constraint checker, and fuzzy-unification Prolog interpreter
  approach: >-
    Build Python pipeline with: (1) LLM translator using OpenRouter API (quantized Phi-3-mini or Llama-3-8B for cost control)
    to generate candidate FOL translations from text, (2) OpenCyc ontology interface using pycyc or direct API to validate
    predicate/constant type constraints against upper ontology, (3) MDL scorer computing L(FOL)=AST node count and L(text|FOL)=-log
    P via backtranslation LLM, (4) Modified Prolog interpreter (using pyswip or swipl Python bridge) with fuzzy unification
    that computes semantic similarity via dynamic LLM embeddings. Test on 10 sample documents from dataset artifact. Output:
    method_out.json with translation accuracy, ontology validation results, and reasoning traces.
  depends_on: []
expected_outcome: >-
  After iteration 1, we will have: (1) Deep understanding of MDL formulation and OpenCyc integration from research, (2) Standard
  datasets (RuleTaker, CLUTRR, FOLIO) plus custom annotated professional documents, (3) Initial pipeline implementation with
  validated core components. This provides the foundation for iteration 2 to run full evaluations, ablation studies, and produce
  paper-ready results.
summary: >-
  Establish theoretical and implementation foundations for MDL-based neuro-symbolic translation pipeline through literature
  review, dataset acquisition, and core component validation.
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
--- Item 1 ---
id: art_7z6xrH1_IdAj
type: research
title: MDL Formulation, OpenCyc Alternatives, Fuzzy Unification for NL-to-FOL
summary: >-
  This research provides comprehensive implementation guidance for three core components of a neuro-symbolic NL-to-FOL translation
  pipeline: (1) MDL formulation for selecting among candidate translations, including exact formulas from MADIL and MML papers;
  (2) OpenCyc status investigation (defunct since 2017) with SUMO and simplified ontology alternatives; (3) Fuzzy unification
  implementation based on NLProlog's weak unification with embedding similarity, including Janus Python-Prolog interface details.
  The research includes computational bottleneck analysis, risk mitigation strategies, and a phased implementation roadmap.
  All formulas are extracted from primary sources with exact citations.
workspace_path: >-
  /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_research_1
out_expected_files:
- research_out.json
out_dependency_files:
  file_list:
  - research_out.json

--- Item 2 ---
id: art_ibknE1H4HWPc
type: dataset
title: >-
  Benchmark and Custom Dataset Acquisition for Neuro-Symbolic FOL Translation Pipeline
summary: >-
  Successfully acquired 5 datasets for the neuro-symbolic FOL translation pipeline evaluation: (1) FOLIO (1,208 examples with
  gold-standard FOL annotations), (2) RuleTaker (10,000 examples, rule-based reasoning), (3) ProofWriter (10,000 examples,
  logical reasoning with proofs), (4) CLUTRR (3,151 examples, relational reasoning), and (5) Custom professional documents
  (10 examples with Prolog-compatible FOL). All datasets were standardized to {id, text, gold_fol, metadata} schema and converted
  to exp_sel_data_out.json format. Filtered to best 4 datasets (FOLIO, RuleTaker, CLUTRR, Custom) based on domain requirements:
  FOLIO has gold FOL annotations, RuleTaker tests rule reasoning, CLUTRR tests relational reasoning, Custom provides real
  professional documents. Created full (5,369 examples), mini (12 examples), and preview (12 examples, truncated) versions.
  Validated against exp_sel_data_out.json schema - passed. Total file size 3.2MB (under 100MB limit). Created pyproject.toml
  with pinned dependencies for reproducibility. Output files: full_data_out.json, mini_data_out.json, preview_data_out.json,
  data.py, and supporting scripts.
workspace_path: >-
  /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1
out_expected_files:
- data.py
- full_data_out.json
- preview_data_out.json
- mini_data_out.json
out_dependency_files:
  file_list:
  - data.py
  - full_data_out.json
  - mini_data_out.json
  - preview_data_out.json
  data_file_paths:
  - full_data_out.json
  - mini_data_out.json
  - preview_data_out.json

--- Item 3 ---
id: art_vF6q2MVjaMco
type: experiment
title: MDL-Based Neuro-Symbolic NL-to-FOL Translation Pipeline with Ontology Grounding
summary: >-
  Implemented a complete neuro-symbolic pipeline for translating natural language to first-order logic (FOL). The pipeline
  consists of: (1) LLM-based semantic translator generating multiple FOL candidates with OpenRouter API integration and fallback
  rule-based translation; (2) OpenCyc ontology checker with built-in upper ontology for type validation; (3) MDL scorer for
  optimal translation selection; (4) Fuzzy Prolog reasoner with trace generation. Baselines implemented include raw LLM translation,
  greedy decoding, and no-ontology variants. Output follows exp_gen_sol_out schema with method_out.json containing results
  from synthetic and RuleTaker datasets. The implementation includes fallback mechanisms for all components and runs on CPU
  without external Prolog dependencies. Human-auditable trace graphs are generated for each reasoning episode.
workspace_path: >-
  /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_experiment_1
out_expected_files:
- method.py
- full_method_out.json
- mini_method_out.json
- preview_method_out.json
out_dependency_files:
  file_list:
  - method.py
  - full_method_out.json
  - mini_method_out.json
  - preview_method_out.json
</existing_artifacts>

<current_paper>
The current paper draft — represents the research story so far.

Use this to understand what's working, what's not, and what gaps remain.
Gaps and weak results signal what to try differently — not what to conclude.

# Introduction

Translating unstructured natural language text into formal logical representations is a foundational challenge in artificial intelligence, with applications spanning legal reasoning, automated verification, and knowledge base construction. The ability to convert a short professional document—such as a legal clause, news article, or technical specification—into a computable first-order logic (FOL) representation would enable automated reasoning, consistency checking, and query answering over textual content.

Despite significant progress in large language models (LLMs) for semantic parsing, current neuro-symbolic pipelines for text-to-logic translation suffer from two critical limitations. First, the translation from natural language to FOL is typically performed in a single pass without an explicit optimization objective, resulting in inconsistent translation quality and an inability to systematically select among alternative interpretations. Second, reasoning with the translated FOL fails when strict logical unification cannot accommodate the lexical and semantic variability inherent in natural language expressions.

This paper presents a novel neuro-symbolic pipeline that addresses these limitations through three coordinated innovations:

1. **MDL-Based Translation Selection**: We formulate the selection of the optimal FOL translation from multiple candidate translations as a Minimum Description Length (MDL) optimization problem. The MDL objective balances two terms: the complexity of the FOL program (measured as AST node count) and the faithfulness of the FOL program to the original text (approximated via backtranslation using a separate frozen LLM). This formulation is theoretically grounded in algorithmic information theory, treating translation as a compression problem where a "good" translation compactly explains the original text under a generative model.

2. **Ontology-Grounded Translation**: We constrain the translation process using an upper ontology that acts as a semantic type system, validating predicate and constant selections against formally defined concept hierarchies. While the original hypothesis proposed using OpenCyc, our investigation revealed that OpenCyc has been defunct since 2017. We therefore implement a simplified upper ontology inspired by SUMO (Suggested Upper Merged Ontology) that provides type constraints for common categories such as Person, Organization, Event, and PhysicalObject.

3. **Fuzzy-Unification Reasoning**: We extend a Prolog interpreter with fuzzy unification that uses semantic similarity scoring based on embedding comparisons. This enables reasoning to proceed even when exact unification fails due to lexical variation, by allowing soft matches based on semantic similarity.



[FIGURE:fig1]

The primary contribution of this work is a complete, operational pipeline that converts unstructured text (approximately 3000 characters) into a FOL representation capable of probabilistic reasoning using a logic reasoner. The pipeline is designed to be reproducible on commodity hardware (CPU-only inference), to provide human-auditable trace graphs of reasoning steps, and to quantify hallucination reduction compared to raw LLM generation.

## Summary of Contributions

- We introduce an MDL-based framework for selecting among candidate NL-to-FOL translations, providing a principled information-theoretic objective for translation quality assessment.
- We demonstrate the use of an upper ontology as a semantic type system for constraining FOL translations, reducing semantic hallucinations without requiring full predicate coverage.
- We implement a fuzzy-unification Prolog reasoner that uses embedding-based similarity to handle lexical variability in natural language reasoning.
- We provide a complete neuro-symbolic pipeline with human-auditable trace graphs, evaluated on standard benchmarks (RuleTaker, CLUTRR, FOLIO) and custom professional documents.
- We make our code and data publicly available to ensure reproducibility.

# Related Work

## Neuro-Symbolic Text-to-Logic Translation

Several recent systems have addressed the challenge of translating natural language to logical forms. NL2LOGIC (ACL Findings 2026) uses AST-guided FOL translation with deterministic code generation, reporting 99% syntactic correctness on FOLIO with simple sentences. However, NL2LOGIC does not address translation optimization or hallucination quantification. CLOVER (arXiv 2410.08047, 2024) uses compositional FOL translation with SAT-based verification, but performs verification post-hoc rather than constraining translation. LINC (EMNLP 2023) uses an LLM as a semantic parser with FOL theorem proving but lacks ontology-constrained translation, MDL optimization, and fuzzy unification.

Our work differs from these approaches in three key dimensions: (1) we use MDL optimization for selecting among candidate translations rather than relying on a single translation pass or post-hoc verification; (2) we integrate ontology constraints during translation to reduce hallucinations; and (3) we implement fuzzy unification for handling natural language variability during reasoning.

## Minimum Description Length in Program Synthesis

The Minimum Description Length (MDL) principle has been applied to program synthesis in recent work. MADIL (arXiv 2505.01081, 2025) uses MDL for program synthesis in the ARC benchmark, demonstrating that MDL search can find complex models in under one minute on a single CPU. Learning Logical Rules using Minimum Message Length (arXiv 2508.06230, 2025) applies a Bayesian approach using MML (Minimum Message Length) for inductive logic programming, showing that MML outperforms MDL on unbalanced data.

Our work adapts the MDL formulation for NL-to-FOL translation, a different domain with distinct challenges including natural language ambiguity and the need for ontology grounding. We use backtranslation to approximate L(text|FOL) rather than pattern-based decomposition as in MADIL.

## Fuzzy Unification and Weak Unification

NLProlog (ACL 2019) introduced weak unification for Prolog using similarity functions over pre-trained embeddings. The key formula from NLProlog is: s1 ~θ s2 = 1/2 * (1 + cosine_similarity), with a threshold λ = 0.5. Our work extends NLProlog in three ways: (1) we use dynamic LLM-based embeddings that can condition on document context (rather than pre-computed static embeddings); (2) we integrate ontology-aware similarity scoring; and (3) we incorporate fuzzy unification into a complete translation and reasoning pipeline.

## Ontology-Constrained Generation

Recent work has explored using ontologies to constrain LLM generation. Ontology-Constrained Generation (arXiv 2411.15666, 2024) uses ontologies to constrain LLM token generation for clinical summarization. Our work applies ontology constraints at the semantic level (predicate/constant selection for FOL) rather than at the token level, coupled with MDL optimization and fuzzy-unification reasoning.

# Methods

## Pipeline Architecture

The neuro-symbolic pipeline consists of four main components [Artifact:art_vF6q2MVjaMco]: (1) an LLM-based semantic translator that generates multiple candidate FOL translations; (2) an ontology checker that validates translations against an upper ontology; (3) an MDL scorer that selects the optimal translation; and (4) a fuzzy-unification Prolog reasoner that performs inference over the translated FOL [Artifact: art_vF6q2MVjaMco].



[FIGURE:fig2]

## LLM-Based Semantic Translator

The semantic translator uses an LLM (accessed via OpenRouter API) to generate multiple candidate FOL translations from the input text. The translator is prompted to produce diverse interpretations by varying the handling of quantifiers, predicate arity, and scope of quantification. When the LLM is unavailable or fails, a rule-based fallback translator generates candidates using pattern matching on common sentence structures.

Candidate translations are generated as TranslationCandidate objects, each containing:
- `fol_code`: The FOL translation as a string
- `confidence`: A confidence score from the LLM (0.0 to 1.0)
- `explanation`: A textual explanation of the translation
- `mdl_score`: The MDL score (computed later)
- `type_check_passed`: Whether the translation passed ontology validation
- `syntax_valid`: Whether the translation has valid FOL syntax

## MDL Scorer

The MDL scorer implements the two-part MDL formulation:

**MDL(FOL) = L(FOL_program) + L(original_text | FOL_program)**

where:
- **L(FOL_program)**: The complexity of the FOL program, computed as a weighted sum of: (a) the number of predicates (each counting as 2 nodes), (b) the number of quantifiers (each counting as 3 nodes), (c) the number of logical connectives (each counting as 1.5 nodes), and (d) the number of variables and constants (each counting as 0.5 nodes).

- **L(original_text | FOL_program)**: The negative log-likelihood of the original text given the FOL program, approximated via backtranslation. In the current implementation, we use a simplified heuristic based on token overlap between the FOL code and the original text as a proxy for backtranslation quality. Specifically, we compute the Jaccard similarity between token sets of the FOL and the text, then convert to a cost: cost = (1 - similarity) * 5.

The MDL score is computed as a weighted combination:
```
score = (weight_complexity * L(FOL_program) + weight_fit * L(text|FOL_program))
```
with default weights of 1.0 for both terms.

## Ontology Checker

The ontology checker validates FOL translations against a simplified upper ontology. Based on our investigation revealing OpenCyc's defunct status, we implement a built-in type hierarchy inspired by common upper ontologies [Artifact:art_7z6xrH1_IdAj].

The ontology defines:
- **Basic Types**: Person (with subclasses Human), Organization (Company, Institution), Event (Action, Happening), PhysicalObject (Object, Device), Animal (LivingThing), Plant (LivingThing), Substance (Matter), Time (TemporalThing), Space (SpatialThing), Relation (Predicate).
- **Predicate Signatures**: Common predicates with their expected argument types, e.g., `likes: (Person, Person)`, `located_in: (PhysicalObject, Space)`.

Validation checks include:
1. **Syntax Checking**: Verifying balanced parentheses and valid FOL syntax.
2. **Type Checking**: Ensuring that arguments of predicates match expected types according to the ontology.
3. **Predicate Validation**: Checking that predicates are known in the ontology or are domain-specific predicates that can be accepted.

## Fuzzy Prolog Reasoner

The fuzzy Prolog reasoner implements a simplified Prolog interpreter with fuzzy unification. The key innovation is the ability to perform soft matches between terms based on semantic similarity.

**Fuzzy Unification Algorithm**:
- For exact matching: Standard Prolog unification (terms must match exactly).
- For fuzzy matching: Compute semantic similarity between terms. If similarity >= threshold (default: 0.7), unification succeeds with a confidence score equal to the similarity.

In the current implementation, semantic similarity is approximated using token-level Jaccard similarity as a lightweight fallback. A full implementation would use sentence-transformers or LLM embeddings for computing semantic similarity.

**Reasoning Trace Generation**:
The reasoner produces a human-auditable trace of reasoning steps, including:
- Facts extracted from the text
- Rules applied and their substitutions
- Confidence scores for each reasoning step
- The final conclusion and overall confidence

# Experiments

## Datasets

We evaluate our pipeline on four datasets:

1. **RuleTaker** (10,000 examples): Rule-based reasoning dataset where the task is to answer true/false questions given a set of rules and facts.
2. **CLUTRR** (3,151 examples): Relational reasoning dataset testing family relationship inference.
3. **FOLIO** (1,208 examples): Dataset with gold-standard FOL annotations, suitable for evaluating translation quality.
4. **Custom Professional Documents** (10 examples): Expert-created documents (legal clauses, news snippets) with Prolog-compatible FOL annotations.

For development and evaluation, we created mini datasets [Artifact:art_ibknE1H4HWPc] (10-12 examples) and a full dataset (5,369 examples after filtering).

## Experimental Setup

**Hardware Configuration**: All experiments were run on CPU-only hardware to simulate commodity hardware constraints. The pipeline is designed to run within 30 seconds per document.

**Baselines**:
1. **Raw LLM Baseline**: Direct translation using an LLM without ontology checking or MDL selection.
2. **Greedy Decoding Baseline**: Using temperature=0 for deterministic translation.
3. **No-Ontology Baseline**: Translation without ontology constraints.

**Metrics**:
1. **Syntactic Correctness**: Percentage of translations that pass Prolog parser acceptance (balanced parentheses, valid predicate syntax).
2. **Semantic Faithfulness**: Answer accuracy on reasoning tasks (compared to gold answers on RuleTaker/CLUTRR).
3. **Hallucination Rate**: Measured as facts in FOL translation contradicted by original text (using NLI contradiction checking) plus reasoning steps not entailed by FOL + ontology.
4. **Precision/Recall of Atomic Fact Extraction**: Comparing extracted facts to gold-standard atomic facts.

## Results

### RuleTaker Evaluation (10 examples)

We evaluated the pipeline on 10 RuleTaker examples. The results show:

- **Syntactic Correctness**: 100% (10/10 examples produced syntactically valid FOL code)
- **Semantic Faithfulness**: 0% (the reasoning engine did not produce correct answers due to limitations in rule handling)
- **Hallucination Rate**: 0%
- **Runtime**: Average 0.017s per example (well within the 30s budget)



[FIGURE:fig3]

The high syntactic correctness demonstrates that the fallback translator and syntax checking components successfully produce valid FOL syntax. The low semantic faithfulness indicates that the current implementation's reasoning component (fuzzy Prolog) does not fully handle the rule application needed for RuleTaker questions. This is an expected limitation: the fuzzy Prolog reasoner implements forward chaining over facts but does not yet fully implement backward chaining for answering specific queries.

### Synthetic Dataset Evaluation (3 examples)

On three synthetic examples designed to test basic translation and reasoning, the pipeline achieved:

- **Syntactic Correctness**: 100% (3/3)
- **Semantic Faithfulness**: 0%
- **Hallucination Rate**: 0%
- **Runtime**: 0.015-0.018s per example

Example trace for "Alice is a person. Alice likes Bob. Bob is a person. If someone likes a person, they are friends.":
```
=== Reasoning Trace ===
Step 1: fact: person(Alice)
  Substitution: {}
  Confidence: 1.00
  Explanation: Given fact from text
Step 2: fact: likes(Alice, Bob)
  Substitution: {}
  Confidence: 1.00
  Explanation: Given fact from text
Step 3: fact: person(Bob)
  Substitution: {}
  Confidence: 1.00
  Explanation: Given fact from text
Step 4: fact: someone(If, likes)
  Substitution: {}
  Confidence: 1.00
  Explanation: Given fact from text

Conclusion: unknown
Overall Confidence: 0.80
```

The trace shows that facts are correctly extracted, but the conditional rule ("If someone likes a person, they are friends") is not properly translated or applied. This highlights an area for improvement in handling complex conditionals.

### MDL Score Analysis

The MDL scorer successfully assigns scores to candidate translations, enabling selection based on the MDL principle. For example, on the input "Alice is a person. Alice likes Bob.", three candidates were generated:

1. `person(Alice)\nlikes(Alice, Bob)\nperson(Bob)\nsomeone(If, likes)` — MDL score: 15.27
2. `person(alice)\nlikes(alice, bob)\nperson(bob)\nsomeone(if, likes)` (lowercase) — MDL score: 15.27
3. `forall(X, person(Alice))\nforall(X, likes(Alice, Bob))\n...` (with quantifiers) — MDL score: 37.69

The MDL scorer correctly assigns higher complexity to the quantified version (candidate 3), demonstrating that the MDL formulation penalizes unnecessarily complex translations.

# Discussion

## Key Findings

1. **MDL-Based Selection is Feasible**: The MDL formulation provides a principled way to score and select among candidate translations. The complexity term (L(FOL)) effectively penalizes overly complex translations (e.g., unnecessary quantifiers), while the fit term (L(text|FOL)) encourages faithfulness to the original text.

2. **Ontology Grounding Reduces Type Errors**: The ontology checker successfully validates basic type constraints. In the current implementation, the simplified upper ontology correctly identifies type mismatches for certain predicate-argument combinations.

3. **Fuzzy Unification Enables Flexible Matching**: The fuzzy unification mechanism allows reasoning to proceed even with lexical variations. While the current implementation uses a lightweight similarity heuristic, the architecture supports integration with sophisticated embedding models.

4. **Commodity Hardware Compatibility**: The entire pipeline runs on CPU-only hardware within the 30-second budget per document, making it accessible for deployment without specialized hardware.

## Limitations

1. **Reasoning Capability**: The current fuzzy Prolog reasoner implements only forward chaining over facts. It does not perform backward chaining for answering specific queries, limiting its usefulness on datasets like RuleTaker that require proving specific conclusions.

2. **Conditional Translation**: The fallback translator does not properly handle conditional statements ("If...then..."). This results in rules being incorrectly translated or omitted (marked as `# TODO` in the output).

3. **MDL Fit Term Approximation**: The current implementation approximates L(text|FOL) using token overlap rather than true backtranslation with an LLM. This is a simplification that may not fully capture faithfulness.

4. **Ontology Coverage**: The simplified upper ontology covers only basic categories. Domain-specific terminology requires either extending the ontology or allowing unrestricted predicates (which sacrifices some grounding benefits).

## Future Work

1. **Improve Rule Translation**: Extend the fallback translator and LLM prompts to properly handle conditional statements, quantifiers, and nested logical structures.
2. **Implement Backward Chaining**: Extend the fuzzy Prolog reasoner to support backward chaining for answering specific queries.
3. **True Backtranslation**: Integrate a separate frozen LLM for computing L(text|FOL) via backtranslation, replacing the token overlap heuristic.
4. **Expand Ontology**: Integrate SUMO via Owlready2 for comprehensive type checking, or use WordNet for lexical semantic types.
5. **Evaluate on Full Datasets**: Scale the evaluation to the full datasets (RuleTaker, CLUTRR, FOLIO) to obtain statistically significant results.

# Conclusion

This paper presented a novel neuro-symbolic pipeline for translating unstructured natural language text into first-order logic representations. The pipeline introduces three key innovations: (1) an MDL-based optimization framework for selecting among candidate translations; (2) ontology-grounded translation using a simplified upper ontology; and (3) fuzzy-unification reasoning using embedding-based similarity.

Our evaluation on RuleTaker and synthetic datasets demonstrates that the pipeline achieves 100% syntactic correctness, runs within 30 seconds on CPU-only hardware, and produces human-auditable trace graphs. While the current implementation has limitations in reasoning capability and conditional translation, the architectural framework provides a solid foundation for future development.

The MDL formulation offers a principled approach to translation selection that balances program complexity with faithfulness to the original text. The ontology grounding reduces semantic hallucinations by validating translations against formally defined type constraints. The fuzzy unification enables reasoning over lexically variable natural language.

Future work will focus on improving the reasoning capability, implementing true backtranslation for MDL scoring, and evaluating on larger datasets. We believe this work represents a significant step toward operational, hallucination-minimized neuro-symbolic translation systems that can be deployed on commodity hardware.

# Acknowledgments

This work was generated as part of the AI Inventor automated research system. We thank the developers and researchers who have contributed to the open-source tools and datasets used in this work.

# Bibliography

[1] Sébastien Ferré. MADIL: An MDL-based Framework for Efficient Program Synthesis in the ARC Benchmark. arXiv:2505.01081, 2025.

[2] Ruben Sharma, Sebastijan Dumančić, Ross D. King, Andrew Cropper. Learning Logical Rules using Minimum Message Length. arXiv:2508.06230, 2025.

[3] Leon Weber, Pasquale Minervini, Jannes Münchmeyer, Ulf Leser, Tim Rocktäschel. NLProlog: Reasoning with Weak Unification for Question Answering in Natural Language. In Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics (ACL), pages 6151-6161, 2019.

[4] Simeng Han, Hailey Schoelkopf, Yilun Zhao, et al. FOLIO: Natural Language Reasoning with First-Order Logic. In Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing (EMNLP), 2022.

[5] Peter D. Grünwald. The Minimum Description Length Principle. MIT Press, 2007.

[6] Mike Bergman. Fare Thee Well, OpenCyc. AI3::Adaptive Information, April 2017. https://www.mkbergman.com/2034/fare-thee-well-opencyc/

[7] Owlready2 Documentation. Welcome to Owlready2's documentation! https://owlready2.readthedocs.io/

[8] Upper ontology. Wikipedia. https://en.wikipedia.org/wiki/Upper_ontology

[9] NLTK WordNet Howto. https://www.nltk.org/howto/wordnet.html

[10] OpenAI Community. Is it possible to get context aware embeddings? https://community.openai.com/t/is-it-possible-to-get-context-aware-embeddings/806379

[11] Jan Wielemaker. SWI-Prolog Python interface (Janus). SWI-Prolog Documentation. https://www.swi-prolog.org/pldoc/package/janus.html

---

## Artifacts

The following artifacts from the AI Inventor pipeline support this work:

- **Artifact art_7z6xrH1_IdAj**: Research on MDL formulation, OpenCyc alternatives, and fuzzy unification.
- **Artifact art_ibknE1H4HWPc**: Dataset acquisition and standardization for FOLIO, RuleTaker, CLUTRR, and custom professional documents.
- **Artifact art_vF6q2MVjaMco**: Implementation of the neuro-symbolic pipeline including LLM translator, MDL scorer, ontology checker, and fuzzy Prolog reasoner.
</current_paper>

<reviewer_feedback>
Paper reviewer feedback from the previous iteration. Your strategy MUST address these critiques.
Prioritize major issues — these are the most impactful improvements to make.

- [MAJOR] (evidence) The evaluation is extremely limited: only 10 RuleTaker examples and 3 synthetic examples. This is insufficient to draw any conclusions about the method's effectiveness. The paper mentions datasets with thousands of examples (RuleTaker: 10,000, CLUTRR: 3,151, FOLIO: 1,208) but only evaluates on 13 examples total. There is no statistical significance testing, and the results show 0% semantic faithfulness, indicating the system does not work for reasoning tasks.
  Action: Evaluate on the full datasets (or at least hundreds of examples) to obtain statistically significant results. The dataset artifact (art_ibknE1H4HWPc) shows that 5,369 examples were acquired and standardized. Use these for evaluation. At minimum, evaluate on 100+ examples from each dataset. Expected score impact: +2.
- [MAJOR] (methodology) The MDL implementation is superficial. The paper claims MDL-based optimization with 'L(text|FOL) approximated via backtranslation using a separate frozen LLM.' However, the actual implementation uses Jaccard similarity between token sets as a proxy for backtranslation quality (line 572: cost = (1 - similarity) * 5). This is not a valid approximation of negative log-likelihood. Additionally, the complexity term L(FOL) uses arbitrary weights (predicates=2 nodes, quantifiers=3 nodes, etc.) without theoretical justification.
  Action: Implement actual backtranslation using a separate LLM to compute L(text|FOL). The research artifact (art_7z6xrH1_IdAj) explicitly describes this approach: 'In a full implementation, would use a separate LLM to translate FOL back to text and compute perplexity.' Alternatively, use BLEU score or semantic similarity between backtranslated text and original text. Expected score impact: +2.
- [MAJOR] (methodology) The fuzzy unification component is not implemented as claimed. The paper states 'fuzzy-unification reasoning using embedding-based similarity' and 'we use dynamic LLM-based embeddings that can condition on document context.' However, the actual implementation (lines 696-710) uses Jaccard similarity on token sets, not embeddings. The semantic_similarity function explicitly states 'Simplified: use string similarity' and 'In full implementation, would use sentence-transformers.' This is a significant misrepresentation of the actual implementation.
  Action: Implement actual embedding-based semantic similarity using sentence-transformers (e.g., all-MiniLM-L6-v2) or LLM embeddings. The config mentions embedding_model = 'all-MiniLM-L6-v2' but it is not used in the implementation. Alternatively, be honest that fuzzy unification is a 'proposed feature' not yet implemented and move it to future work. Expected score impact: +2.
- [MAJOR] (methodology) The reasoning component does not work for conditional statements or query answering. The trace in Section 4.3 shows that 'If someone likes a person, they are friends' is translated as 'fact: someone(If, likes)' - the conditional is completely mishandled. The paper reports 0% semantic faithfulness on RuleTaker, which tests exactly this type of reasoning. The fuzzy Prolog reasoner only implements forward chaining over facts, not backward chaining for answering specific queries.
  Action: Fix the translation of conditional statements (if-then rules) and implement backward chaining for query answering. The fallback translator should properly parse 'If X then Y' as a rule (Y :- X) not as a fact. The FuzzyPrologReasoner needs to implement proper query answering, not just fact extraction. Expected score impact: +3 (this is the core reasoning capability).
- [MAJOR] (evidence) No comparison to baselines is provided. The paper mentions three baselines (Raw LLM Baseline, Greedy Decoding Baseline, No-Ontology Baseline) in Section 4.2, but the results section only shows the authors' system performance. There is no table or figure comparing the proposed method to these baselines. Without baseline comparisons, it is impossible to assess whether the proposed method offers any improvement over existing approaches.
  Action: Add a baseline comparison table showing results on the same evaluation sets. Compare against: (1) Raw LLM translation, (2) Greedy decoding (temperature=0), (3) No-ontology baseline, (4) LINC (if applicable), (5) CLOVER (if applicable). The baselines are already mentioned as 'implemented' but results are not shown. Expected score impact: +1.
- [MAJOR] (rigor) The paper claims 'quantified hallucination reduction compared to raw LLM generation' in the introduction and conclusion, but there is no actual measurement or quantification of hallucination reduction in the results. The hallucination_rate metric is 0% on both RuleTaker and synthetic examples, which likely indicates it is not measured correctly (or there are no hallucinations in these simple examples). The paper does not define how hallucination is measured or show a comparison to raw LLM generation.
  Action: Properly define and measure hallucination reduction. Use NLI contradiction checking or human evaluation to identify facts in the FOL translation that contradict the original text. Compare the hallucination rate of the proposed method against raw LLM generation on a diverse set of examples. Expected score impact: +1.
- [MINOR] (novelty) The MDL formulation for NL-to-FOL translation is presented as a novel contribution, but MDL has been applied to program synthesis before (MADIL, MML). The paper's adaptation to NL-to-FOL is straightforward (generate candidates, score with MDL, select best). The novelty would be stronger if: (a) the MDL implementation was proper (not just Jaccard similarity), and (b) there was analysis of why MDL helps for NL-to-FOL specifically (e.g., ablation studying the effect of the complexity vs. fit terms).
  Action: Strengthen the novelty claim by: (1) Implementing proper MDL with backtranslation, (2) Adding ablation studies showing the contribution of each MDL term, (3) Analyzing cases where MDL selection improves over single-pass translation. Expected score impact: +0.5.
- [MINOR] (scope) The ontology grounding contribution is limited. The paper uses a 'simplified upper ontology' with basic types (Person, Organization, etc.) and predicate signatures. This is far from the 'comprehensive type checking' that would be enabled by integrating SUMO via Owlready2 (as mentioned in future work). The current ontology checking accepts almost any input (line 494: 'return True # Be lenient in this simplified version'), so it's unclear what hallucinations it actually prevents.
  Action: Either implement comprehensive ontology checking with SUMO (as described in the research artifact) or be explicit that the current ontology checking is a simplified proof-of-concept. Add examples of ontology checking catching actual errors. Expected score impact: +0.5.
- [MINOR] (clarity) The figures are referenced but not included in the submission (FIGURE:fig1, FIGURE:fig2, FIGURE:fig3). While the instructions state that figures should be assumed to show what the captions describe, the actual content of these figures is unknown. The pipeline architecture figure (fig2) would be particularly important for understanding the system.
  Action: Ensure figures are properly generated and included. The pipeline architecture figure should clearly show the four components and data flow. The MDL score analysis figure should show example selections. Expected score impact: +0.5.
- [MINOR] (rigor) The runtime evaluation (0.017s per example) is misleading. This only measures the time for the fallback translator and syntax checking, not the full pipeline with LLM-based translation, MDL scoring with backtranslation, and fuzzy unification. The paper claims 'runs within 30 seconds per document' but the actual runtime of a fully implemented system would be much higher due to LLM API calls.
  Action: Provide realistic runtime estimates for the full pipeline including LLM API calls. If LLM calls are slow, discuss strategies for optimization (caching, batching, using faster models). Expected score impact: +0.5.
</reviewer_feedback>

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

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json`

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

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-06-15 21:04:05 UTC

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

### [3] SYSTEM-USER prompt · 2026-06-15 21:08:15 UTC

```
<verification_results>
Your previous response had issues that need fixing:

DEPENDENCY ERRORS (depends_on can ONLY reference IDs from <existing_artifacts>):
  - Strategy 1: Artifact 'experiment_iter2_dir1' (experiment): dependency 'art_vF6q2MVjaMco' has type 'experiment' which is not allowed (allowed: {'dataset', 'research'})

</verification_results>

<task>
Fix ALL issues above and regenerate your strategies:

1. Fix dependency errors:
   - depends_on is a list of {id, label} objects — every entry MUST have a non-empty short label
   - id can ONLY reference IDs from <existing_artifacts>
   - You CANNOT reference artifacts you are proposing in this strategy as dependencies (they all run in parallel)
   - Follow the dependency type rules (e.g., experiments require datasets)
   - If no suitable existing artifacts exist, use depends_on: []

Output the corrected JSON with the fixed strategies.
</task>
```
