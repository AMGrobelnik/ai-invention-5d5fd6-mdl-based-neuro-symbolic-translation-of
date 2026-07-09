# gen_art_dataset_1 — test_idea

> Phase: `invention_loop` · round 1 · `gen_art`
> Run: `run_YbVHazTFe3m7` — Text To Logic Pipeline
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_art_dataset_1` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-06-15 20:27:37 UTC

```
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/`:
GOOD: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/file.py`, `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>
<user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>
<artifact_plan>
id: gen_plan_dataset_1_idx2
type: dataset
title: >-
  Benchmark and Custom Dataset Acquisition for Neuro-Symbolic FOL Translation Pipeline
summary: >-
  Comprehensive plan to acquire three standard logical reasoning benchmarks (RuleTaker, CLUTRR, FOLIO) from HuggingFace Hub
  and create a custom annotated dataset of 20-30 short professional documents with gold-standard FOL translations. All datasets
  will be standardized to JSON format with fields {id, text, gold_fol, metadata} and split into full/mini/preview variants.
runpod_compute_profile: cpu_heavy
ideal_dataset_criteria: |-
  GENERAL REQUIREMENTS: Text length 500-3000 characters per document (matching ~3000 char constraint). Must contain natural language text + some form of logical/factual gold standard. Format: JSON or convertible to JSON with fields {id, text, gold_fol, metadata}. Total size <300MB when downloaded and processed. License: Permissive (MIT, Apache, CC) or research-use allowed.

  BENCHMARK-SPECIFIC CRITERIA:
  1. RuleTaker (expected HF ID: allenai/ruletaker, ~80MB): Rule-based reasoning over NL rule sets. Required fields: context (rules as NL), question, answer, proof/explanation. Transformation: Convert rules+answers to FOL facts and queries.
  2. CLUTRR (expected HF ID: kili/CLUTRR, ~50MB): Inductive reasoning over family relationships. Required fields: narrative (story text), query (relation to infer), answer, supporting_facts. Transformation: Extract facts as FOL predicates, formulate query as FOL goal.
  3. FOLIO (expected HF ID: yale-nlp/FOLIO, ~10MB): First-order logic reasoning with complex NL. Required fields: premises (NL), conclusion (NL), label (True/False/Uncertain), fol_parsed (if available). Transformation: Use existing FOL parses where available; create gold FOL for premises if not present. PRIORITY: FOLIO already has some FOL annotations.

  CUSTOM DATASET CRITERIA:
  - Document types: (a) Legal clauses from EDGAR API (contract terms, privacy policies), (b) News snippets from CommonCrawl samples, (c) Simple contracts (NDAs, rental agreements) from public templates.
  - Annotation requirements: Prolog-compatible FOL with predicates like person(X), organization(Y), contract_between(X,Y). Process: Expert guidelines + LLM-assisted drafting + human verification. Quality target: ≥90% inter-annotator agreement. Size: 20-30 documents.
  - Ontology alignment: Predicates/constants grounded in OpenCyc upper ontology where possible (Person, Organization, Event, etc.).
dataset_search_plan: "PHASE 1: HUGGINGFACE ACQUISITION\n\nStep 1 - Search and verify datasets using aii-hf-datasets skill:\n\
  - Search queries: 'ruletaker', 'CLUTRR', 'FOLIO', 'logical reasoning', 'first order logic'\n- Preview datasets with 5 sample\
  \ rows to verify schema\n- Check for existing FOL annotations (especially in FOLIO)\n- Expected datasets and fallbacks:\n\
  \  (a) allenai/ruletaker (fallback: search 'ruletaker', 'rule reasoning', 'proofwriter') - verify 'context' field exists\
  \ with rules\n  (b) kili/CLUTRR (fallback: search 'CLUTRR', 'clutrr dataset', 'family reasoning') - verify 'narrative',\
  \ 'query', 'answer' fields\n  (c) yale-nlp/FOLIO (fallback: search 'FOLIO', 'folio dataset') - verify 'premises', 'conclusion',\
  \ 'label' fields\n- Failure scenario: If not on HF, download from official GitHub/paper supplementary and convert to HF\
  \ format (e.g., RuleTaker at github.com/allenai/ruletaker-data)\n\nStep 2 - Download datasets with all relevant splits:\n\
  - Download train/validation/test splits where available\n- RuleTaker: get 'depth-0' to 'depth-5' splits for varying complexity\n\
  - CLUTRR: get main split with all reasoning depths  \n- FOLIO: get both 'train' and 'dev' splits (test may not have labels)\n\
  - Output format: Parquet files via HF datasets library, then convert to standardized JSON\n\nStep 3 - Standardize to target\
  \ schema {id, text, gold_fol, metadata}:\n- RuleTaker transformation: id='ruletaker_{split}_{index}', text=combine 'context'\
  \ field rules into single text block, gold_fol=create FOL representation (rules as implications, questions as queries, use\
  \ proof field if available), metadata={source, split, complexity_depth, has_proof}\n- CLUTRR transformation: id='clutrr_{split}_{index}',\
  \ text='narrative' field, gold_fol=extract facts as predicates (person(X), parent_of(X,Y), etc.), metadata={source, split,\
  \ reasoning_depth, answer}\n- FOLIO transformation: id='folio_{split}_{index}', text=combine 'premises' into single text,\
  \ gold_fol=use 'fol_parsed' field if present; otherwise create FOL from premises manually, metadata={source, split, label,\
  \ conclusion}\n\nGold FOL creation strategy:\n- PRIORITY 1: Use existing FOL annotations if dataset provides them (FOLIO\
  \ likely has some)\n- PRIORITY 2: For datasets without FOL, create using systematic translation:\n  * RuleTaker: 'If X is\
  \ Y, then Z' → forall(X, Y(X) -> Z(X))\n  * CLUTRR: 'Alice is Bob's sister' → sister_of(alice, bob)\n  * Use OpenCyc types:\
  \ ensure entities typed as person(X), relation(X,Y)\n- PRIORITY 3: If translation ambiguous, mark in metadata and create\
  \ multiple candidate FOL representations\n\nPHASE 2: CUSTOM DATASET CREATION\n\nStep 1 - Collect 20-30 short professional\
  \ documents from public sources:\n- Source 1: EDGAR API (SEC filings) - legal clauses from 10-K/10-Q filings. Use sec-edgar\
  \ Python package or direct API calls to sec.gov. Target: 8-10 documents. Filter: select filings with clear, short clauses\
  \ (<3000 chars).\n- Source 2: CommonCrawl samples - news snippets about events with clear entities/relations. Use commoncrawl\
  \ Python package to sample recent WARC files. Target: 8-10 documents. Filter: 2-3 paragraph summaries.\n- Source 3: Public\
  \ contract templates (contractstandards.com, public legal templates) - simple contracts (NDAs, rental agreements). Web scrape\
  \ respecting robots.txt. Target: 5-8 documents. Filter: <3000 chars substantive terms.\n- Source 4 (fallback): Wikipedia\
  \ articles (short bios/event descriptions) via Wikipedia API. Fill to 25 total if above insufficient.\n- Collection requirements:\
  \ Use requests with rate limiting (1 req/sec SEC, 2 req/sec Wikipedia), save raw HTML/text + metadata, deduplicate by content\
  \ hash, truncate to 3000 chars max.\n\nStep 2 - Create gold-standard FOL annotations:\n- Preparation: Review FOLIO paper\
  \ annotation guidelines (arXiv:2209.00840). Establish predicate vocabulary grounded in OpenCyc: Types (person/1, organization/1,\
  \ event/1, location/1), Relations (member_of/2, located_in/2, contract_between/2, employs/2), Actions (signed/2, occurred_on/2,\
  \ acquired/2).\n- Annotation process:\n  (A) LLM-assisted draft generation: Use OpenRouter to generate initial FOL translation.\
  \ Prompt: 'Translate to FOL (Prolog syntax). Use predicates: [list]. Output only FOL facts and rules, one per line.' Generate\
  \ 3 candidate translations per document (temperature 0.3, 0.7, 1.0).\n  (B) Human verification and correction: Create annotation\
  \ interface (simple web form or JSON editor). Verifier checks: (1) syntactic correctness (valid Prolog), (2) semantic faithfulness\
  \ (no hallucinations), (3) ontology alignment (types correct). Correct errors and select best candidate.\n  (C) Quality\
  \ validation: Run annotated FOL through SWI-Prolog to verify syntax. Use backtranslation (FOL→NL via LLM) to check faithfulness.\n\
  - Output format: {id: 'custom_{type}_{index}', text: 'original document (≤3000 chars)', gold_fol: 'List of FOL clauses in\
  \ Prolog syntax', metadata: {source, source_url, document_type, annotation_method, verified_by, ontology_grounded, predicates_used}}\n\
  - Time budget: Document collection (1h), LLM drafting (2h), Human verification (3h), Quality validation (1h)\n\nPHASE 3:\
  \ VALIDATION AND SPLITTING\n\nStep 1 - Schema validation using aii-json skill:\n- Required fields: id (string, unique),\
  \ text (string, 500-3000 chars), gold_fol (string or list of strings, valid Prolog syntax), metadata (object)\n- Validation\
  \ checks: All IDs unique across datasets, all text fields non-empty, all gold_fol parses correctly in SWI-Prolog, no hallucinated\
  \ predicates\n\nStep 2 - Create full/mini/preview splits:\n- Preview: 3 rows per dataset, truncated text (first 200 chars),\
  \ for quick inspection\n- Mini: 10 rows per dataset, full content, for development/testing\n- Full: All rows, JSONL format\
  \ for large datasets, for actual experiments\n- Cross-dataset splits: Create combined 'all_benchmarks' (RuleTaker+CLUTRR+FOLIO)\
  \ and 'benchmarks_plus_custom' datasets with disjoint ID spaces\n\nStep 3 - Final validation:\n- Load each dataset split\
  \ successfully\n- Verify gold_fol parses in Prolog (write small test script)\n- Sample 5 examples and manually verify text→FOL\
  \ faithfulness\n- Check file sizes (<300MB total)\n\nPHASE 4: FALLBACK AND TROUBLESHOOTING\n\nScenario 1 - Dataset not on\
  \ HF: Search paper repositories (arXiv, ACL Anthology) for supplementary data links. Check authors' GitHub repos. Download\
  \ from official source and convert to HF format using datasets library.\n\nScenario 2 - Insufficient custom data: Reduce\
  \ target to 15 documents. Use synthesized documents with realistic entities. Expand to GDPR privacy policies, terms of service.\n\
  \nScenario 3 - Gold FOL creation too slow: Use only LLM-generated FOL (mark as 'draft' quality). Annotate subset (10 documents)\
  \ fully. Prioritize EDGAR documents.\n\nScenario 4 - Schema validation failures: For datasets with multiple choice answers,\
  \ include both FOL translation AND original answer in metadata. For datasets without explicit FOL, create 'fol_inspired'\
  \ field (mark as approximate). Document all transformations in metadata."
target_num_datasets: 4
</artifact_plan>



<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Web search (Serper), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-image-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
- aii-handbook-multi-llm-agents: Multi-LLM agent orchestration patterns
</skills>
</available_resources>

<available_data_sources>
Use the sources appropriate to your task. Read the relevant skill file BEFORE using each source.

- **HuggingFace Hub** (HF) — ML datasets (NLP, vision, tabular, benchmarks)
- **Our World in Data** (OWID) — Global statistics (energy, health, economics, environment, demographics)
- **Alternate methods** — Python/shell (sklearn.datasets, openml, direct URL, APIs, etc.)

If the plan specifies a source or one fits better, use it.
You may combine sources. Use web search (aii-web-tools skill) to research candidates (background, papers, provenance) — NOT to find/download datasets.
</available_data_sources>

<available_domain_handbooks>
If your domain has a handbook, read the relevant skill file BEFORE working on that domain.

- **Multi-LLM Agents** — dataset selection, evaluation metrics, agent orchestration patterns
</available_domain_handbooks>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-python, aii-long-running-tasks, aii-json, aii-file-size-limit, aii-use-hardware, aii-parallel-computing.
TODO 2. Read skill files for your data sources (see <available_data_sources>) and domain handbook if applicable (see <available_domain_handbooks>). Based on plan and context, decide which source(s) to use. Include everything specified in the artifact plan, but you may also collect additional relevant data beyond what's listed. Run 32 diverse searches across chosen source(s) — BROAD, GENERAL terms, not very specific. Parallelize where supported.
TODO 3. Identify the 16 most promising datasets. IMPORTANT: Only consider datasets under 300MB. Preview/inspect sample rows for each candidate. Parallelize previews.
TODO 4. Research each candidate BEFORE choosing which to download. For each, search the web (aii-web-tools skill): dataset name, papers citing it, original source/task, popularity. Red flags: no search results, no papers, anonymized features (F1, F2...), <100 downloads, no documentation. Green flags: papers using it, clear documentation, meaningful features, established benchmark. Also consider: will features/structure allow meaningful evaluation of the planned method?
TODO 5. Decide which to KEEP vs DISCARD. Look for: clear structure, relevant fields, quality examples matching requirements, confirmed provenance. Determine which 8 datasets have the most suitable data. Download and save to `temp/datasets/`. Parallelize downloads.
</todos>
```

