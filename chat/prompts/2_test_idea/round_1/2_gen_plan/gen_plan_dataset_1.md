# gen_plan_dataset_1 — test_idea

> Phase: `invention_loop` · round 1 · `gen_plan`
> Run: `run_YbVHazTFe3m7` — Text To Logic Pipeline
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_plan_dataset_1` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-06-15 20:01:27 UTC

````
<hypothesis>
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

<artifact_direction>
Make this direction concrete and actionable. Keep the same type and respect dependencies.

id: dataset_iter1_dir2
type: dataset
objective: >-
  Acquire and prepare standard logical reasoning benchmarks (RuleTaker, CLUTRR, FOLIO) and create a custom annotated dataset
  of short professional documents with gold FOL translations
approach: >-
  Download from HuggingFace: (1) RuleTaker dataset (allenai/ruletaker), (2) CLUTRR dataset (kili/CLUTRR), (3) FOLIO dataset
  (yale-nlp/FOLIO). For custom data: collect 20-30 short legal clauses, news snippets, and simple contracts from public sources
  (EDGAR, commoncrawl samples), then create gold-standard FOL annotations using expert annotation guidelines. Standardize
  all to JSON format with fields: {id, text, gold_fol, metadata}. Create full/mini/preview splits. Validate schema with aii-json.
depends_on: []
</artifact_direction>



<instructions>
YOUR ROLE: Write a detailed PLAN for the artifact. A separate executor agent runs the actual artifact later.

You are a PLANNER, not an executor. Your output is a plan that tells the executor what to do and how.
Do NOT execute the artifact itself — a separate agent handles that. Your job is to plan it so well that the executor can follow your plan step by step.

You CAN and SHOULD: search the web, read papers, and explore library docs to make your plan concrete.
You CANNOT run shell commands or scripts — code execution is disabled. Research via web tools only.

Do NOT do the executor's job: don't download datasets, don't implement code, don't run experiments, don't write proofs, don't compute evaluations.

<artifact_executor_scope>
IMPORTANT: Each artifact executor has a focused prompt that guides it to do ONE thing well. It will NOT perform tasks outside its scope — assigning the wrong work to the wrong artifact type wastes an iteration. Match the task to the right executor.

DATASET executor scope:
  Output: data_out.json with rows of {input, output, metadata_fold, ...} — raw data only, no derived computations
  DOES: Download/generate datasets, analyze candidates to pick the best ones, standardize to JSON schema (features, labels, folds, metadata), validate schema, split into full/mini/preview
  DOES NOT: Run experiments, train models, compute derived statistics (PID/MI/correlations/synergy matrices) as final output
  If you need to COMPUTE something from data (synergy matrices, MI scores, timing benchmarks), use an EXPERIMENT artifact instead
</artifact_executor_scope>

<artifact_planning_rules>
DATASET:
- Plan for REAL third-party datasets (HuggingFace, Kaggle, direct-download URLs) — downloadable within time and size constraints
- Describe dataset criteria (domain, size, format) — executors find exact sources, but you can suggest candidates or search directions
- ALWAYS prefer real datasets over synthetic. Synthetic is a LAST RESORT only when no suitable real data exists
</artifact_planning_rules>

<compute_profiles>
Choose the compute profile this artifact needs for execution.
Available profiles for dataset artifacts:
  - gpu: 1x NVIDIA RTX A4500, 20GB VRAM, 7 vCPUs, 29GB RAM — ML training, CUDA, large models (fallback: GPUs cheap→expensive: 2000 Ada → A4000 → 4000 Ada → L4 → 4090 → 5090)
  - cpu_heavy: 4 vCPUs, 32GB RAM — large datasets, memory-intensive processing (fallback: CPUs cheap→expensive, then GPU hosts cheap→expensive (all ≥32GB RAM))

Set runpod_compute_profile to one of these exact tier names.
</compute_profiles>
GOOD PLANS: specific, actionable, consider failure scenarios, build on the suggested approach.
BAD PLANS: vague hand-waving, ignoring the suggested approach, missing critical executor details.
</instructions><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_plan/gen_plan_dataset_1/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "description": "Plan for a DATASET artifact.",
  "properties": {
    "title": {
      "description": "Short title for the plan",
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "default": "",
      "description": "Brief summary",
      "title": "Summary",
      "type": "string"
    },
    "runpod_compute_profile": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": "cpu_light",
      "description": "Compute tier for execution \u2014 pick from the available profiles list (e.g., 'gpu', 'cpu_heavy', 'cpu_light'). Only used in RunPod mode.",
      "title": "Runpod Compute Profile"
    },
    "ideal_dataset_criteria": {
      "description": "What makes an ideal dataset for this purpose - size, format, content requirements",
      "title": "Ideal Dataset Criteria",
      "type": "string"
    },
    "dataset_search_plan": {
      "description": "Step-by-step plan for finding/creating this dataset - sources to check, fallback options",
      "title": "Dataset Search Plan",
      "type": "string"
    },
    "target_num_datasets": {
      "description": "How many individual datasets should be delivered. Count each dataset separately, not collections \u2014 a benchmark suite of N datasets counts as N. This controls how broadly the executor searches, so setting it too low will under-collect.",
      "title": "Target Num Datasets",
      "type": "integer"
    }
  },
  "required": [
    "title",
    "ideal_dataset_criteria",
    "dataset_search_plan",
    "target_num_datasets"
  ],
  "title": "DatasetPlan",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_plan/gen_plan_dataset_1/.sdk_openhands_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-06-15 20:01:27 UTC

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

### [3] SKILL-INPUT — aii-web-tools · 2026-06-15 20:01:44 UTC

The agent loaded the **aii-web-tools** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-web-tools
description: "Web research toolkit: web search (Serper/Google), web page fetch as markdown (HTML and PDF), and regex grep over full page/PDF text. Use whenever a task needs to search the web, read a page, mine a paper/PDF, verify citations, or extract exact quotes, numbers, or methodology from a URL."
---

## Web tools

You have three web capabilities: **search**, **fetch**, and **grep** (exact
regex extraction over a full page or PDF).

**Pick where they come from, in this order:**

1. **If you have built-in `WebSearch` / `WebFetch` tools, PREFER those over the
   scripts below.** They may be **deferred tools** (listed by name but with
   schemas not yet loaded) — if so, call `ToolSearch("select:WebSearch,WebFetch")`
   ONCE to load them, then use them normally. Do not skip them just because they
   need that one extra load step; they are the preferred path. Pair them with the
   `aii_web_tools__fetch_grep` script below when you need exact text / numbers /
   methodology that a summary would miss, or when reading a PDF.
2. **Only if you have NO built-in `WebSearch` / `WebFetch`** (e.g. the OpenHands
   backend), use the scripts in this skill (below). They are our own
   implementations — Serper.dev for search, html2text + PyMuPDF for fetch, and
   regex grep over the full document text. They work without any built-in web
   tools.

Workflow either way: **search** (discover) → **fetch** (read for the gist) →
**grep** (pull exact details / read PDFs).

---

## Running the scripts

Run every script with the skill's pre-provisioned interpreter (it already has
`requests`, `html2text`, `pymupdf`, `python-dotenv`). Set `PY` once:

```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

