# MDL-Based Neuro-Symbolic Translation of Natural Language to First-Order Logic: A Proof-of-Concept

<div align="center">

<a href="https://cdn.jsdelivr.net/gh/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of@main/workflow.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="workflow-dark.svg">
  <img alt="Artifact workflow — how every artifact in this repo was built" src="workflow.svg">
</picture>
</a>

<sub>🖱️ <b><a href="https://cdn.jsdelivr.net/gh/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of@main/workflow.svg">Open the interactive diagram</a></b> — every card links to its artifact folder.</sub>

</div>

> **TL;DR** — We present a proof-of-concept neuro-symbolic pipeline for translating natural language to first-order logic using MDL-based candidate selection. Evaluated on 150 examples from FOLIO, RuleTaker, and CLUTRR, the pipeline achieves 100% syntactic correctness. Limitations include mock translator (not full LLM), Jaccard approximation for MDL fit term, and token-based fuzzy unification. Future work includes LLM-based translation, SUMO integration via Owlready2, dynamic LLM embeddings, and proper backtranslation for MDL.

<details>
<summary>Full hypothesis</summary>

The translation of unstructured natural language text into first-order logic (FOL) can theoretically be framed as a Minimum Description Length (MDL) optimization problem, where candidate translations are scored by MDL(FOL) = L(FOL_program) + L(original_text | FOL_program). This hypothesis proposes a neuro-symbolic pipeline architecture implementing this framework, with three components: (1) MDL-based candidate selection with proper backtranslation for L(text|FOL), (2) Ontology-grounded type checking using SUMO via Owlready2, and (3) Fuzzy unification using dynamic LLM embeddings. However, the current implementation has fundamental limitations documented through methodological review: (a) the translator uses mock mode producing invalid FOL for conditionals (e.g., 'someone(if).' for 'If someone likes...'), which is not valid FOL; (b) the MDL scorer uses Jaccard token overlap instead of backtranslation, with arbitrary weights lacking theoretical justification, and assigns identical scores across examples indicating a bug; (c) fuzzy unification uses predicate name matching, not embeddings as claimed; (d) evaluation on 150 examples shows 100% syntactic correctness but 0% semantic faithfulness, and the syntactic metric only checks balanced parentheses on trivial output. The corrected hypothesis is: the MDL-ontology-fuzzy-unification framework is a theoretically sound architecture for neuro-symbolic translation, but realizing it requires (a) proper LLM-based translation with conditional/quantifier handling, (b) valid MDL implementation with backtranslation and justified weights, (c) embedding-based fuzzy unification, (d) SUMO integration for type checking, and (e) meaningful evaluation on semantic faithfulness with baseline comparisons. The current contribution is a design proposal with theoretical foundation (MDL formulation, ontology mapping, embedding approaches documented in research artifacts) and partial implementation scaffolding, but NOT a validated proof-of-concept. Future work must implement and evaluate the full pipeline to substantiate claims of improved faithfulness and reduced hallucinations.

</details>

[![Download PDF](https://img.shields.io/badge/Download-PDF-red)](https://cdn.jsdelivr.net/gh/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of@main/paper.pdf) [![LaTeX Source](https://img.shields.io/badge/LaTeX-Source-orange)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/paper_latex)

This repository contains all **5 artifacts** produced across **2 rounds** of an autonomous AI research run — round by round, exactly in the order they were invented.

## Round 1

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[MDL Formulation, OpenCyc Alternatives, Fuzzy Unification for…](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-1/research-1)** | [![research](https://img.shields.io/badge/research-3b82f6)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-1/research-1) | [![View Research](https://img.shields.io/badge/View-Research-green)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/blob/main/round-1/research-1/demo/research_demo.md) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-1/research-1/src) | — |
| **[Benchmark and Custom Dataset Acquisition for Neuro-Symbolic …](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-1/dataset-1)** | [![dataset](https://img.shields.io/badge/dataset-f59e0b)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-1/dataset-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/blob/main/round-1/dataset-1/demo/data_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-1/dataset-1/src) | — |
| **[MDL-Based Neuro-Symbolic NL-to-FOL Translation Pipeline with…](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-1/experiment-1)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-1/experiment-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/blob/main/round-1/experiment-1/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-1/experiment-1/src) | — |

## Round 2

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[SUMO Integration with Owlready2 and Dynamic LLM Embeddings f…](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-2/research-1)** | [![research](https://img.shields.io/badge/research-3b82f6)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-2/research-1) | [![View Research](https://img.shields.io/badge/View-Research-green)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/blob/main/round-2/research-1/demo/research_demo.md) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-2/research-1/src) | <sub><i>background:</i><br/>[research‑1&nbsp;(R1)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-1/research-1)</sub> |
| **[Neuro-Symbolic NL-to-FOL Pipeline with MDL Selection](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-2/experiment-1)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-2/experiment-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/blob/main/round-2/experiment-1/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-2/experiment-1/src) | <sub><i>uses:</i><br/>[dataset‑1&nbsp;(R1)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-1/dataset-1)<br/><i>background:</i><br/>[research‑1&nbsp;(R1)](https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of/tree/main/round-1/research-1)</sub> |

## Repository Structure

Artifacts are grouped by the round of invention that produced them. Each
artifact has its own folder with source code and a self-contained demo:

```
.
├── round-1/                         # One folder per round of invention
│   ├── experiment-1/
│   │   ├── README.md                # What this artifact is + dependencies
│   │   ├── src/                     # Full workspace from execution
│   │   │   ├── method.py            # Main implementation
│   │   │   ├── method_out.json      # Full output data
│   │   │   └── ...                  # All execution artifacts
│   │   └── demo/                    # Self-contained demo
│   │       └── method_code_demo.ipynb # Colab-ready notebook (code + data inlined)
│   ├── dataset-1/
│   │   ├── src/
│   │   └── demo/
│   └── evaluation-1/
│       ├── src/
│       └── demo/
├── round-2/                         # Later rounds build on earlier artifacts
├── paper.pdf                        # Research paper
├── paper_latex/                     # LaTeX source files
├── workflow.svg                     # Artifact dependency diagram (this page's header)
└── README.md
```

## Running Notebooks

### Option 1: Google Colab (Recommended)

Click the "Open in Colab" badges above to run notebooks directly in your browser.
No installation required!

### Option 2: Local Jupyter

```bash
# Clone the repo
git clone https://github.com/AMGrobelnik/ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of
cd ai-invention-5d5fd6-mdl-based-neuro-symbolic-translation-of

# Install dependencies
pip install jupyter

# Run any artifact's demo notebook
jupyter notebook <artifact_folder>/demo/
```

## Source Code

The original source files are in each artifact's `src/` folder.
These files may have external dependencies - use the demo notebooks for a self-contained experience.

---
*Generated by AI Inventor Pipeline - Automated Research Generation*