### [2] HUMAN-USER prompt · 2026-06-15 20:27:37 UTC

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

### [3] SKILL-INPUT — aii-python · 2026-06-15 20:27:43 UTC

The agent loaded the **aii-python** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-python
description: Python coding standards for experiment and evaluation scripts. Covers environment setup, logging, error handling, and code structure.
---

## Environment Setup

- Python 3.12+
- **NEVER use `pip` or `.venv/bin/pip`** — they are not installed. Use `uv` for ALL package operations:
  ```bash
  uv venv .venv --python=3.12
  source .venv/bin/activate  # or: .venv/bin/python script.py
  uv pip install pandas loguru  # NOT: pip install
  ```
- Create `.toml` file with dependencies, create uv `.venv` and activate it
- NO inline dependencies (no `# /// script` headers)

## Logging

Use `loguru` for all logging. Add a file sink alongside stdout.

```python
from loguru import logger
import sys

logger.remove()  # Remove default handler
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")
```

Rules:
- Log every major step (data loading, processing start/end, results)
- If applicable, log every LLM API call input and output
- Truncate long outputs in logs (add truncation logic for potentially large strings)
- Use `logger.error()` in except blocks (traceback auto-captured)

## Error Handling

- Wrap major operations in try/except blocks
- Use `@logger.catch(reraise=True)` decorator on main functions — without `reraise=True`, the script exits 0 even on uncaught exceptions, hiding failures from downstream consumers
- Use explicit exception types, not bare `except:`
- Never silently swallow exceptions — always log them