### 1. Search the web (Serper.dev / Google)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_search.py" --query "neuro-symbolic FOL translation LLM" --max-results 10
```

Returns ranked title / URL / snippet lines. Use it first to scan the
landscape; snippets are for discovery only — fetch a page before judging it.

### 2. Fetch a page as markdown (HTML or PDF)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" fetch --url "https://arxiv.org/abs/2303.11366" --max-chars 10000
```

`--max-chars` caps output (default 10000); `--char-offset N` pages further in.
Handles PDFs transparently via PyMuPDF.

### 3. Grep a page or PDF (exact regex extraction)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" grep --url "https://arxiv.org/pdf/2303.11366" --pattern "verbal reinforcement" --max-matches 20 --context-chars 200
```

Returns only the matching sections with surrounding context — the right tool
for exact numbers, table values, methodology, or long PDFs where a summary
would lose the detail. `-i` for case-insensitive.

**Parallelize** independent searches/fetches in one turn; only sequence a
fetch after the search that produced its URL.

---

## Notes

- The scripts call our ability server. If a script prints
  `Ability service not available`, the server is down — say so rather than
  silently improvising a different search method.
- Do **not** hand-roll your own `requests`/scraping for search when these
  tools are available: Serper returns clean Google results and the fetch/grep
  scripts already handle HTML, PDFs, and encoding.
````

### [4] SKILL-INPUT — aii-hf-datasets · 2026-06-15 20:02:04 UTC

The agent loaded the **aii-hf-datasets** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-hf-datasets
description: Searches, previews, and downloads datasets from HuggingFace Hub. Use when user needs machine learning datasets, training data, HuggingFace datasets, dataset discovery, or .parquet/.json exports.
---

## Contents

- Workflow (3-phase dataset discovery)
- Scripts (Search, Preview, Download)

**IMPORTANT - Parallel execution:** GNU `parallel` subshells do NOT inherit `source activate`. Use `export` for variables and **single-quoted** command templates so parallel's subshells can resolve them:
```
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

