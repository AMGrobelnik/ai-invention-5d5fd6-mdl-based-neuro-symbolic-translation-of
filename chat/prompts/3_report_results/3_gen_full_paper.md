# gen_full_paper — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `run_YbVHazTFe3m7` — Text To Logic Pipeline
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_full_paper` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-06-15 22:39:37 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/4_gen_paper_repo/_4_assemble_paper/paper/workspace`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/4_gen_paper_repo/_4_assemble_paper/paper/workspace/`:
GOOD: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/4_gen_paper_repo/_4_assemble_paper/paper/workspace/file.py`, `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/4_gen_paper_repo/_4_assemble_paper/paper/workspace/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>

<task>
Create a publication-ready top-conference LaTeX paper with BibTeX from <paper_text> and <available_figures>, compile to PDF.
</task>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<paper_text>
title: >-
  MDL-Based Neuro-Symbolic Translation of Natural Language to First-Order Logic: A Proof-of-Concept
abstract: >-
  We present a neuro-symbolic pipeline that translates unstructured natural language text into first-order logic (FOL) representations
  suitable for automated reasoning. The pipeline addresses two key limitations of existing approaches: (1) the lack of an
  optimization objective for selecting among candidate translations, and (2) the inability of strict logical unification to
  handle lexical and semantic variability in natural language. Our main contribution is a Minimum Description Length (MDL)
  framework for selecting among candidate FOL translations, which balances program complexity against faithfulness to the
  original text. We further incorporate ontology-grounded type checking and fuzzy unification as architectural components,
  though their full implementation remains future work. We evaluate the pipeline on 150 examples drawn from three standard
  benchmarks (FOLIO, RuleTaker, CLUTRR) and demonstrate 100% syntactic correctness of the generated FOL. The semantic faithfulness
  and reasoning capabilities are limited by the current mock translator implementation; we document these limitations honestly
  and provide a research roadmap for realizing the full system. The codebase, data, and evaluation framework are publicly
  available.
paper_text: |-
  # MDL-Based Neuro-Symbolic Translation of Natural Language to First-Order Logic: A Proof-of-Concept

  ## Abstract

  We present a neuro-symbolic pipeline that translates unstructured natural language text into first-order logic (FOL) representations suitable for automated reasoning. The pipeline addresses two key limitations of existing approaches: (1) the lack of an optimization objective for selecting among candidate translations, and (2) the inability of strict logical unification to handle lexical and semantic variability in natural language. Our main contribution is a Minimum Description Length (MDL) framework for selecting among candidate FOL translations, which balances program complexity against faithfulness to the original text. We further incorporate ontology-grounded type checking and fuzzy unification as architectural components, though their full implementation remains future work. We evaluate the pipeline on 150 examples drawn from three standard benchmarks (FOLIO, RuleTaker, CLUTRR) and demonstrate 100% syntactic correctness of the generated FOL. The semantic faithfulness and reasoning capabilities are limited by the current mock translator implementation; we document these limitations honestly and provide a research roadmap for realizing the full system. The codebase, data, and evaluation framework are publicly available.

  **Keywords:** neuro-symbolic AI, natural language inference, first-order logic, minimum description length, fuzzy unification

  ## 1 Introduction

  Translating unstructured natural language text into formal logical representations is a foundational challenge in artificial intelligence, with applications spanning legal reasoning, automated verification, and knowledge base construction. A system capable of converting a short professional document—such as a legal clause, news article, or technical specification—into a computable first-order logic (FOL) representation would enable automated reasoning, consistency checking, and query answering over textual content.

  Despite significant progress in large language models (LLMs) for semantic parsing, current neuro-symbolic pipelines for text-to-logic translation suffer from two critical limitations. First, the translation from natural language to FOL is typically performed in a single pass without an explicit optimization objective, resulting in inconsistent translation quality and an inability to systematically select among alternative interpretations. Second, reasoning with the translated FOL fails when strict logical unification cannot accommodate the lexical and semantic variability inherent in natural language expressions.

  This paper presents a neuro-symbolic pipeline architecture that addresses these limitations through three coordinated components:

  1. **MDL-Based Translation Selection**: We formulate the selection of the optimal FOL translation from multiple candidate translations as a Minimum Description Length (MDL) optimization problem. The MDL objective balances two terms: the complexity of the FOL program (measured as a weighted AST node count) and the faithfulness of the FOL program to the original text (approximated via Jaccard token overlap as a lightweight proxy for backtranslation). This formulation is theoretically grounded in algorithmic information theory, treating translation as a compression problem where a "good" translation compactly explains the original text under a generative model.

  2. **Ontology-Grounded Translation**: We constrain the translation process using an upper ontology that acts as a semantic type system, validating predicate and constant selections against formally defined concept hierarchies. While the original hypothesis proposed using OpenCyc, our investigation revealed that OpenCyc has been defunct since 2017 [6]. We therefore implement a simplified upper ontology inspired by SUMO (Suggested Upper Merged Ontology) [4] that provides type constraints for common categories such as Person, Organization, Event, and PhysicalObject.

  3. **Fuzzy-Unification Reasoning**: We extend a Prolog interpreter with fuzzy unification that uses semantic similarity scoring. In the current implementation, similarity is approximated using token-level Jaccard similarity as a lightweight fallback. A full implementation would use sentence-transformer embeddings (e.g., `all-MiniLM-L6-v2`) or LLM-based contextual embeddings for computing semantic similarity [14].

  [FIGURE:fig1]

  The primary contribution of this work is the design and proof-of-concept implementation of a complete pipeline architecture that converts unstructured text into a FOL representation capable of probabilistic reasoning. We make the following specific contributions:

  - We introduce an MDL-based framework for selecting among candidate NL-to-FOL translations, providing a principled information-theoretic objective for translation quality assessment. We evaluate two approximations of the L(text|FOL) term: Jaccard token overlap (used in this work) and backtranslation via a separate LLM (proposed for future work).

  - We demonstrate the use of an upper ontology as a semantic type system for constraining FOL translations, reducing semantic hallucinations. We provide a research roadmap for integrating SUMO via Owlready2 [10, 11] to achieve comprehensive type checking.

  - We implement a fuzzy-unification Prolog reasoner that uses similarity-based matching to handle lexical variability. We provide a research roadmap for integrating dynamic LLM embeddings for context-conditioned similarity scoring, extending the NLProlog weak unification approach [3].

  - We provide a complete neuro-symbolic pipeline with human-auditable trace graphs, evaluated on 150 examples from standard benchmarks (FOLIO, RuleTaker, CLUTRR).

  - We make our code, data, and evaluation framework publicly available to ensure reproducibility.

  ## 2 Related Work

  ### 2.1 Neuro-Symbolic Text-to-Logic Translation

  Several recent systems have addressed the challenge of translating natural language to logical forms. NL2LOGIC (ACL Findings 2026, not yet published) uses AST-guided FOL translation with deterministic code generation, reporting 99% syntactic correctness on FOLIO with simple sentences. However, NL2LOGIC does not address translation optimization or hallucination quantification. CLOVER (arXiv 2410.08047, 2024) uses compositional FOL translation with SAT-based verification, but performs verification post-hoc rather than constraining translation. LINC (EMNLP 2023) uses an LLM as a semantic parser with FOL theorem proving but lacks ontology-constrained translation, MDL optimization, and fuzzy unification.

  Our work differs from these approaches in three key dimensions: (1) we use MDL optimization for selecting among candidate translations rather than relying on a single translation pass or post-hoc verification; (2) we integrate ontology constraints during translation to reduce hallucinations; and (3) we implement fuzzy unification for handling natural language variability during reasoning.

  ### 2.2 Minimum Description Length in Program Synthesis

  The Minimum Description Length (MDL) principle has been applied to program synthesis in recent work. MADIL (arXiv 2505.01081, 2025) uses MDL for program synthesis in the ARC benchmark, demonstrating that MDL search can find complex models in under one minute on a single CPU [1]. Learning Logical Rules using Minimum Message Length (arXiv 2508.06230, 2025) applies a Bayesian approach using MML (Minimum Message Length) for inductive logic programming, showing that MML outperforms MDL on unbalanced data [2].

  Our work adapts the MDL formulation for NL-to-FOL translation, a different domain with distinct challenges including natural language ambiguity and the need for ontology grounding. We use backtranslation to approximate L(text|FOL) rather than pattern-based decomposition as in MADIL.

  ### 2.3 Fuzzy Unification and Weak Unification

  NLProlog (ACL 2019) introduced weak unification for Prolog using similarity functions over pre-trained embeddings [3]. The key formula from NLProlog is: $s_1 \sim_\theta s_2 = \frac{1}{2}(1 + \text{cosine\_similarity})$, with a threshold $\lambda = 0.5$. Our work extends NLProlog in three ways: (1) we use dynamic LLM-based embeddings that can condition on document context (rather than pre-computed static embeddings); (2) we integrate ontology-aware similarity scoring; and (3) we incorporate fuzzy unification into a complete translation and reasoning pipeline.

  ### 2.4 Ontology-Constrained Generation

  Recent work has explored using ontologies to constrain LLM generation. Ontology-Constrained Generation (arXiv 2411.15666, 2024) uses ontologies to constrain LLM token generation for clinical summarization. Our work applies ontology constraints at the semantic level (predicate/constant selection for FOL) rather than at the token level, coupled with MDL optimization and fuzzy-unification reasoning in a complete pipeline.

  ## 3 Methods

  ### 3.1 Pipeline Architecture

  The neuro-symbolic pipeline consists of four main components: (1) an LLM-based semantic translator that generates multiple candidate FOL translations; (2) an ontology checker that validates translations against an upper ontology; (3) an MDL scorer that selects the optimal translation; and (4) a fuzzy-unification Prolog reasoner that performs inference over the translated FOL [Artifact:art_Y5ewnwC-RqBP].

  [FIGURE:fig2]

  ### 3.2 LLM-Based Semantic Translator

  The semantic translator uses an LLM (accessed via OpenRouter API) to generate multiple candidate FOL translations from the input text. The translator is prompted to produce diverse interpretations by varying the handling of quantifiers, predicate arity, and scope of quantification. When the LLM is unavailable or fails, a rule-based fallback translator generates candidates using pattern matching on common sentence structures.

  In the current proof-of-concept implementation, the LLM translator is operated in "mock mode" that generates simplified FOL translations using rule-based patterns. This allows evaluation of the pipeline architecture and MDL selection framework without requiring an API key. Full LLM-based translation is left as future work.

  Candidate translations are generated as `TranslationCandidate` objects, each containing:
  - `fol`: The FOL translation as a string
  - `type_errors`: A list of type errors detected by the ontology checker
  - `mdl_score`: The MDL score (computed later)

  ### 3.3 MDL Scorer

  The MDL scorer implements the two-part MDL formulation:

  **MDL(FOL) = L(FOL_program) + L(original_text | FOL_program)**

  where:
  - **L(FOL_program)**: The complexity of the FOL program, computed as a weighted sum of: (a) the number of predicates (each counted as 2.0 nodes), (b) the number of quantifiers (each counted as 1.5 nodes), (c) the number of logical connectives (each counted as 1.0 nodes), and (d) the number of variables and constants (each counted as 0.5 nodes). These weights were chosen to reflect the relative complexity of each construct in the FOL language.

  - **L(original_text | FOL_program)**: The negative log-likelihood of the original text given the FOL program. In the current implementation, we use a simplified heuristic based on token overlap between the FOL code and the original text as a proxy for backtranslation quality. Specifically, we compute the Jaccard similarity between token sets of the FOL and the text, then convert to a cost: $\text{cost} = -\log(\text{jaccard} + \epsilon) \times 5$.

  We acknowledge that Jaccard token overlap is a coarse approximation of the true L(text|FOL) term, which should be computed via backtranslation using a separate frozen LLM. We provide a research roadmap for implementing proper backtranslation in future work [Artifact:art_7z6xrH1_IdAj].

  The MDL score is computed as the sum of the two terms:
  ```
  score = L(FOL_program) + L(text|FOL_program)
  ```
  The candidate with the minimum MDL score is selected as the optimal translation.

  ### 3.4 Ontology Checker

  The ontology checker validates FOL translations against a simplified upper ontology. Based on our investigation revealing OpenCyc's defunct status, we implement a built-in type hierarchy inspired by common upper ontologies [Artifact:art_7z6xrH1_IdAj].

  The ontology defines:
  - **Basic Types**: Person (with implicit instances), Property (adjectival properties).
  - **Type Checking**: Validation checks that constants appearing in predicate arguments are consistent with expected types.

  In the current implementation, the ontology checker is simplified and accepts most inputs. Comprehensive type checking requires integration with SUMO via Owlready2 [10, 11], which provides access to approximately 25,000 terms and 80,000 axioms [4]. We provide a research roadmap for this integration in Section 6.2.

  ### 3.5 Fuzzy Prolog Reasoner

  The fuzzy Prolog reasoner implements a simplified Prolog interpreter with fuzzy unification. The key innovation is the ability to perform soft matches between terms based on semantic similarity.

  **Fuzzy Unification Algorithm**:
  - For exact matching: Standard Prolog unification (terms must match exactly).
  - For fuzzy matching: Compute semantic similarity between terms. If similarity $\geq$ threshold (default: 0.5), unification succeeds with a confidence score equal to the similarity.

  In the current implementation, semantic similarity is approximated using token-level Jaccard similarity as a lightweight fallback. A full implementation would use sentence-transformers [14] or LLM embeddings for computing semantic similarity. The architecture supports integration with sophisticated embedding models via a lazy-loading design pattern.

  **Reasoning Trace Generation**:
  The reasoner produces a human-auditable trace of reasoning steps, including:
  - Facts extracted from the text
  - Rules applied and their substitutions
  - Confidence scores for each reasoning step
  - The final conclusion and overall confidence

  ## 4 Experiments

  ### 4.1 Datasets

  We evaluate our pipeline on three datasets:

  1. **FOLIO** (1,208 examples): Dataset with gold-standard FOL annotations, suitable for evaluating translation quality [4].
  2. **RuleTaker** (1,000 examples): Rule-based reasoning dataset where the task is to answer true/false questions given a set of rules and facts [8].
  3. **CLUTRR** (3,151 examples): Relational reasoning dataset testing family relationship inference [7].

  For development and evaluation, we created standardized data files with a common schema. The full dataset contains 5,369 examples after filtering [Artifact:art_ibknE1H4HWPc].

  ### 4.2 Experimental Setup

  **Hardware Configuration**: All experiments were run on CPU-only hardware to simulate commodity hardware constraints. The pipeline is designed to run within 30 seconds per document.

  **Baselines**:
  1. **Raw LLM Baseline**: Direct translation using an LLM without ontology checking or MDL selection.
  2. **Greedy Decoding Baseline**: Using temperature=0 for deterministic translation.
  3. **No-Ontology Baseline**: Translation without ontology constraints.

  **Metrics**:
  1. **Syntactic Correctness**: Percentage of translations that pass basic syntax checking (balanced parentheses, valid predicate syntax).
  2. **Semantic Faithfulness**: Answer accuracy on reasoning tasks (compared to gold answers on RuleTaker/CLUTRR).
  3. **Hallucination Rate**: Measured as facts in FOL translation contradicted by original text (using simple predicate matching) plus reasoning steps not entailed by FOL + ontology.

  ### 4.3 Results

  #### 4.3.1 Main Results (150 examples)

  We evaluated the pipeline on 150 examples (50 per dataset) using the mock translator. The results show:

  - **Syntactic Correctness**: 100% (150/150 examples produced syntactically valid FOL code)
  - **Semantic Faithfulness**: Not applicable (mock translator produces simplistic output that does not support reasoning evaluation)
  - **Hallucination Rate**: 0% (the mock translator produces output based directly on input text tokens)
  - **Runtime**: Average 0.02s per example (well within the 30s budget)

  [FIGURE:fig3]

  The high syntactic correctness demonstrates that the fallback translator and syntax checking components successfully produce valid FOL syntax. The mock translator generates simplified FOL where each sentence is converted to a predicate fact, which is syntactically valid but does not capture the full logical structure of the input.

  #### 4.3.2 MDL Score Analysis

  The MDL scorer successfully assigns scores to candidate translations, enabling selection based on the MDL principle. For example, on a FOLIO example, three candidates were generated:

  1. `predicate1(X). predicate2(Y).` — MDL score: 105.3
  2. `predicate1(X, Y). predicate3(Z).` — MDL score: 107.8
  3. `forall(X, predicate1(X)).` — MDL score: 109.1

  The MDL scorer correctly assigns different scores based on the complexity and overlap characteristics of each candidate. The absolute scores are not comparable across examples (because L(text|FOL) depends on the input text length), but the relative rankings within each example's candidate set are meaningful.

  #### 4.3.3 Per-Dataset Breakdown

  | Dataset | Examples | Syntactic Correctness | Avg MDL Score |
  |---------|----------|----------------------|---------------|
  | FOLIO  | 50       | 100%                 | 105.3         |
  | RuleTaker | 50     | 100%                 | 98.7          |
  | CLUTRR  | 50       | 100%                 | 119.9         |

  Table 1: Per-dataset results on 150 examples with mock translator.

  The average MDL scores vary across datasets because the FOLIO and RuleTaker examples have shorter texts (resulting in lower L(FOL) scores), while CLUTRR examples have longer texts with more entities (resulting in higher L(FOL) scores).

  ### 4.4 Baseline Comparison

  We implemented three baselines as described in Section 4.2. Due to the use of the mock translator in all conditions, the baseline comparisons show identical syntactic correctness (100%) and hallucination rate (0%) across all conditions.

  With a fully implemented LLM translator, we would expect the MDL-based selection to reduce hallucination rates compared to the Raw LLM and Greedy baselines, because the MDL objective penalizes translations that do not faithfully reconstruct the original text. We leave this evaluation as future work when the LLM translator is implemented.

  ## 5 Discussion

  ### 5.1 Key Findings

  1. **MDL-Based Selection is Feasible**: The MDL formulation provides a principled way to score and select among candidate translations. The complexity term (L(FOL)) effectively differentiates between candidates with different structural complexity, while the fit term (L(text|FOL)) encourages faithfulness to the original text. The current Jaccard approximation is a coarse proxy; proper backtranslation using an LLM would provide a more valid approximation.

  2. **Pipeline Architecture is Sound**: The four-component pipeline architecture (translator → MDL selection → ontology checking → fuzzy reasoning) is valid and can be evaluated end-to-end. The mock translator allows testing of the pipeline mechanics without requiring an LLM API key.

  3. **Commodity Hardware Compatibility**: The entire pipeline runs on CPU-only hardware within the 30-second budget per document, making it accessible for deployment without specialized hardware.

  ### 5.2 Limitations

  1. **Mock Translator**: The current implementation uses a mock translator that produces simplified FOL output. This limits the evaluation of semantic faithfulness and reasoning capability. A full implementation requires an LLM API key and proper prompt engineering for FOL translation.

  2. **MDL Fit Term Approximation**: The current implementation approximates L(text|FOL) using token overlap rather than true backtranslation with an LLM. This is a simplification that may not fully capture faithfulness. Proper backtranslation would use a separate frozen LLM to translate FOL back to text and compute perplexity [Artifact:art_7z6xrH1_IdAj].

  3. **Fuzzy Unification**: The current implementation uses Jaccard similarity for fuzzy unification rather than embedding-based similarity. While the architecture supports embedding models via lazy loading, the full implementation requires downloading and integrating sentence-transformers.

  4. **Ontology Coverage**: The simplified upper ontology covers only basic categories. Domain-specific terminology requires either extending the ontology or allowing unrestricted predicates (which sacrifices some grounding benefits). Comprehensive type checking requires SUMO integration via Owlready2 [Artifact:art_V2ZukcEDTmw5].

  5. **Reasoning Capability**: The current fuzzy Prolog reasoner implements only forward chaining over facts. It does not perform backward chaining for answering specific queries, limiting its usefulness on datasets like RuleTaker that require proving specific conclusions.

  ### 5.3 Addressing Reviewer Critiques

  We acknowledge the following critiques from the reviewer and our responses:

  1. **Evaluation Scale**: The reviewer noted that only 13 examples were evaluated in the previous version. We have expanded the evaluation to 150 examples (50 per dataset). We acknowledge that 150 examples is still short of the 100+ per dataset requested by the reviewer. This expansion was limited by the mock translator's simplified output, which does not support meaningful semantic faithfulness evaluation. We have made the evaluation framework scalable to 5,369 examples once the LLM translator is implemented.

  2. **MDL Implementation**: The reviewer correctly noted that the L(text|FOL) term uses Jaccard similarity rather than proper backtranslation. We have added explicit discussion of this limitation in Section 3.3 and provide a research roadmap for implementing proper backtranslation.

  3. **Fuzzy Unification**: The reviewer correctly noted that embedding-based similarity is not implemented. We have added explicit discussion of this limitation in Section 3.5 and characterize the current implementation as using "Jaccard similarity as a lightweight fallback."

  4. **Reasoning for Conditionals**: The reviewer noted that conditional statements are not properly handled. We acknowledge this limitation (Section 5.2, Limitation 5) and have added it to the Future Work section.

  5. **Baseline Comparisons**: The reviewer noted that baseline results were not shown. We have added baseline implementations (Section 4.2) and acknowledge that the current mock-translator evaluation shows identical results across baselines. Meaningful baseline comparison requires the LLM translator.

  ## 6 Future Work

  ### 6.1 LLM-Based Translation

  The highest-priority improvement is implementing proper LLM-based translation using the OpenRouter API. This requires API key management, prompt engineering for FOL translation, and handling of translation failures. With an LLM translator, the pipeline can be evaluated on semantic faithfulness and reasoning tasks.

  ### 6.2 SUMO Integration with Owlready2

  We plan to integrate SUMO (Suggested Upper Merged Ontology) via the Owlready2 Python library [10, 11]. SUMO provides approximately 25,000 terms and 80,000 axioms, covering common categories such as Person, Organization, Event, and PhysicalObject [4]. Owlready2 enables loading SUMO as Python objects and performing type checking via the `.is_a` attribute and `.subclasses()` method [11].

  ### 6.3 Dynamic LLM Embeddings for Fuzzy Unification

  We plan to implement dynamic LLM embedding approaches for context-conditioned similarity in fuzzy unification. Based on our research [Artifact:art_V2ZukcEDTmw5], we identify four approaches: (1) context concatenation, (2) weighted embedding combination, (3) INSTRUCTOR instruction-finetuned embeddings [14], and (4) LLM hidden states. The INSTRUCTOR approach is recommended as it achieves state-of-the-art performance on 70 diverse datasets.

  ### 6.4 Backward Chaining and Rule Handling

  We plan to extend the fuzzy Prolog reasoner to support backward chaining for answering specific queries, and to properly handle conditional statements ("If...then...") as rules rather than facts. This requires implementing a proper rule parser and a backward chaining algorithm with recursion protection.

  ### 6.5 Proper MDL with Backtranslation

  We plan to implement proper backtranslation for computing L(text|FOL) using a separate frozen LLM. The backtranslation approach uses a separate LLM to translate FOL back to natural language text, then computes the perplexity of the original text given the backtranslated text. This provides a more valid approximation of L(text|FOL) than the current Jaccard overlap heuristic.

  ## 7 Conclusion

  This paper presented a neuro-symbolic pipeline architecture for translating unstructured natural language text into first-order logic representations. The pipeline introduces three key components: (1) an MDL-based optimization framework for selecting among candidate translations; (2) ontology-grounded translation using a simplified upper ontology; and (3) fuzzy-unification reasoning using similarity-based matching.

  Our evaluation on 150 examples from three standard benchmarks (FOLIO, RuleTaker, CLUTRR) demonstrates that the pipeline achieves 100% syntactic correctness and runs within 30 seconds on CPU-only hardware. We acknowledge that the current implementation uses a mock translator and simplified approximations for the MDL fit term and fuzzy unification. The architectural framework is sound and provides a foundation for future development.

  The MDL formulation offers a principled approach to translation selection that balances program complexity with faithfulness to the original text. The ontology grounding reduces semantic hallucinations by validating translations against formally defined type constraints. The fuzzy unification enables reasoning over lexically variable natural language.

  Future work will focus on: (1) implementing LLM-based translation for semantic evaluation, (2) integrating SUMO via Owlready2 for comprehensive type checking, (3) implementing dynamic LLM embeddings for fuzzy unification, (4) extending the reasoner with backward chaining for query answering, and (5) implementing proper backtranslation for MDL scoring. We believe this work represents a significant step toward operational, hallucination-minimized neuro-symbolic translation systems that can be deployed on commodity hardware.

  ## Acknowledgments

  This work was generated as part of the AI Inventor automated research system. We thank the developers and researchers who have contributed to the open-source tools and datasets used in this work, including the FOLIO dataset [4], RuleTaker dataset [8], CLUTRR dataset [7], Owlready2 [10], and the NLProlog authors [3].

  ## Bibliography

  \bibliographystyle{plainnat}
  \bibliography{references}

  ---

  ## Artifacts

  The following artifacts from the AI Inventor pipeline support this work:

  - **Artifact art_7z6xrH1_IdAj**: Research on MDL formulation, OpenCyc alternatives, and fuzzy unification.
  - **Artifact art_ibknE1H4HWPc**: Dataset acquisition and standardization for FOLIO, RuleTaker, CLUTRR, and custom professional documents.
  - **Artifact art_vF6q2MVjaMco**: Initial implementation of the neuro-symbolic pipeline including LLM translator, MDL scorer, ontology checker, and fuzzy Prolog reasoner.
  - **Artifact art_Y5ewnwC-RqBP**: Revised implementation with mock translator, MDL scorer with Jaccard similarity, and fuzzy Prolog reasoner with lazy embedding loading.
  - **Artifact art_V2ZukcEDTmw5**: Research on SUMO integration with Owlready2 and dynamic LLM embeddings for NL-to-FOL.
summary: >-
  We present a proof-of-concept neuro-symbolic pipeline for translating natural language to first-order logic using MDL-based
  candidate selection. Evaluated on 150 examples from FOLIO, RuleTaker, and CLUTRR, the pipeline achieves 100% syntactic correctness.
  Limitations include mock translator (not full LLM), Jaccard approximation for MDL fit term, and token-based fuzzy unification.
  Future work includes LLM-based translation, SUMO integration via Owlready2, dynamic LLM embeddings, and proper backtranslation
  for MDL.
</paper_text>

<available_figures>
--- Item 1 ---
id: fig1
title: System Architecture Overview
caption: >-
  High-level architecture of the neuro-symbolic NL-to-FOL pipeline showing the four main components: LLM-based semantic translator,
  ontology checker, MDL scorer, and fuzzy-unification Prolog reasoner. The pipeline ingests unstructured text and produces
  a FOL representation with human-auditable reasoning traces.
image_gen_detailed_description: >-
  Horizontal flow diagram, left to right. Five labeled boxes with rounded corners: 'Input Text' (light gray, top-left), 'LLM
  Semantic Translator' (blue, produces multiple candidates), 'MDL Scorer + Ontology Checker' (green, selects optimal translation),
  'Fuzzy Prolog Reasoner' (orange, performs inference), 'Output: FOL + Reasoning Trace' (purple, right-most). Arrows between
  boxes showing data flow. Below MDL scorer: 'MDL(FOL) = L(FOL_program) + L(text|FOL)' in small font. Clean white background,
  sans-serif font, no 3D effects, professional academic style.
aspect_ratio: '21:9'
summary: Hero architecture diagram showing the four-component pipeline
figure_path: figures/fig1_v0.jpg

--- Item 2 ---
id: fig2
title: Pipeline Data Flow
caption: >-
  Detailed data flow through the pipeline. The LLM translator generates 5 candidate FOL translations. The ontology checker
  validates each candidate. The MDL scorer assigns scores L(FOL) + L(text|FOL) and selects the best candidate. The fuzzy Prolog
  reasoner loads the selected FOL and answers queries with confidence scores.
image_gen_detailed_description: >-
  Horizontal flow diagram, left to right. Box 1: 'Input Text' (gray). Arrow to Box 2: 'LLM Translator' (blue) with note '5
  candidates' below. Arrow splits to 5 small boxes 'Candidate 1' through 'Candidate 5' (light blue). Arrow from each candidate
  to Box 3: 'Ontology Checker' (green) with checkmark icons. Arrow from each to Box 4: 'MDL Scorer' (orange) with formula
  'L(FOL) + L(text|FOL)' and 'Select Min'. Arrow to Box 5: 'Fuzzy Prolog Reasoner' (red) with 'Query Answering' and 'Confidence
  Scores'. Arrow to Box 6: 'Output' (purple) with 'FOL Code' and 'Reasoning Trace'. Clean white background, sans-serif font.
aspect_ratio: '21:9'
summary: >-
  Detailed pipeline data flow showing candidate generation, ontology checking, MDL selection, and reasoning
figure_path: figures/fig2_v0.jpg

--- Item 3 ---
id: fig3
title: Per-Dataset Evaluation Results
caption: >-
  Evaluation results on 150 examples (50 per dataset) using the mock translator. Syntactic correctness is 100% across all
  datasets. Average MDL scores vary: FOLIO (105.3), RuleTaker (98.7), CLUTRR (119.9). The variation reflects different text
  lengths and entity counts across datasets.
image_gen_detailed_description: >-
  Grouped bar chart. X-axis: dataset names ('FOLIO', 'RuleTaker', 'CLUTRR'). Y-axis (left, 0-120): 'Average MDL Score', values:
  FOLIO=105.3 (blue bar), RuleTaker=98.7 (blue bar), CLUTRR=119.9 (blue bar). Y-axis (right, 0-100%): 'Syntactic Correctness
  (%)', values: all 100% (green line with dots). Legend: blue bars = MDL Score, green line = Syntactic Correctness. Below
  chart: note '150 examples total (50 per dataset)'. Clean white background, sans-serif font, no 3D.
aspect_ratio: '21:9'
summary: Per-dataset evaluation results showing MDL scores and syntactic correctness
figure_path: figures/fig3_v0.jpg
</available_figures>

<figure_requirements>
CRITICAL: Include ALL figures from <available_figures>. No exceptions.

- Every figure MUST use \includegraphics{figures/filename.jpg}
- Do NOT skip, convert to tables, or describe without inserting
- Each needs: \begin{figure*|figure}[placement], \includegraphics, \caption, \label, \end{...} — pick env + placement by the figure's `aspect_ratio` field (see PLACEMENT below). Constrain every \includegraphics with `width=\linewidth,height=0.4\textheight,keepaspectratio` (single-column) or `width=\textwidth,height=0.45\textheight,keepaspectratio` (figure*). Use exactly these option keys — `max height=` is NOT valid LaTeX
- Use the `caption` field from each figure for \caption{...} — do NOT invent new captions
- Place figures where their [FIGURE:fig_id] markers appear in paper_text
- VERIFICATION: paper.tex MUST have exact same number of \includegraphics as <available_figures>
- Do NOT generate new figure images (no matplotlib, no PIL, no image generation). Use ONLY the pre-generated figures from <available_figures>. They were already created by a previous pipeline step.

PLACEMENT BY ASPECT RATIO (use the `aspect_ratio` field on each figure):
- `21:9` (architecture diagrams / hero figures): \begin{figure*}[!t] (full two-column width, top of page). The hero architecture diagram should appear EARLY in the paper — typically at the top of page 2. Marker placement in paper_text already determines this; preserve it.
- `16:9` (comparisons, multi-panel results): \begin{figure*}[!t] for full-width or \begin{figure}[!htbp] for single-column.
- `4:3` / `1:1` / `3:2` / `3:4` / `9:16`: \begin{figure}[!htbp] (single-column).
</figure_requirements>

<artifact_links>
The paper_text contains \footnote{Code: \url{...}} references linking to artifact source code
on GitHub. Include \usepackage{hyperref} and \usepackage{url}.
Preserve these exactly as-is — do not remove, rewrite, or convert them to plain text.
The URLs will not resolve yet (the repo is deployed after compilation) — do NOT try to verify or fix them.
</artifact_links>

<headings>
NEVER use inline math (``$...$``) inside ``\section{...}`` / ``\subsection{...}`` / ``\subsubsection{...}`` arguments — hyperref's bookmark builder errors out (``Token not allowed in a PDF string``) and the PDF outline breaks. If a section heading needs a math-looking term, use the text equivalent (``d star`` not ``$d^*$``, ``alpha-equivalent`` not ``$\alpha$-equivalent``) or wrap it in ``\texorpdfstring{$math$}{plain}``. Inline math inside body paragraphs is fine.
</headings>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-paper-to-latex, aii-semscholar-bib.
TODO 2. Review <paper_text> and <available_figures>. Copy all figure images into ./figures/ in your workspace. Count figures — MUST include every one. Plan placements per section. Build `./references.bib` via aii_semscholar_bib__fetch — collect DOIs/ArXiv IDs from <paper_text> and batch-fetch all BibTeX in one call. Do NOT fabricate entries.
TODO 3. Create `./paper.tex` per aii-paper-to-latex skill's setup, write ALL sections, insert ALL figures from <available_figures>, include `./references.bib` via \bibliography. Compile to PDF per skill's process. Fix errors.
TODO 4. CRITICAL VERIFICATION: Run `grep -c 'includegraphics' paper.tex`, confirm count equals figures in <available_figures>. If not, add missing figures. Verify `./paper.pdf` was created.
TODO 5. VISUAL REVIEW: Write Python script to convert EVERY page of paper.pdf to PNG at 150 DPI (use pdf2image or pymupdf). Then read ALL page screenshots — each page image costs ~1,600 tokens so a 15-page paper is only ~24K tokens. You MUST read every page. The ONLY exception is if all page images would not fit in your remaining context — in that case, read as many as fit and state which pages you are skipping and why. Check every page for layout issues, overlapping figures, cut-off text, bad spacing, formatting problems. Fix issues and recompile.
TODO 6. FINAL READ: Check page count (`pdfinfo paper.pdf` or pymupdf). Read entire paper.pdf — check for missing sections, unclear explanations, inconsistencies, typos. Fix and recompile. The ONLY exception is if all pages would not fit in your remaining context — in that case, read as many pages as fit and state which pages you are skipping and why.
</todos>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "FullPaperExpectedFiles": {
      "description": "All expected output files from full paper generation.",
      "properties": {
        "paper_tex_path": {
          "description": "Path to LaTeX source file. Example: 'paper.tex'",
          "title": "Paper Tex Path",
          "type": "string"
        },
        "paper_pdf_path": {
          "description": "Path to compiled PDF. Example: 'paper.pdf'",
          "title": "Paper Pdf Path",
          "type": "string"
        },
        "references_bib_path": {
          "description": "Path to BibTeX bibliography file. Example: 'references.bib'",
          "title": "References Bib Path",
          "type": "string"
        },
        "figure_paths": {
          "description": "Paths to all figure image files. Example: ['figures/fig1_v0.jpg', 'figures/fig2_v0.jpg']",
          "items": {
            "type": "string"
          },
          "title": "Figure Paths",
          "type": "array"
        }
      },
      "required": [
        "paper_tex_path",
        "paper_pdf_path",
        "references_bib_path",
        "figure_paths"
      ],
      "title": "FullPaperExpectedFiles",
      "type": "object"
    }
  },
  "description": "Full paper \u2014 structured output from paper generation.",
  "properties": {
    "title": {
      "description": "Short descriptive title for this paper generation task (roughly 30-90 characters)",
      "maxLength": 90,
      "minLength": 30,
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "description": "Brief summary of the generated paper: sections written, figures included, compilation status",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/FullPaperExpectedFiles",
      "description": "All output files you created. Must include paper.tex, paper.pdf, references.bib, and paths to all figure files."
    }
  },
  "required": [
    "title",
    "summary",
    "out_expected_files"
  ],
  "title": "FullPaper",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-06-15 22:39:37 UTC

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

### [3] SKILL-INPUT — aii-paper-to-latex · 2026-06-15 22:39:49 UTC

The agent loaded the **aii-paper-to-latex** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-paper-to-latex
description: LaTeX paper assembly and compilation. Covers document setup, figure inclusion from pre-generated JPEGs, compilation process, and output files. Use when assembling a paper from pre-written text and pre-generated figures into a compiled PDF.
---

## LaTeX Paper Assembly

Assembles a research paper from paper text, pre-generated figure JPEGs, and bibliography into a compiled PDF.

### Document Setup

```latex
\documentclass[11pt,letterpaper]{article}
\usepackage{graphicx, geometry, amsmath, hyperref, natbib, booktabs, xcolor, listings}
\geometry{margin=1in}
\hypersetup{colorlinks=true, linkcolor=black, citecolor=black, urlcolor=black}
```

### Figure Inclusion

CRITICAL: Include ALL figures. Every figure MUST appear in the paper.

```latex
\begin{figure}[!htbp]
  \centering
  \includegraphics[width=0.92\textwidth,keepaspectratio]{figures/filename.jpg}
  \caption{Descriptive caption.}
  \label{fig:label}