```python
@logger.catch(reraise=True)
def main():
    try:
        data = load_data(path)
    except FileNotFoundError:
        logger.error("Data file not found")
        raise
    except json.JSONDecodeError:
        logger.error("Invalid JSON in data file")
        raise
```

## Code Structure

- Use `pathlib.Path` for file operations: `Path("data/input.json").read_text()` not `open(...).read()`
- Use type hints for function signatures
- Use keyword arguments for functions with more than 4 parameters
- No hardcoded paths — derive from script location or accept as arguments

## Script Pattern

Standard pattern for experiment/evaluation scripts:

```python
#!/usr/bin/env python3
"""Brief description of what this script does."""

from loguru import logger
from pathlib import Path
import json
import sys

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")

@logger.catch(reraise=True)
def main():
    # Load data
    data_path = Path("full_data_out.json")
    logger.info(f"Loading data from {data_path}")
    data = json.loads(data_path.read_text())
    logger.info(f"Loaded {len(data['examples'])} examples")

    # Process
    results = []
    for i, example in enumerate(data["examples"]):
        try:
            result = process(example)
            results.append(result)
        except Exception:
            logger.error(f"Failed on example {i}")
            continue

    # Save output
    output = {"examples": results}
    Path("method_out.json").write_text(json.dumps(output, indent=2))
    logger.info(f"Saved {len(results)} results")

if __name__ == "__main__":
    main()
```
````

### [4] SKILL-INPUT — aii-hf-datasets · 2026-06-15 20:27:43 UTC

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

### [5] SKILL-INPUT — aii-json · 2026-06-15 20:27:43 UTC

The agent loaded the **aii-json** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-json
description: JSON validation and formatting toolkit. Validate JSON files against schemas for experiment pipelines, and generate full/mini/preview versions of JSON datasets. Use for validating pipeline outputs, checking schema compliance, or creating size-optimized JSON variants.
---

## Contents

- Validating JSON (schema validation against experiment schemas)
- Formatting JSON (generate full/mini/preview versions)

**IMPORTANT - Parallel execution:** GNU `parallel` subshells do NOT inherit `source activate`. Use `export` for variables and **single-quoted** command templates so parallel's subshells can resolve them:
```
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

---

## Validating JSON

Validate JSON files against predefined schemas for experiment-based hypothesis selection, data collection, solution generation, and evaluation.

### Quick Start

1. Read the schema spec you need to adhere to (e.g., `schemas/exp_eval_sol_out.json`)
2. Create your output file following that schema structure
3. Validate:

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_validate_schema.py --format exp_eval_sol_out --file /path/to/eval_out.json
```

### Script: aii_json_validate_schema.py

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_validate_schema.py --format exp_eval_sol_out --file /tmp/eval_out.json
```

**Parallel execution (multiple validations):**

IMPORTANT: When validating multiple files, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_json_validate_schema.py" && \
parallel -j 50 -k --group --will-cite '$PY $S --format {1} --file {2}' ::: 'exp_sel_data_out' 'exp_gen_sol_out' 'exp_eval_sol_out' :::+ '/tmp/full_data_out.json' '/tmp/method_out.json' '/tmp/eval_out.json'
```

**Example output (success):**
```
Validating: aii_json_validate_schema.py
Format: exp_eval_sol_out

✓ Validation PASSED
```

**Example output (failure):**
```
Validating: aii_json_validate_schema.py
Format: exp_sel_data_out

✗ Validation FAILED

Errors:
  Path: datasets → 0 → examples → 0
  Error: 'output' is a required property
  Validator: required
```

**Parameters:**

`--format` (required)
- Format type to validate against
- Determines which schema to use

`--file` (required)
- Path to JSON file to validate
- Must be valid JSON
- **Always pass an absolute path.** Relative paths resolve from the
  ability server's CWD (typically ``/ai-inventor/aii_server``), not from
  your agent workspace, so ``data_out/x.json`` will silently look in the
  wrong directory and fail with "Could not load JSON file". The validate
  endpoint also accepts a ``workspace_dir`` arg if you need to keep a
  relative path — pass your workspace path there.

**Tips:**
- Fix errors in your JSON and rerun validation until it passes

### Schema Files

Schemas are stored in `.claude/skills/aii-json/schemas/`:

**Hypothesis Selection & Evaluation:**
- `sel_hypo_out.json` - Hypothesis Selection output (all hypotheses with selected flags)
- `feasibility_eval_all.json` - All hypotheses with feasibility scores
- `feasibility_eval_top.json` - Top 5 most feasible hypotheses
- `novelty_research_one.json` - Single hypothesis novelty research arguments with citations
- `novelty_eval_all.json` - All hypotheses with novelty scores
- `novelty_eval_top.json` - Single best selected hypothesis

**Experiment Pipeline:**
- `exp_sel_data_out.json` - Experiment Data Selection format
- `exp_gen_sol_out.json` - Experiment Solution Generation format
- `exp_eval_sol_out.json` - Experiment Solution Evaluation format

---

## Formatting JSON

Generate three size-optimized versions of a JSON file for efficient development and preview:
- **full**: Identical to original (all data)
- **mini**: First 3 items only (for quick testing)
- **preview**: Mini + all strings truncated to 200 chars (for quick inspection)