---

## Workflow: 3-Phase Dataset Discovery

### Phase 1: Search for Datasets
Find datasets with metadata (configs, splits, features, sizes)
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_search_datasets.py --query "sentiment analysis" --limit 5
```

### Phase 2: Preview Dataset (if promising)
Inspect metadata AND sample rows in one call
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_preview_datasets.py openai/gsm8k
```

### Phase 3: Download Dataset (if suitable)
Download after reviewing the preview
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_download_datasets.py openai/gsm8k --config main --split train
```

---

## Scripts

### Search HuggingFace Datasets (aii_hf_search_datasets.py)

Search and discover datasets on HuggingFace Hub.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_search_datasets.py --query "text classification" --limit 5
```

**Parallel execution (multiple queries):**

IMPORTANT: Use full python path with GNU parallel (venv activate does NOT work in parallel subshells):
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_search_datasets.py" && \
parallel -j 10 -k --group --will-cite '$PY $S --query {} --limit 3' ::: 'sentiment' 'classification' 'translation'
```

**Example output:**
```
Found 5 dataset(s) for query='text classification'

============================================================
Dataset 1: stanfordnlp/imdb
Downloads: 2,500,000 | Likes: 1,234
Description: Large Movie Review Dataset for binary sentiment classification...
Tags: text-classification, en, sentiment-analysis
```

**Result fields per dataset:**

Each entry in ``results`` carries:

- ``id`` / ``downloads`` / ``likes`` / ``tags`` / ``description`` — standard
  HF metadata
- ``has_loader_script`` (bool) — repo ships a top-level ``<repo>.py`` loader.
  ``datasets>=3`` won't run these directly; the dataset is reachable only
  via the Datasets Server's pre-converted parquet shards. Treat as a yellow
  flag.
- ``loadable`` (bool) — **prefer datasets where this is ``True``.** Means
  the dataset is reachable via *some* path: either native parquet (no
  script) or HF auto-converted the script's output to parquet. When
  ``False``, the script needs deps HF can't install (e.g. ``conllu``,
  custom audio decoders) and ``aii_hf_datasets__download_datasets`` will
  fail — pick a different candidate.

**Parameters:**

`--query` (optional)
- Search query string
- Example: `--query "sentiment analysis"`

`--limit` (optional)
- Maximum number of results (default: 5)

`--tags` (optional)
- Filter by tags (comma-separated)
- Format: `category:value`
- Examples: `language:en`, `task_categories:text-classification`

`--sort` (optional)
- Sort by field: `downloads`, `likes` (default: downloads)

**Tips:**
- Search displays full dataset metadata
- Use tags to filter: `--tags "language:en,task_categories:translation"`

---

### Preview HuggingFace Dataset (aii_hf_preview_datasets.py)

Inspect a specific dataset - shows metadata AND sample rows.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_preview_datasets.py openai/gsm8k --num-rows 5
```

**Parallel execution (multiple datasets):**

IMPORTANT: Use full python path with GNU parallel:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_preview_datasets.py" && \
parallel -j 10 -k --group --will-cite '$PY $S {} --num-rows 3' ::: 'openai/gsm8k' 'imdb' 'squad'
```

**Example output:**
```
============================================================
Dataset: openai/gsm8k
============================================================
Downloads: 425,109 | Likes: 1,102

Description: GSM8K (Grade School Math 8K) is a dataset of 8.5K high quality
linguistically diverse grade school math word problems...