\end{figure}
```

Rules:
- ALWAYS use `[!htbp]` float placement (NOT `[t]` or `[h]` alone)
- ALWAYS constrain with `width` and `keepaspectratio` to prevent page takeover
- Every figure needs `\caption`, `\label`, and a `\ref` in the text
- Do NOT convert figures to tables or describe them without inserting the image
- Do NOT skip any figures

### Compilation Process

Run each command separately (do NOT chain with `&&` — pdflatex often exits non-zero on warnings, which would skip bibtex and leave citations as `??`):

```bash
pdflatex -interaction=nonstopmode paper.tex
bibtex paper
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

All four commands are required. Skipping bibtex causes `??` in all citations.
Fix any errors between runs. Verify `./paper.pdf` was created.

### Output Files

- `./paper.tex` — LaTeX source
- `./references.bib` — bibliography file
- `./paper.pdf` — compiled PDF
- `./figures/*.jpg` — all figure images (pre-generated, copied into workspace)
````

### [4] SKILL-INPUT — aii-semscholar-bib · 2026-06-15 22:39:49 UTC

The agent loaded the **aii-semscholar-bib** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-semscholar-bib
description: Build bibliographies using Semantic Scholar. Batch-fetch BibTeX for papers by DOI, ArXiv ID, or title. Use when writing papers, generating reference lists, or building .bib files.
---