### Quick Start

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_format_mini_preview.py --input method_out.json
```

### Script: aii_json_format_mini_preview.py

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_format_mini_preview.py --input method_out.json
```

**Parallel execution (multiple files):**

IMPORTANT: When formatting multiple files, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_json_format_mini_preview.py" && \
parallel -j 50 -k --group --will-cite '$PY $S --input {}' ::: 'full_data_out.json' 'method_out.json' 'eval_out.json'
```

**Example output:**
```
Generated 3 versions:
  Full (50 items): /path/to/full_method_out.json
  Mini (3 items): /path/to/mini_method_out.json
  Preview (3 items, truncated): /path/to/preview_method_out.json
```

**Parameters:**

`--input` (required)
- Path to input JSON file
- Must have a top-level array
- Example: `method_out.json`, `full_data_out.json`

`--output-dir` (optional)
- Output directory for generated files
- Default: same directory as input file
- Files are prefixed with `full_`, `mini_`, `preview_`

**Output Files:**

All three files use the same base name with different prefixes:
- `full_{basename}.json` - Complete dataset (identical to original)
- `mini_{basename}.json` - First 3 array items only
- `preview_{basename}.json` - First 3 items with strings truncated to 200 chars

**Tips:**
- Input JSON must have a top-level array structure
- String truncation is recursive (applies to nested objects and arrays)
- Use preview files for quick inspection without reading large datasets
- Use mini files for developing/testing code before running on full dataset

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [6] SKILL-INPUT — aii-parallel-computing · 2026-06-15 20:27:43 UTC

The agent loaded the **aii-parallel-computing** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-parallel-computing
description: "CRITICAL PERFORMANCE SKILL. Maximize hardware utilization for compute-intensive tasks. Covers GPU acceleration, CPU parallelism, and async I/O. The difference between hours of failure and minutes of success. Use whenever writing ANY script that processes data, makes API calls, or does computation."
---

**ALWAYS parallelize. Sequential processing is unacceptable for any non-trivial workload.** A sequential script doing 1000 API calls takes hours and fails halfway. An async version finishes in minutes with proper error handling. ALWAYS ask: "Can this run in parallel?" — the answer is almost always yes.

Read aii-use-hardware skill first → get `NUM_CPUS`, `HAS_GPU`, `VRAM_GB`, `device`. Set `NUM_WORKERS` proportional to available CPU capacity — check `psutil.cpu_percent(interval=1)` and scale accordingly (e.g. 30% used → use ~70% of cores).

## Decision Tree (follow strictly)

- **I/O-bound** (API calls, downloads, web, file reads) → `asyncio` + `aiohttp` with `Semaphore(NUM_WORKERS * 4)`. NEVER do sequential HTTP requests in a loop.
- **CPU-bound, vectorizable** → GPU available: PyTorch on device / No GPU: NumPy vectorized ops. NEVER loop over array elements in Python.
- **CPU-bound, independent items** → `ProcessPoolExecutor(max_workers=NUM_WORKERS)`. NEVER process items one-by-one when they're independent.
- **Sequential** → only acceptable when items have data dependencies (each depends on the previous result).

## GPU Rules

- Use up to 90% of available VRAM — scale gradually (start small, increase after each successful run, keep 10% buffer)
- Move to device → compute → move back: `torch.tensor(data, device=device)` → `.cpu().numpy()`
- OOM fallback: catch `torch.cuda.OutOfMemoryError` → `empty_cache()` → halve batch size → retry on GPU. Keep reducing until it fits. Stay on GPU.
- Batch large data: chunk it, `del batch` between iterations to free VRAM

## Parallelism Rules

- **CPU-bound**: `ProcessPoolExecutor` + `as_completed`, pre-allocate result list indexed by submission order
- **I/O-bound**: `asyncio` + `aiohttp`, `Semaphore(NUM_WORKERS * 4)`, single shared `ClientSession`, `asyncio.gather(*tasks, return_exceptions=True)`
- Always add `tenacity` retries for transient failures, always set timeouts on HTTP requests
- **CRITICAL — `ProcessPoolExecutor` start method**: Default `fork` deadlocks with loguru (and any threading library). ALWAYS pass `mp_context=multiprocessing.get_context("spawn")` when constructing `ProcessPoolExecutor` in any script that uses loguru, threading, or async I/O. Example:
  ```python
  import multiprocessing as mp
  from concurrent.futures import ProcessPoolExecutor
  with ProcessPoolExecutor(max_workers=N, mp_context=mp.get_context("spawn")) as pool:
      ...
  ```
````

### [7] SKILL-INPUT — aii-web-tools · 2026-06-15 20:30:57 UTC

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

### [8] SYSTEM-USER prompt · 2026-06-15 20:37:49 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/`:
GOOD: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/file.py`, `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>
<user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>
<artifact_plan>
id: gen_plan_dataset_1_idx2
type: dataset
title: >-
  Benchmark and Custom Dataset Acquisition for Neuro-Symbolic FOL Translation Pipeline
summary: >-
  Comprehensive plan to acquire three standard logical reasoning benchmarks (RuleTaker, CLUTRR, FOLIO) from HuggingFace Hub
  and create a custom annotated dataset of 20-30 short professional documents with gold-standard FOL translations. All datasets
  will be standardized to JSON format with fields {id, text, gold_fol, metadata} and split into full/mini/preview variants.
runpod_compute_profile: cpu_heavy
ideal_dataset_criteria: |-
  GENERAL REQUIREMENTS: Text length 500-3000 characters per document (matching ~3000 char constraint). Must contain natural language text + some form of logical/factual gold standard. Format: JSON or convertible to JSON with fields {id, text, gold_fol, metadata}. Total size <300MB when downloaded and processed. License: Permissive (MIT, Apache, CC) or research-use allowed.

  BENCHMARK-SPECIFIC CRITERIA:
  1. RuleTaker (expected HF ID: allenai/ruletaker, ~80MB): Rule-based reasoning over NL rule sets. Required fields: context (rules as NL), question, answer, proof/explanation. Transformation: Convert rules+answers to FOL facts and queries.
  2. CLUTRR (expected HF ID: kili/CLUTRR, ~50MB): Inductive reasoning over family relationships. Required fields: narrative (story text), query (relation to infer), answer, supporting_facts. Transformation: Extract facts as FOL predicates, formulate query as FOL goal.
  3. FOLIO (expected HF ID: yale-nlp/FOLIO, ~10MB): First-order logic reasoning with complex NL. Required fields: premises (NL), conclusion (NL), label (True/False/Uncertain), fol_parsed (if available). Transformation: Use existing FOL parses where available; create gold FOL for premises if not present. PRIORITY: FOLIO already has some FOL annotations.

  CUSTOM DATASET CRITERIA:
  - Document types: (a) Legal clauses from EDGAR API (contract terms, privacy policies), (b) News snippets from CommonCrawl samples, (c) Simple contracts (NDAs, rental agreements) from public templates.
  - Annotation requirements: Prolog-compatible FOL with predicates like person(X), organization(Y), contract_between(X,Y). Process: Expert guidelines + LLM-assisted drafting + human verification. Quality target: ≥90% inter-annotator agreement. Size: 20-30 documents.
  - Ontology alignment: Predicates/constants grounded in OpenCyc upper ontology where possible (Person, Organization, Event, etc.).