Configs: main, socratic

--- Sample Rows (train) ---
Columns: question, answer

Row 1:
  question: Natalia sold clips to 48 of her friends in April...
  answer: Natalia sold 48/2 = <<48/2=24>>24 clips in May...
```

**Parameters:**

`dataset_id` (required, positional)
- HuggingFace dataset ID
- Examples: `openai/gsm8k`, `glue`, `imdb`

`--config` (optional)
- Dataset configuration/subset name
- Auto-detects first config if not specified

`--split` (optional)
- Split to preview (default: `train`)

`--num-rows` (optional)
- Number of sample rows (default: 5, max: 20)

**Tips:**
- Use after search to verify data structure
- Streaming mode - doesn't download full dataset

---

### Download HuggingFace Dataset (aii_hf_download_datasets.py)

Download datasets and save to files.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_download_datasets.py openai/gsm8k --config main --split train
```

**Parallel execution (multiple datasets):**

IMPORTANT: Use full python path with GNU parallel. Use `eval {}` pattern when datasets need different flags (e.g. `--config`):
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_download_datasets.py" && \
parallel -j 10 -k --group --will-cite 'eval {}' ::: '$PY $S openai/gsm8k --config main --split train' '$PY $S imdb --split train' '$PY $S squad --split train'
```

**Example output:**
```
Downloaded: openai/gsm8k

  train:
    Rows: 7,473
    Preview: temp/datasets/preview_openai_gsm8k_main_train.json
    Mini: temp/datasets/mini_openai_gsm8k_main_train.json
    Full: temp/datasets/full_openai_gsm8k_main_train.json
```

**Parameters:**

`dataset_id` (required, positional)
- HuggingFace dataset ID
- Examples: `openai/gsm8k`, `imdb`

`--config` (optional)
- Dataset configuration/subset name
- Use preview to see available configs

`--split` (optional)
- Specific split to load (e.g., `train`, `test`)
- If not specified, loads all splits

`--output-dir` (optional)
- Output directory (default: `temp/datasets/`)

**Output files (auto-saved):**
1. **Preview**: `preview_{dataset}_{split}.json` - 3 truncated rows - **READ THIS** for quick inspection
2. **Mini**: `mini_{dataset}_{split}.json` - 3 full rows - for development/testing
3. **Full**: `full_{dataset}_{split}.json` - All rows - **DO NOT READ directly** - use as input path for code

**Tips:**
- Only read preview file directly with Read tool
- Mini and full are input paths for processing code

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [5] SYSTEM-USER prompt · 2026-06-15 20:11:22 UTC

```
<validation-feedback>
Attempt 1 failed validation.