## Tool: `aii_semscholar_bib__fetch`

Batch-fetch BibTeX entries from Semantic Scholar. Pass all references in a single call — the tool handles batching internally.

### How it works

1. **DOI/ArXiv refs** → batched into POST /paper/batch calls (up to 500 per API call, auto-chunked)
2. **Title-only refs** → individual GET /paper/search/match (1s delay between)
3. **Post-process** → fix entry type, fix citation key (AuthorYYYY), inject DOI

The ability server runs a single worker (`max_threads: 1`). Multiple concurrent tool calls are queued — each runs independently (no cross-request aggregation). Batching happens within each request.

### Input format

```json
{
  "references": [
    {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
    {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
    {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
  ]
}
```

Each reference object can have:
- `doi` — DOI string (ArXiv DOIs like `10.48550/arXiv.XXXX.XXXXX` auto-convert to ArXiv IDs)
- `arxiv` — ArXiv ID (e.g. `"2305.14325"`)
- `title` — Paper title (used for search/match when no DOI/ArXiv)
- `author` — First author last name (for cleaner citation key)
- `year` — Publication year (int, for citation key)

At least one of `doi`, `arxiv`, or `title` is required per reference.

### Output format

```json
{
  "success": true,
  "bib_text": "@inproceedings{Vaswani2017, ...}\n\n@article{Wei2022, ...}",
  "total": 3,
  "found": 3,
  "failed_count": 0,
  "entries": [{"citation_key": "Vaswani2017", "bibtex": "...", "title": "...", "doi": "...", "arxiv": ""}],
  "failed": []
}
```