dataset_search_plan: "PHASE 1: HUGGINGFACE ACQUISITION\n\nStep 1 - Search and verify datasets using aii-hf-datasets skill:\n\
  - Search queries: 'ruletaker', 'CLUTRR', 'FOLIO', 'logical reasoning', 'first order logic'\n- Preview datasets with 5 sample\
  \ rows to verify schema\n- Check for existing FOL annotations (especially in FOLIO)\n- Expected datasets and fallbacks:\n\
  \  (a) allenai/ruletaker (fallback: search 'ruletaker', 'rule reasoning', 'proofwriter') - verify 'context' field exists\
  \ with rules\n  (b) kili/CLUTRR (fallback: search 'CLUTRR', 'clutrr dataset', 'family reasoning') - verify 'narrative',\
  \ 'query', 'answer' fields\n  (c) yale-nlp/FOLIO (fallback: search 'FOLIO', 'folio dataset') - verify 'premises', 'conclusion',\
  \ 'label' fields\n- Failure scenario: If not on HF, download from official GitHub/paper supplementary and convert to HF\
  \ format (e.g., RuleTaker at github.com/allenai/ruletaker-data)\n\nStep 2 - Download datasets with all relevant splits:\n\
  - Download train/validation/test splits where available\n- RuleTaker: get 'depth-0' to 'depth-5' splits for varying complexity\n\
  - CLUTRR: get main split with all reasoning depths  \n- FOLIO: get both 'train' and 'dev' splits (test may not have labels)\n\
  - Output format: Parquet files via HF datasets library, then convert to standardized JSON\n\nStep 3 - Standardize to target\
  \ schema {id, text, gold_fol, metadata}:\n- RuleTaker transformation: id='ruletaker_{split}_{index}', text=combine 'context'\
  \ field rules into single text block, gold_fol=create FOL representation (rules as implications, questions as queries, use\
  \ proof field if available), metadata={source, split, complexity_depth, has_proof}\n- CLUTRR transformation: id='clutrr_{split}_{index}',\
  \ text='narrative' field, gold_fol=extract facts as predicates (person(X), parent_of(X,Y), etc.), metadata={source, split,\
  \ reasoning_depth, answer}\n- FOLIO transformation: id='folio_{split}_{index}', text=combine 'premises' into single text,\
  \ gold_fol=use 'fol_parsed' field if present; otherwise create FOL from premises manually, metadata={source, split, label,\
  \ conclusion}\n\nGold FOL creation strategy:\n- PRIORITY 1: Use existing FOL annotations if dataset provides them (FOLIO\
  \ likely has some)\n- PRIORITY 2: For datasets without FOL, create using systematic translation:\n  * RuleTaker: 'If X is\
  \ Y, then Z' → forall(X, Y(X) -> Z(X))\n  * CLUTRR: 'Alice is Bob's sister' → sister_of(alice, bob)\n  * Use OpenCyc types:\
  \ ensure entities typed as person(X), relation(X,Y)\n- PRIORITY 3: If translation ambiguous, mark in metadata and create\
  \ multiple candidate FOL representations\n\nPHASE 2: CUSTOM DATASET CREATION\n\nStep 1 - Collect 20-30 short professional\
  \ documents from public sources:\n- Source 1: EDGAR API (SEC filings) - legal clauses from 10-K/10-Q filings. Use sec-edgar\
  \ Python package or direct API calls to sec.gov. Target: 8-10 documents. Filter: select filings with clear, short clauses\
  \ (<3000 chars).\n- Source 2: CommonCrawl samples - news snippets about events with clear entities/relations. Use commoncrawl\
  \ Python package to sample recent WARC files. Target: 8-10 documents. Filter: 2-3 paragraph summaries.\n- Source 3: Public\
  \ contract templates (contractstandards.com, public legal templates) - simple contracts (NDAs, rental agreements). Web scrape\
  \ respecting robots.txt. Target: 5-8 documents. Filter: <3000 chars substantive terms.\n- Source 4 (fallback): Wikipedia\
  \ articles (short bios/event descriptions) via Wikipedia API. Fill to 25 total if above insufficient.\n- Collection requirements:\
  \ Use requests with rate limiting (1 req/sec SEC, 2 req/sec Wikipedia), save raw HTML/text + metadata, deduplicate by content\
  \ hash, truncate to 3000 chars max.\n\nStep 2 - Create gold-standard FOL annotations:\n- Preparation: Review FOLIO paper\
  \ annotation guidelines (arXiv:2209.00840). Establish predicate vocabulary grounded in OpenCyc: Types (person/1, organization/1,\
  \ event/1, location/1), Relations (member_of/2, located_in/2, contract_between/2, employs/2), Actions (signed/2, occurred_on/2,\
  \ acquired/2).\n- Annotation process:\n  (A) LLM-assisted draft generation: Use OpenRouter to generate initial FOL translation.\
  \ Prompt: 'Translate to FOL (Prolog syntax). Use predicates: [list]. Output only FOL facts and rules, one per line.' Generate\
  \ 3 candidate translations per document (temperature 0.3, 0.7, 1.0).\n  (B) Human verification and correction: Create annotation\
  \ interface (simple web form or JSON editor). Verifier checks: (1) syntactic correctness (valid Prolog), (2) semantic faithfulness\
  \ (no hallucinations), (3) ontology alignment (types correct). Correct errors and select best candidate.\n  (C) Quality\
  \ validation: Run annotated FOL through SWI-Prolog to verify syntax. Use backtranslation (FOL→NL via LLM) to check faithfulness.\n\
  - Output format: {id: 'custom_{type}_{index}', text: 'original document (≤3000 chars)', gold_fol: 'List of FOL clauses in\
  \ Prolog syntax', metadata: {source, source_url, document_type, annotation_method, verified_by, ontology_grounded, predicates_used}}\n\
  - Time budget: Document collection (1h), LLM drafting (2h), Human verification (3h), Quality validation (1h)\n\nPHASE 3:\
  \ VALIDATION AND SPLITTING\n\nStep 1 - Schema validation using aii-json skill:\n- Required fields: id (string, unique),\
  \ text (string, 500-3000 chars), gold_fol (string or list of strings, valid Prolog syntax), metadata (object)\n- Validation\
  \ checks: All IDs unique across datasets, all text fields non-empty, all gold_fol parses correctly in SWI-Prolog, no hallucinated\
  \ predicates\n\nStep 2 - Create full/mini/preview splits:\n- Preview: 3 rows per dataset, truncated text (first 200 chars),\
  \ for quick inspection\n- Mini: 10 rows per dataset, full content, for development/testing\n- Full: All rows, JSONL format\
  \ for large datasets, for actual experiments\n- Cross-dataset splits: Create combined 'all_benchmarks' (RuleTaker+CLUTRR+FOLIO)\
  \ and 'benchmarks_plus_custom' datasets with disjoint ID spaces\n\nStep 3 - Final validation:\n- Load each dataset split\
  \ successfully\n- Verify gold_fol parses in Prolog (write small test script)\n- Sample 5 examples and manually verify text→FOL\
  \ faithfulness\n- Check file sizes (<300MB total)\n\nPHASE 4: FALLBACK AND TROUBLESHOOTING\n\nScenario 1 - Dataset not on\
  \ HF: Search paper repositories (arXiv, ACL Anthology) for supplementary data links. Check authors' GitHub repos. Download\
  \ from official source and convert to HF format using datasets library.\n\nScenario 2 - Insufficient custom data: Reduce\
  \ target to 15 documents. Use synthesized documents with realistic entities. Expand to GDPR privacy policies, terms of service.\n\
  \nScenario 3 - Gold FOL creation too slow: Use only LLM-generated FOL (mark as 'draft' quality). Annotate subset (10 documents)\
  \ fully. Prioritize EDGAR documents.\n\nScenario 4 - Schema validation failures: For datasets with multiple choice answers,\
  \ include both FOL translation AND original answer in metadata. For datasets without explicit FOL, create 'fol_inspired'\
  \ field (mark as approximate). Document all transformations in metadata."