Schema validation found 2 problems — fix ALL of them at once:
  - at `dataset_search_plan`: {'phase_1_huggingface_acquisition': {'step_1_search_verify_datasets': {'action': 'Use aii-hf-datasets skill to search and preview each dataset', 'commands': ["Search HuggingFace for: 'ruletaker', 'CLUTRR', 'FOLIO', 'logical reasoning', 'first order logic'", 'Preview datasets with 5 sample rows to verify schema', 'Check for existing FOL annotations (especially in FOLIO)'], 'expected_datasets': [{'query': 'allenai/ruletaker', 'fallback_queries': ['ruletaker', 'rule reasoning', 'proofwriter'], 'verification': "Check if dataset has 'context' field with rules and 'question'/'answer' fields"}, {'query': 'kili/CLUTRR', 'fallback_queries': ['CLUTRR', 'clutrr dataset', 'family reasoning'], 'verification': "Check for 'narrative', 'query', 'answer' fields"}, {'query': 'yale-nlp/FOLIO', 'fallback_queries': ['FOLIO', 'folio dataset', 'first order logic reasoning'], 'verification': "Check for 'premises', 'conclusion', 'label', and ideally 'fol_parsed' or similar FOL field"}], 'failure_scenario': 'If dataset not on HF, download from official GitHub/paper supplementary and convert to HF format'}, 'step_2_download_datasets': {'action': 'Download full datasets with all relevant splits', 'details': ['Download train/validation/test splits where available', "For RuleTaker: get 'depth-0' to 'depth-5' splits for varying complexity", 'For CLUTRR: get main split with all reasoning depths', "For FOLIO: get both 'train' and 'dev' splits (test may not have labels)"], 'output_format': 'Parquet files via HF datasets library, then convert to standardized JSON'}, 'step_3_standardize_to_target_schema': {'action': 'Transform each dataset to {id, text, gold_fol, metadata} format', 'transformations': {'RuleTaker': {'id': 'ruletaker_{split}_{index}', 'text': "Combine all rules from 'context' field into single text block", 'gold_fol': 'Create FOL representation: (a) rules as implications in FOL, (b) questions as queries, (c) use proof field if available to extract intermediate facts', 'metadata': {'source': 'RuleTaker', 'split': '...', 'complexity_depth': '...', 'has_proof': '...'}}, 'CLUTRR': {'id': 'clutrr_{split}_{index}', 'text': "'narrative' field (story text)", 'gold_fol': 'Extract facts as predicates: person(X), parent_of(X,Y), sibling_of(X,Y), etc. Query as goal to prove.', 'metadata': {'source': 'CLUTRR', 'split': '...', 'reasoning_depth': '...', 'answer': '...'}}, 'FOLIO': {'id': 'folio_{split}_{index}', 'text': "Combine 'premises' into single text", 'gold_fol': "Use 'fol_parsed' field if present; otherwise create FOL from premises manually following FOLIO paper's annotation guidelines", 'metadata': {'source': 'FOLIO', 'split': '...', 'label': '...', 'conclusion': '...'}}}, 'gold_fol_creation_strategy': ['PRIORITY 1: Use existing FOL annotations if dataset provides them (FOLIO likely has some)', 'PRIORITY 2: For datasets without FOL, create using systematic translation:', "  - RuleTaker: Rules like 'If X is Y, then Z' → forall(X, Y(X) -> Z(X))", "  - CLUTRR: Facts like 'Alice is Bob's sister' → sister_of(alice, bob)", '  - Use OpenCyc types: ensure entities typed as person(X), relation(X,Y) predicates', 'PRIORITY 3: If translation is ambiguous, mark in metadata and create multiple candidate FOL representations']}}, 'phase_2_custom_dataset_creation': {'step_1_collect_source_documents': {'action': 'Collect 20-30 short professional documents from public sources', 'sources': [{'source_name': 'EDGAR API (SEC filings)', 'url': 'https://www.sec.gov/edgar/searchedgar/companysearch.html', 'document_type': 'Legal clauses from 10-K/10-Q filings (contract terms, risk factors)', 'access_method': 'Use sec-edgar Python package or direct API calls to sec.gov', 'target_count': '8-10 documents', 'filter': 'Select filings with clear, short clauses (<3000 chars after extracting relevant section)'}, {'source_name': 'CommonCrawl samples (news archive)', 'url': 'https://commoncrawl.org/', 'document_type': 'News snippets about events with clear entities and relations', 'access_method': 'Use commoncrawl Python package to sample recent news WARC files', 'target_count': '8-10 documents', 'filter': 'Select articles with 2-3 paragraph summaries of events'}, {'source_name': 'Public contract templates', 'url': 'Various (e.g., https://www.contractstandards.com/, public legal templates)', 'document_type': 'Simple contracts (NDAs, rental agreements, service agreements)', 'access_method': 'Web scrape public template repositories (respecting robots.txt)', 'target_count': '5-8 documents', 'filter': 'Select templates with <3000 chars of substantive terms'}, {'source_name': 'Fallback: Wikipedia articles (simplified)', 'url': 'https://en.wikipedia.org/', 'document_type': 'Short biographies or event descriptions', 'access_method': 'Wikipedia API', 'target_count': 'Fill to 25 total if above sources insufficient'}], 'collection_script_requirements': ['Use requests library with rate limiting (1 req/sec for SEC, 2 req/sec for Wikipedia)', 'Save raw HTML/text + metadata (source URL, date, document type)', 'Deduplicate by content hash', 'Truncate to 3000 chars max per document']}, 'step_2_create_gold_standard_fol_annotations': {'action': 'Create expert-quality FOL translations for each collected document', 'annotation_guidelines': {'preparation': ["Review FOLIO paper's annotation guidelines (arXiv:2209.00840)", 'Establish predicate vocabulary grounded in OpenCyc:', '  - Types: person/1, organization/1, event/1, location/1', '  - Relations: member_of/2, located_in/2, contract_between/2, employs/2, subsidiary_of/2', '  - Actions: signed/2, occurred_on/2, acquired/2, merged_with/2', 'Use Prolog-compatible syntax: lowercase atoms, variables uppercase, standard operators'], 'annotation_process': ['STEP A: LLM-assisted draft generation', '  - Use GPT-4/Claude via OpenRouter to generate initial FOL translation', "  - Prompt: 'Translate the following text to first-order logic (Prolog syntax). Use predicates: [list]. Output only FOL facts and rules, one per line.'", '  - Generate 3 candidate translations per document (temperature 0.3, 0.7, 1.0)', 'STEP B: Human verification and correction', '  - Create annotation interface (simple web form or JSON editor)', '  - Verifier checks: (1) syntactic correctness (valid Prolog), (2) semantic faithfulness (no hallucinated facts), (3) ontology alignment (types correct)', '  - Correct errors and select best candidate', 'STEP C: Quality validation', '  - Run annotated FOL through SWI-Prolog to verify syntax', '  - Use backtranslation (FOL→NL via LLM) to check faithfulness', '  - Compute inter-annotator agreement if multiple annotators'], 'output_format': {'id': 'custom_{document_type}_{index}', 'text': 'Original document text (≤3000 chars)', 'gold_fol': 'List of FOL clauses in Prolog syntax, one per line', 'metadata': {'source': 'EDGAR | CommonCrawl | ContractTemplate | Wikipedia', 'source_url': '...', 'document_type': 'legal_clause | news_snippet | contract | bio', 'annotation_method': 'LLM_draft_then_human_verify', 'verified_by': 'annotator_id', 'ontology_grounded': True, 'predicates_used': ['list', 'of', 'predicates']}}}, 'time_budget_allocation': ['Document collection: 1h', 'LLM-assisted drafting (3 candidates each): 2h', 'Human verification and correction: 3h', 'Quality validation: 1h']}}, 'phase_3_validation_and_splitting': {'step_1_schema_validation': {'action': 'Validate all datasets against target JSON schema', 'method': 'Use aii-json skill to validate schema compliance', 'schema_requirements': {'required_fields': ['id', 'text', 'gold_fol', 'metadata'], 'field_types': {'id': 'string (unique)', 'text': 'string (500-3000 chars)', 'gold_fol': 'string (valid Prolog FOL syntax) or list of strings', 'metadata': 'object (arbitrary key-value pairs)'}, 'validation_checks': ['All IDs unique across all datasets', 'All text fields non-empty', 'All gold_fol parses correctly in SWI-Prolog (syntax check)', 'No gold_fol contains hallucinated predicates (check against established vocabulary)']}}, 'step_2_create_splits': {'action': 'Create full/mini/preview splits for each dataset', 'split_specs': {'preview': {'size': '3 rows per dataset', 'purpose': 'Quick inspection of schema and content', 'format': 'JSON with truncated text fields (first 200 chars)'}, 'mini': {'size': '10 rows per dataset (or all if dataset <10 rows)', 'purpose': 'Development and testing', 'format': 'Full JSON with complete text and gold_fol'}, 'full': {'size': 'All rows', 'purpose': 'Actual experiments', 'format': 'Full JSON, one record per line (JSONL) for large datasets'}}, 'cross_dataset_splits': ["Also create combined 'all_benchmarks' dataset merging RuleTaker + CLUTRR + FOLIO", "Create 'benchmarks_plus_custom' combining all sources", 'These combined datasets should have disjoint ID spaces']}, 'step_3_final_validation': {'action': 'Run end-to-end validation on processed datasets', 'checks': ['Load each dataset split successfully', 'Verify gold_fol parses in Prolog (write small test script)', 'Sample 5 examples and manually verify text→FOL faithfulness', 'Check file sizes (<300MB total for all datasets)']}}, 'phase_4_fallback_and_troubleshooting': {'scenario_1_dataset_not_on_hf': {'problem': 'One or more benchmark datasets not available on HuggingFace Hub', 'solution': ['Search paper repositories (arXiv, ACL Anthology) for supplementary data links', "Check authors' GitHub repositories for data releases", 'Download from official source and convert to HuggingFace format using datasets library', 'Example: RuleTaker data available at github.com/allenai/ruletaker-data']}, 'scenario_2_insufficient_custom_data': {'problem': 'Cannot collect 20-30 diverse professional documents in time', 'solution': ['Reduce target to 15 documents (still sufficient for qualitative evaluation)', 'Use synthesized documents: take simple templates and fill with realistic entities', 'Expand to additional sources: GDPR privacy policies (publicly available), terms of service']}, 'scenario_3_gold_fol_creation_too_slow': {'problem': 'Manual annotation of custom dataset takes too long', 'solution': ["Use only LLM-generated FOL (mark as 'draft' quality in metadata)", 'Annotate subset (10 documents) fully, use for qualitative assessment only', "Prioritize: annotate EDGAR documents first (most relevant to hypothesis about 'professional documents')"]}, 'scenario_4_schema_validation_failures': {'problem': "Some datasets don't fit target schema cleanly", 'solution': ['For datasets with multiple choice answers (like RuleTaker), include both FOL translation AND original answer format in metadata', "For datasets without explicit FOL, create 'fol_inspired' field with pseudo-FOL (mark as approximate in metadata)", 'Document all transformations in metadata for reproducibility']}}} is not of type 'string'
  - at `ideal_dataset_criteria`: {'general_requirements': ['Text length: 500-3000 characters per document (matching the ~3000 char constraint in hypothesis)', 'Must contain: natural language text + some form of logical/factual gold standard', 'Format: JSON or convertible to JSON with fields {id, text, gold_fol, metadata}', 'Total size: <300MB when downloaded and processed', 'License: Permissive (MIT, Apache, CC) or research-use allowed'], 'benchmark_specific_criteria': {'RuleTaker': {'description': 'Rule-based reasoning over natural language rule sets', 'required_fields': ['context (rules as NL)', 'question', 'answer', 'proof/explanation'], 'transformation_needed': 'Convert rules+answer to FOL facts and queries', 'expected_hf_id': 'allenai/ruletaker', 'size_estimate': '~80MB (all splits)'}, 'CLUTRR': {'description': 'Inductive reasoning over family relationships', 'required_fields': ['narrative (story text)', 'query (relation to infer)', 'answer', 'supporting_facts'], 'transformation_needed': 'Extract facts as FOL predicates, formulate query as FOL goal', 'expected_hf_id': 'kili/CLUTRR or CLUTRR dataset from official source', 'size_estimate': '~50MB'}, 'FOLIO': {'description': 'First-order logic reasoning with complex natural language', 'required_fields': ['premises (NL)', 'conclusion (NL)', 'label (True/False/Uncertain)', 'fol_parsed (if available)'], 'transformation_needed': 'Use existing FOL parses where available; create gold FOL for premises if not present', 'expected_hf_id': 'yale-nlp/FOLIO', 'size_estimate': '~10MB', 'special_note': 'FOLIO already has some FOL annotations - prioritize this dataset'}}, 'custom_dataset_criteria': {'document_types': ['Legal clauses (contract terms, privacy policies) - source: EDGAR API or public legal corpora', 'News snippets (events with clear entities/relations) - source: CommonCrawl samples or news archives', 'Simple contracts (rental agreements, NDAs) - source: public contract templates'], 'annotation_requirements': {'gold_fol_format': 'Prolog-compatible FOL with predicates like person(X), organization(Y), contract_between(X,Y), located_in(X,Y)', 'annotation_process': 'Expert annotation guidelines + LLM-assisted drafting + human verification', 'quality_target': '≥90% inter-annotator agreement on FOL correctness', 'size': '20-30 documents initially (can expand if time permits)'}, 'ontology_alignment': 'Predicates and constants should be grounded in OpenCyc upper ontology where possible (Person, Organization, Event, etc.)'}} is not of type 'string'
Every required field must be present and every field type must match the schema.

Please use the Write tool to overwrite `.sdk_openhands_agent_struct_out.json` with corrected JSON. Do not invent new fields; match the schema you were given.
</validation-feedback>
```