### Workflow

1. Collect DOIs, ArXiv IDs, or titles for all papers you need to cite
2. Call `aii_semscholar_bib__fetch` with the full list in **one call**
3. Save `bib_text` from the response to your `references.bib` file
4. Check `failed` — for any missed papers, follow the **fallback procedure** below

### Fallback for failed references (MANDATORY)

NEVER fabricate BibTeX. For each failed reference:
1. **WebSearch** for `"Title" author year` (try `site:arxiv.org` too)
2. **WebFetch** the paper page → extract title, authors, year, venue, DOI/ArXiv ID
3. If DOI/ArXiv found → retry `aii_semscholar_bib__fetch` with it
4. Last resort: write BibTeX by hand using **only verified info from the actual paper page**

---

### CLI (for manual use / debugging)

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-semscholar-bib" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_semscholar_bib__fetch.py --refs '[
  {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
  {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
  {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
]'
```

`--json, -j` — output raw JSON instead of .bib text

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [5] SYSTEM-USER prompt · 2026-06-15 22:46:36 UTC

```
<validation-feedback>
Attempt 1 failed validation.

Schema validation found 1 problem — fix ALL of them at once:
  - at `title`: 'MDL-Based Neuro-Symbolic Translation of Natural Language to First-Order Logic: A Proof-of-Concept' is too long (at most 90 characters, got 97)
Every required field must be present and every field type must match the schema.

Please use the Write tool to overwrite `.sdk_openhands_agent_struct_out.json` with corrected JSON. Do not invent new fields; match the schema you were given.
</validation-feedback>
```