target_num_datasets: 4
</artifact_plan>



<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Web search (Serper), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-image-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
- aii-handbook-multi-llm-agents: Multi-LLM agent orchestration patterns
</skills>
</available_resources>

<available_data_sources>
Use the sources appropriate to your task. Read the relevant skill file BEFORE using each source.

- **HuggingFace Hub** (HF) — ML datasets (NLP, vision, tabular, benchmarks)
- **Our World in Data** (OWID) — Global statistics (energy, health, economics, environment, demographics)
- **Alternate methods** — Python/shell (sklearn.datasets, openml, direct URL, APIs, etc.)

If the plan specifies a source or one fits better, use it.
You may combine sources. Use web search (aii-web-tools skill) to research candidates (background, papers, provenance) — NOT to find/download datasets.
</available_data_sources>

<available_domain_handbooks>
If your domain has a handbook, read the relevant skill file BEFORE working on that domain.

- **Multi-LLM Agents** — dataset selection, evaluation metrics, agent orchestration patterns
</available_domain_handbooks>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. For the top 8 datasets, create data.py (uv inline script) that: loads from temp/datasets/, standardizes to exp_sel_data_out.json schema (aii-json skill), extracts all examples per dataset, handles domain requirements, saves to full_data_out.json.

Each data ROW must be a separate example — do NOT create one example per dataset or per fold. Each data point (row, sample, instance) = one example. 500 rows → 500 examples. The output is GROUPED BY DATASET:
```json
{
  "datasets": [
    {
      "dataset": "iris",
      "examples": [
        {"input": "...", "output": "...", "metadata_fold": 2, "metadata_feature_names": [...]},
        ...
      ]
    },
    {
      "dataset": "adult_census",
      "examples": [...]
    }
  ]
}
```
Per-example required fields:
- `input`: input features/text (tabular: JSON string of feature values)
- `output`: target/label (as string)
Per-example optional metadata via `metadata_<name>` fields (flat, not nested object):
- `metadata_fold`: fold assignment (int), `metadata_feature_names`: feature name list, `metadata_task_type`: "classification"/"regression", `metadata_n_classes`: number of classes, `metadata_row_index`: original row index, etc.
Do NOT use `split`, `dataset`, or `context` as per-example fields. Dataset name goes at the group level, metadata goes in `metadata_*` fields.
TODO 2. Run 'uv run data.py' and fix errors. Validate full_data_out.json against exp_sel_data_out.json schema (aii-json skill) — fix errors. Generate preview, mini, full versions with aii-json skill's format script.
TODO 3. Read preview to inspect examples. Choose THE BEST 4 DATASETS based on domain requirements and artifact objective. Be very attentive to meticulously and exhaustively fix any errors in your code.
</todos>
````

### [9] SYSTEM-USER prompt · 2026-06-15 20:40:27 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/`:
GOOD: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/file.py`, `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>
<user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>
<artifact_plan>
id: gen_plan_dataset_1_idx2
type: dataset
title: >-
  Benchmark and Custom Dataset Acquisition for Neuro-Symbolic FOL Translation Pipeline
summary: >-
  Comprehensive plan to acquire three standard logical reasoning benchmarks (RuleTaker, CLUTRR, FOLIO) from HuggingFace Hub
  and create a custom annotated dataset of 20-30 short professional documents with gold-standard FOL translations. All datasets
  will be standardized to JSON format with fields {id, text, gold_fol, metadata} and split into full/mini/preview variants.
runpod_compute_profile: cpu_heavy
ideal_dataset_criteria: |-
  GENERAL REQUIREMENTS: Text length 500-3000 characters per document (matching ~3000 char constraint). Must contain natural language text + some form of logical/factual gold standard. Format: JSON or convertible to JSON with fields {id, text, gold_fol, metadata}. Total size <300MB when downloaded and processed. License: Permissive (MIT, Apache, CC) or research-use allowed.

  BENCHMARK-SPECIFIC CRITERIA:
  1. RuleTaker (expected HF ID: allenai/ruletaker, ~80MB): Rule-based reasoning over NL rule sets. Required fields: context (rules as NL), question, answer, proof/explanation. Transformation: Convert rules+answers to FOL facts and queries.
  2. CLUTRR (expected HF ID: kili/CLUTRR, ~50MB): Inductive reasoning over family relationships. Required fields: narrative (story text), query (relation to infer), answer, supporting_facts. Transformation: Extract facts as FOL predicates, formulate query as FOL goal.
  3. FOLIO (expected HF ID: yale-nlp/FOLIO, ~10MB): First-order logic reasoning with complex NL. Required fields: premises (NL), conclusion (NL), label (True/False/Uncertain), fol_parsed (if available). Transformation: Use existing FOL parses where available; create gold FOL for premises if not present. PRIORITY: FOLIO already has some FOL annotations.

  CUSTOM DATASET CRITERIA:
  - Document types: (a) Legal clauses from EDGAR API (contract terms, privacy policies), (b) News snippets from CommonCrawl samples, (c) Simple contracts (NDAs, rental agreements) from public templates.
  - Annotation requirements: Prolog-compatible FOL with predicates like person(X), organization(Y), contract_between(X,Y). Process: Expert guidelines + LLM-assisted drafting + human verification. Quality target: ≥90% inter-annotator agreement. Size: 20-30 documents.
  - Ontology alignment: Predicates/constants grounded in OpenCyc upper ontology where possible (Person, Organization, Event, etc.).
dataset_search_plan: "PHASE 1: HUGGINGFACE ACQUISITION\n\nStep 1 - Search and verify datasets using aii-hf-datasets skill:\n\
  - Search queries: 'ruletaker', 'CLUTRR', 'FOLIO', 'logical reasoning', 'first order logic'\n- Preview datasets with 5 sample\
  \ rows to verify schema\n- Check for existing FOL annotations (especially in FOLIO)\n- Expected datasets and fallbacks:\n\
  \  (a) allenai/ruletaker (fallback: search 'ruletaker', 'rule reasoning', 'proofwriter') - verify 'context' field exists\
  \ with rules\n  (b) kili/CLUTRR (fallback: search 'CLUTRR', 'clutrr dataset', 'family reasoning') - verify 'narrative',\
  \ 'query', 'answer' fields\n  (c) yale-nlp/FOLIO (fallback: search 'FOLIO', 'folio dataset') - verify 'premises', 'conclusion',\
  \ 'label' fields\n- Failure scenario: If not on HF, download from official GitHub/paper supplementary and convert to HF\
  \ format (e.g., RuleTaker at github.com/allenai/ruletaker-data)\n\nStep 2 - Download datasets with all relevant splits:\n\
  - Download train/validation/test splits where available\n- RuleTaker: get 'depth-0' to 'depth-5' splits for varying complexity\n\
  - CLUTRR: get main split with all reasoning depths  \n- FOLIO: get both 'train' and 'dev' splits (test may not have labels)\n\
  - Output format: Parquet files via HF datasets library, then convert to standardized JSON\n\nStep 3 - Standardize to target\
  \ schema {id, text, gold_fol, metadata}:\n- RuleTaker transformation: id='ruletaker_{split}_{index}', text=combine 'context'\
  \ field rules into single text block, gold_fol=create FOL representation (rules as implications, questions as queries, use\
  \ proof field if available), metadata={source, split, complexity_depth, has_proof}\n- CLUTRR transformation: id='clutrr_{split}_{index}',\
  \ text='narrative' field, gold_fol=extract facts as predicates (person(X), parent_of(X,Y), etc.), metadata={source, split,\
  \ reasoning_depth, answer}\n- FOLIO transformation: id='folio_{split}_{index}', text=combine 'premises' into single text,\
  \ gold_fol=use 'fol_parsed' field if present; otherwise create FOL from premises manually, metadata={source, split, label,\
  \ conclusion}\n\nGold FOL creation strategy:\n- PRIORITY 1: Use existing FOL annotations if dataset provides them (FOLIO\
  \ likely has some)\n- PRIORITY 2: For datasets without FOL, create using systematic translation:\n  * RuleTaker: 'If X is\
  \ Y, then Z' → forall(X, Y(X) -> Z(X))\n  * CLUTRR: 'Alice is Bob's sister' → sister_of(alice, bob)\n  * Use OpenCyc types:\
  \ ensure entities typed as person(X), relation(X,Y)\n- PRIORITY 3: If translation ambiguous, mark in metadata and create\
  \ multiple candidate FOL representations\n\nPHASE 2: CUSTOM DATASET CREATION\n\nStep 1 - Collect 20-30 short professional\
  \ documents from public sources:\n- Source 1: EDGAR API (SEC filings) - legal clauses from 10-K/10-Q filings. Use sec-edgar\
  \ Python package or direct API calls to sec.gov. Target: 8-10 documents. Filter: select filings with clear, short clauses\
  \ (<3000 chars).\n- Source 2: CommonCrawl samples - news snippets about events with clear entities/relations. Use commoncrawl\
  \ Python package to sample recent WARC files. Target: 8-10 documents. Filter: 2-3 paragraph summaries.\n- Source 3: Public\
  \ contract templates (contractstandards.com, public legal templates) - simple contracts (NDAs, rental agreements). Web scrape\
  \ respecting robots.txt. Target: 5-8 documents. Filter: <3000 chars substantive terms.\n- Source 4 (fallback): Wikipedia\
  \ articles (short bios/event descriptions) via Wikipedia API. Fill to 25 total if above insufficient.\n- Collection requirements:\
  \ Use requests with rate limiting (1 req/sec SEC, 2 req/sec Wikipedia), save raw HTML/text + metadata, deduplicate by content\
  \ hash, truncate to 3000 chars max.\n\nStep 2 - Create gold-standard FOL annotations:\n- Preparation: Review FOLIO paper\
  \ annotation guidelines (arXiv:2209.00840). Establish predicate vocabulary grounded in OpenCyc: Types (person/1, organization/1,\
  \ event/1, location/1), Relations (member_of/2, located_in/2, contract_between/2, employs/2), Actions (signed/2, occurred_on/2,\
  \ acquired/2).\n- Annotation process:\n  (A) LLM-assisted draft generation: Use OpenRouter to generate initial FOL translation.\
  \ Prompt: 'Translate to FOL (Prolog syntax). Use predicates: [list]. Output only FOL facts and rules, one per line.' Generate\
  \ 3 candidate translations per document (temperature 0.3, 0.7, 1.0).\n  (B) Human verification and correction: Create annotation\
  \ interface (simple web form or JSON editor). Verifier checks: (1) syntactic correctness (valid Prolog), (2) semantic faithfulness\
  \ (no hallucinations), (3) ontology alignment (types correct). Correct errors and select best candidate.\n  (C) Quality\
  \ validation: Run annotated FOL through SWI-Prolog to verify syntax. Use backtranslation (FOL→NL via LLM) to check faithfulness.\n\
  - Output format: {id: 'custom_{type}_{index}', text: 'original document (≤3000 chars)', gold_fol: 'List of FOL clauses in\
  \ Prolog syntax', metadata: {source, source_url, document_type, annotation_method, verified_by, ontology_grounded, predicates_used}}\n\
  - Time budget: Document collection (1h), LLM drafting (2h), Human verification (3h), Quality validation (1h)\n\nPHASE 3:\
  \ VALIDATION AND SPLITTING\n\nStep 1 - Schema validation using aii-json skill:\n- Required fields: id (string, unique),\
  \ text (string, 500-3000 chars), gold_fol (string or list of strings, valid Prolog syntax), metadata (object)\n- Validation\
  \ checks: All IDs unique across datasets, all text fields non-empty, all gold_fol parses correctly in SWI-Prolog, no hallucinated\
  \ predicates\n\nStep 2 - Create full/mini/preview splits:\n- Preview: 3 rows per dataset, truncated text (first 200 chars),\
  \ for quick inspection\n- Mini: 10 rows per dataset, full content, for development/testing\n- Full: All rows, JSONL format\
  \ for large datasets, for actual experiments\n- Cross-dataset splits: Create combined 'all_benchmarks' (RuleTaker+CLUTRR+FOLIO)\
  \ and 'benchmarks_plus_custom' datasets with disjoint ID spaces\n\nStep 3 - Final validation:\n- Load each dataset split\
  \ successfully\n- Verify gold_fol parses in Prolog (write small test script)\n- Sample 5 examples and manually verify text→FOL\
  \ faithfulness\n- Check file sizes (<300MB total)\n\nPHASE 4: FALLBACK AND TROUBLESHOOTING\n\nScenario 1 - Dataset not on\
  \ HF: Search paper repositories (arXiv, ACL Anthology) for supplementary data links. Check authors' GitHub repos. Download\
  \ from official source and convert to HF format using datasets library.\n\nScenario 2 - Insufficient custom data: Reduce\
  \ target to 15 documents. Use synthesized documents with realistic entities. Expand to GDPR privacy policies, terms of service.\n\
  \nScenario 3 - Gold FOL creation too slow: Use only LLM-generated FOL (mark as 'draft' quality). Annotate subset (10 documents)\
  \ fully. Prioritize EDGAR documents.\n\nScenario 4 - Schema validation failures: For datasets with multiple choice answers,\
  \ include both FOL translation AND original answer in metadata. For datasets without explicit FOL, create 'fol_inspired'\
  \ field (mark as approximate). Document all transformations in metadata."
target_num_datasets: 4
</artifact_plan>



<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Web search (Serper), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-image-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
- aii-handbook-multi-llm-agents: Multi-LLM agent orchestration patterns
</skills>
</available_resources>

<available_data_sources>
Use the sources appropriate to your task. Read the relevant skill file BEFORE using each source.

- **HuggingFace Hub** (HF) — ML datasets (NLP, vision, tabular, benchmarks)
- **Our World in Data** (OWID) — Global statistics (energy, health, economics, environment, demographics)
- **Alternate methods** — Python/shell (sklearn.datasets, openml, direct URL, APIs, etc.)

If the plan specifies a source or one fits better, use it.
You may combine sources. Use web search (aii-web-tools skill) to research candidates (background, papers, provenance) — NOT to find/download datasets.
</available_data_sources>

<available_domain_handbooks>
If your domain has a handbook, read the relevant skill file BEFORE working on that domain.

- **Multi-LLM Agents** — dataset selection, evaluation metrics, agent orchestration patterns
</available_domain_handbooks>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Update data.py to only include the chosen 4 datasets and generate full_data_out.json. Re-run to generate full_data_out.json. Validate output format with aii-json skill and fix any errors. Generate full, mini, and preview versions with aii-json skill's format script using `--input full_data_out.json` (creates full_full_data_out.json, mini_full_data_out.json, preview_full_data_out.json — rename to full_data_out.json, mini_data_out.json, preview_data_out.json).
TODO 2. Verify full_data_out.json, preview_data_out.json, and mini_data_out.json exist in your workspace (see <workspace>) and contain correct data.
TODO 3. Apply aii-file-size-limit skill's file size check procedure (100MB limit) to full_data_out.json.
TODO 4. Ensure a `pyproject.toml` exists in your workspace with ALL dependencies pinned to the exact versions installed in your .venv (run `.venv/bin/pip freeze` to get them). This is required for reproducibility. The [project] section must include name, version, requires-python, and a dependencies list with pinned versions (e.g. `numpy==2.0.2`, not `numpy>=2.0`).
</todos>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "DatasetExpectedFiles": {
      "description": "All expected output files from dataset artifact.",
      "properties": {
        "script": {
          "description": "Path to data.py script. Example: 'data.py'",
          "title": "Script",
          "type": "string"
        },
        "datasets": {
          "description": "Dataset file groups \u2014 one per dataset, each with full/mini/preview variants",
          "items": {
            "$ref": "#/$defs/DatasetFileSet"
          },
          "title": "Datasets",
          "type": "array"
        }
      },
      "required": [
        "script",
        "datasets"
      ],
      "title": "DatasetExpectedFiles",
      "type": "object"
    },
    "DatasetFileSet": {
      "description": "One dataset's three required output variants.",
      "properties": {
        "full": {
          "description": "Full dataset JSON file(s). Single file or split files. Example: ['full_data_out.json'] or ['full_data_out/full_data_out_1.json', 'full_data_out/full_data_out_2.json']",
          "items": {
            "type": "string"
          },
          "title": "Full",
          "type": "array"
        },
        "mini": {
          "description": "Mini dataset JSON file path (3 examples). Example: 'mini_data_out.json'",
          "title": "Mini",
          "type": "string"
        },
        "preview": {
          "description": "Preview dataset JSON file path (10 examples). Example: 'preview_data_out.json'",
          "title": "Preview",
          "type": "string"
        }
      },
      "required": [
        "full",
        "mini",
        "preview"
      ],
      "title": "DatasetFileSet",
      "type": "object"
    }
  },
  "description": "Dataset artifact \u2014 structured output + file metadata.\n\nFinds, evaluates, and prepares datasets for research experiments.\nProduces data.py and full_data_out.json files.",
  "properties": {
    "title": {
      "default": "",
      "description": "Descriptive title (roughly 30-90 characters). Must describe content, NOT a status message.",
      "maxLength": 90,
      "minLength": 30,
      "title": "Title",
      "type": "string"
    },
    "layman_summary": {
      "default": "",
      "description": "One-sentence plain-language summary of what this artifact does, accessible to non-experts. Used only in the per-artifact README, not in downstream prompts.",
      "maxLength": 250,
      "minLength": 80,
      "title": "Layman Summary",
      "type": "string"
    },
    "summary": {
      "default": "",
      "description": "Summary for downstream artifacts: what this artifact provides",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/DatasetExpectedFiles",
      "description": "All output files you created. Must include data.py script plus dataset file groups (full/mini/preview variants)."
    }
  },
  "required": [
    "out_expected_files"
  ],
  "title": "DatasetArtifact",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/.sdk_openhands_agent_struct_out.json`.
````
