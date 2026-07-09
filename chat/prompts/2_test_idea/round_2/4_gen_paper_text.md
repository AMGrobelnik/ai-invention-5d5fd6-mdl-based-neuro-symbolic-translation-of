# gen_paper_text — test_idea

> Phase: `invention_loop` · round 2 · `gen_paper_text`
> Run: `run_YbVHazTFe3m7` — Text To Logic Pipeline
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_paper_text` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-06-15 21:52:53 UTC

````
<previous_paper>
STARTING POINT: This is your paper draft from the previous iteration.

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
</previous_paper>

<reviewer_feedback>
STEP 1 — REVIEW: A reviewer evaluated the previous paper draft above and produced this feedback.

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

<pipeline_steps>
STEP 2 — STRATEGY: The pipeline's strategy generator (gen_strat) read the reviewer feedback
and designed a new research strategy to address the critiques.

STEP 3 — PLANNING: The planner (gen_plan) turned the strategy into concrete artifact plans —
specific experiments, datasets, or research tasks to execute.

STEP 4 — EXECUTION: The executor (gen_art) ran those plans and produced the new artifacts
shown in <new_artifacts_this_iteration> below.
</pipeline_steps>

<hypothesis>
STEP 5 — HYPOTHESIS UPDATE: The hypothesis was revised based on evidence from previous iterations.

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

<all_artifacts>
FULL EVIDENCE BASE: All 5 research artifacts across all iterations.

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

--- Item 4 ---
id: art_Y5ewnwC-RqBP
type: experiment
title: Neuro-Symbolic NL-to-FOL Pipeline with MDL Selection
summary: >-
  Successfully implemented complete neuro-symbolic NL-to-FOL translation pipeline with all core components: (1) FixedNLToFOLTranslator
  with mock translation and ontology type checking, (2) MDLScorer with weighted complexity scoring and token overlap for L(text|FOL),
  (3) FuzzyPrologReasoner with lazy embedding loading and recursion-protected backward chaining, (4) NeuroSymbolicPipeline
  orchestrating the full pipeline, (5) Evaluation framework with syntactic correctness and hallucination metrics. Tested on
  9 preview examples with 100% syntactic correctness. Baseline comparison framework implemented. Known limitations: mock translation
  mode (no API key), simplified FOL output, embedding model loading can timeout.
workspace_path: >-
  /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_art/gen_art_experiment_1
out_expected_files:
- method.py
- full_method_out.json
- mini_method_out.json
- preview_method_out.json

--- Item 5 ---
id: art_V2ZukcEDTmw5
type: research
title: SUMO Integration with Owlready2 and Dynamic LLM Embeddings for NL-to-FOL
summary: >-
  This research provides comprehensive implementation guidance for two key enhancements to the neuro-symbolic NL-to-FOL translation
  pipeline: (1) SUMO Ontology Integration with Owlready2 for comprehensive type checking - including SUMO structure (25,000
  terms, 80,000 axioms), Owlready2 loading code, type checking operations, and SUMO-to-FOL type mapping scheme; (2) Dynamic
  LLM Embedding Approaches for context-conditioned similarity in fuzzy unification - including context concatenation, weighted
  embedding combination, INSTRUCTOR instruction-finetuned embeddings (SOTA on 70 datasets), and LLM hidden states approaches.
  The research also covers document chunking strategies for scaling to larger documents, and provides a concrete implementation
  roadmap for the paper's Future Work section. All findings include numbered citations, code examples, and contradicting evidence
  where applicable.
workspace_path: >-
  /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_art/gen_art_research_1
out_expected_files:
- research_out.json
</all_artifacts>

<new_artifacts_this_iteration>
NEW THIS ITERATION: These 2 artifacts were created to address the reviewer
feedback. Their findings should be the primary basis for your revisions.

summary: >-
  Successfully implemented complete neuro-symbolic NL-to-FOL translation pipeline with all core components: (1) FixedNLToFOLTranslator
  with mock translation and ontology type checking, (2) MDLScorer with weighted complexity scoring and token overlap for L(text|FOL),
  (3) FuzzyPrologReasoner with lazy embedding loading and recursion-protected backward chaining, (4) NeuroSymbolicPipeline
  orchestrating the full pipeline, (5) Evaluation framework with syntactic correctness and hallucination metrics. Tested on
  9 preview examples with 100% syntactic correctness. Baseline comparison framework implemented. Known limitations: mock translation
  mode (no API key), simplified FOL output, embedding model loading can timeout.
title: Neuro-Symbolic NL-to-FOL Pipeline with MDL Selection
id: art_Y5ewnwC-RqBP
type: experiment

summary: >-
  This research provides comprehensive implementation guidance for two key enhancements to the neuro-symbolic NL-to-FOL translation
  pipeline: (1) SUMO Ontology Integration with Owlready2 for comprehensive type checking - including SUMO structure (25,000
  terms, 80,000 axioms), Owlready2 loading code, type checking operations, and SUMO-to-FOL type mapping scheme; (2) Dynamic
  LLM Embedding Approaches for context-conditioned similarity in fuzzy unification - including context concatenation, weighted
  embedding combination, INSTRUCTOR instruction-finetuned embeddings (SOTA on 70 datasets), and LLM hidden states approaches.
  The research also covers document chunking strategies for scaling to larger documents, and provides a concrete implementation
  roadmap for the paper's Future Work section. All findings include numbered citations, code examples, and contradicting evidence
  where applicable.
title: SUMO Integration with Owlready2 and Dynamic LLM Embeddings for NL-to-FOL
id: art_V2ZukcEDTmw5
type: research
</new_artifacts_this_iteration>

<data_files>
Data files come in three sizes:
- preview_*_out.json — READ THIS to inspect the data structure
- mini_*_out.json (~3 examples) — use for prototyping/testing
- full_*_out.json (complete) — use for the final production run. NEVER open it directly (too large to read into context). Instead, extract values programmatically with shell commands (e.g. grep) or a Python script (use aii-long-running-tasks skill for scripts).
</data_files>

<task>
Write a research paper draft with LaTeX-ready text, BibTeX citations, and figure placeholders.

YOUR TURN (gen_paper_text): Revise the paper.

You are a researcher improving your paper after receiving a conference review.
Take the feedback seriously and make substantive changes, not cosmetic ones.

1. ADDRESS REVIEWER FEEDBACK: For each critique in <reviewer_feedback>, either fix the
   issue in the paper or argue convincingly why it doesn't apply. Major critiques MUST
   be resolved -- they would cause rejection if left unaddressed.
2. USE THE NEW EVIDENCE: The artifacts in <new_artifacts_this_iteration> were created
   specifically to address the reviewer's concerns. Reference their findings to
   strengthen the sections that were flagged as weak.
3. REWRITE, DON'T PATCH: Don't just append new paragraphs. Restructure and rewrite
   the sections the reviewer identified as problematic.
4. MAINTAIN CONSISTENCY: Ensure the paper aligns with the updated hypothesis.
</task>

<figure_instructions>
FIGURE FORMAT: Use [FIGURE:fig_id] markers in paper_text to indicate where each figure goes.
Then provide the full figure specs in the separate `figures` structured output array.
Each figure in the array must have an `id` matching a marker in the text. Set the `aspect_ratio`
field per figure: 21:9 for architecture / pipeline / flow-chart diagrams (the hero figure should
be one of these — place its marker near the END of the Introduction so it floats to the top of
page 2), 16:9 for comparisons / multi-panel results, 4:3 for dense charts, 1:1 for heatmaps /
confusion matrices / scatter plots.

Example in paper_text:
  "...our method achieves state-of-the-art results as shown below.\n\n[FIGURE:fig3]\n\nThe results demonstrate..."

Example in figures array (results comparison):
  {"id": "fig3", "title": "Performance Comparison", "caption": "Comparison of geometric mean query latency across optimizers.", "image_gen_detailed_description": "Grouped bar chart. X-axis: model names. Y-axis: latency (seconds, 0-5). Values: PostgreSQL=4.6s (red), Bao=2.8s (blue), RLQOpt=2.0s (green). Error bars +/-0.3-0.8. Sans-serif font, white background.", "aspect_ratio": "16:9", "summary": "Compares latency across optimizers"}

Example in figures array (architecture diagram, hero):
  {"id": "fig1", "title": "System Architecture", "caption": "End-to-end pipeline: encoder feeds latents into the planner, which queries the value head before emitting actions.", "image_gen_detailed_description": "Horizontal flow diagram, left to right. Five labeled boxes: 'Input' (gray), 'Encoder' (blue), 'Latent (z, 256-dim)' (light blue, narrow), 'Planner' (green), 'Action Head' (orange). Arrows labeled with shapes. Value head as separate green box below 'Planner', bidirectional arrow. Sans-serif font, clean white background, no 3D.", "aspect_ratio": "21:9", "summary": "Hero architecture diagram"}

CRITICAL: Before writing figure specs, look through artifact workspace output files (*_out.json)
and code to find ALL the exact values. The figure generator cannot read files — every exact number
and value MUST be in the image_gen_detailed_description.
</figure_instructions>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-paper-writing, aii-semscholar-bib.
TODO 2. LITERATURE REVIEW: Use web search tools to research the landscape — search key terms from
<hypothesis> and <all_artifacts>. Then use aii_semscholar_bib__fetch to batch-fetch real
BibTeX entries. Build a comprehensive Related Work section. Do NOT fabricate entries.
TODO 3. READ ARTIFACTS: Before writing each section, READ the relevant artifact source code, output
files, and data in the workspace. Extract concrete implementation details, technical innovations,
algorithmic specifics, and quantitative results. Do NOT write surface-level descriptions.

ARTIFACT REFERENCES: When you reference results, methodology, or findings from a specific artifact,
place an [ARTIFACT:artifact_id] marker inline. These become footnotes linking to the artifact's code
in the GitHub repository (first mention gets a footnote with URL, subsequent mentions are omitted).
Use the exact artifact ID from <all_artifacts>. Place the marker right after the claim it supports.
Example:
  "Our evaluation showed a 15% improvement over baselines [ARTIFACT:art_4f9d2c81ab37]." 
TODO 4. WRITE PAPER: Write the full paper text with [FIGURE:fig_id] markers per <figure_instructions>,
and provide the figure specs in the figures array. Cite with numeric references [1], [2], etc.
At the end of the paper text, include a full bibliography section. Do NOT compile LaTeX or generate
actual image/figure files. Your ONLY output is the structured JSON.
</todos><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "FigureSpec": {
      "description": "Figure specification \u2014 structured output from paper writing agent.\n\nThe LLM fills these as a list in PaperText.figures.\nLater converted to Figure objects for viz gen.",
      "properties": {
        "id": {
          "description": "Figure ID matching the [FIGURE:id] marker in paper_text (e.g., 'fig1')",
          "title": "Id",
          "type": "string"
        },
        "title": {
          "description": "Short descriptive figure title",
          "title": "Title",
          "type": "string"
        },
        "caption": {
          "description": "LaTeX figure caption \u2014 appears below the figure in the paper. Should describe what the figure shows and highlight key takeaways.",
          "title": "Caption",
          "type": "string"
        },
        "image_gen_detailed_description": {
          "description": "Detailed image generation prompt \u2014 axes, labels, ALL numeric values, colors, aspect ratio, layout. The image generator cannot read files; this is its ONLY input.",
          "title": "Image Gen Detailed Description",
          "type": "string"
        },
        "summary": {
          "description": "Brief summary of what this figure communicates",
          "title": "Summary",
          "type": "string"
        }
      },
      "required": [
        "id",
        "title",
        "caption",
        "image_gen_detailed_description",
        "summary"
      ],
      "title": "FigureSpec",
      "type": "object"
    }
  },
  "description": "Paper text \u2014 structured output from paper writing agent.\n\nStructured output fields (LLMPrompt + LLMStructOut):\n- title, abstract, paper_text, figures, summary\n\npaper_text contains [FIGURE:fig_id] markers for positioning.\nfigures contains the full specs as structured objects.\n\nMetadata fields (plain, set by pipeline code):\n- id",
  "properties": {
    "title": {
      "description": "Paper title - concise, descriptive, captures the main contribution",
      "title": "Title",
      "type": "string"
    },
    "abstract": {
      "description": "Paper abstract",
      "title": "Abstract",
      "type": "string"
    },
    "paper_text": {
      "description": "Full paper body text with markdown section headers (# Introduction, # Methods, # Results, # Discussion, # Conclusion). Use [FIGURE:fig_id] markers (e.g. [FIGURE:fig1]) to indicate where each figure should appear.",
      "title": "Paper Text",
      "type": "string"
    },
    "figures": {
      "description": "List of figure specifications. Each must have an id matching a [FIGURE:id] marker in paper_text.",
      "items": {
        "$ref": "#/$defs/FigureSpec"
      },
      "title": "Figures",
      "type": "array"
    },
    "summary": {
      "description": "Brief summary of the paper's main contribution and findings",
      "title": "Summary",
      "type": "string"
    }
  },
  "required": [
    "title",
    "abstract",
    "paper_text",
    "summary"
  ],
  "title": "PaperText",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/.sdk_openhands_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-06-15 21:52:53 UTC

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

### [3] SKILL-INPUT — aii-paper-writing · 2026-06-15 21:52:59 UTC

The agent loaded the **aii-paper-writing** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-paper-writing
description: Academic paper writing guidance for AI research. Covers paper structure, figure placeholders, bibliography building with Semantic Scholar, and citation rules. Does NOT cover LaTeX compilation or figure file generation — see aii-paper-to-latex for that.
---

## Technical Papers

Guidance for the standard "technical paper" format: propose a method/system/framework, evaluate it experimentally, report results. This is the main track at most CS venues (NeurIPS, ICML, ICLR, ACL, AAAI, etc.). Does NOT cover: pure theory/formal proofs, survey papers, position papers, or dataset/benchmark papers — those have different structures.

### Paper Structure

Target 6-8 pages. Use formal academic language, third person. Support claims with evidence from artifacts.

#### Rough Page Budget (8-page paper)

| Section | Pages | Notes |
|---|---|---|
| Abstract | 0.3 | Problem, approach, key result |
| Introduction | 1.0-1.5 | The most important section |
| Related Work | 0.5-1.0 | Beginning or end (see below) |
| Methods | 1.5-2.0 | Architecture fig on page 1 |
| Experiments | 1.5-2.0 | Setup + results + ablations |
| Discussion | 0.5-1.0 | Limitations go here |
| Conclusion | 0.3-0.5 | Do not repeat the abstract |
| References | 0.5-1.0 | Not counted in page limit |

**Critical rule**: A clear new technical contribution must be articulated by page 3 (quarter of the paper). If the reader doesn't know what you did by then, you've lost them.

#### Section Details

**Abstract** (150-250 words): State the problem, your approach, and the main results. Be factual and comprehensive. Do not repeat the abstract word-for-word later in the paper.

**Introduction** — Follow this 5-paragraph structure:

1. **What is the problem?** Define the task concretely.
2. **Why is it interesting and important?** Real-world impact, scale.
3. **Why is it hard?** Why do naive approaches fail?
4. **Why hasn't it been solved before?** What's wrong with prior solutions? How does yours differ?
5. **What are the key components of your approach and results?** Include specific limitations.

End with a "Summary of Contributions" subsection — bullet list of contributions with section references. This doubles as an outline, saving space.

**Related Work** — Placement decision:
- **Beginning** (Section 2): If it can be short yet detailed, or if you need a strong defensive stance against prior work early.
- **End** (before Conclusions): If comparisons require your technical content, or if it can be summarized briefly in the Introduction. Can be titled "Discussion and Related Work."

**Methods/Approach**: Every section tells a story — the story of the results, NOT the story of how you arrived at them. Use top-down description: readers should see where the material is going and be able to skip ahead. Move gory details to appendices.

**Experiments**: Setup (datasets, metrics, baselines) → main results → ablations → analysis. Every claim needs quantitative evidence.

**Discussion**: Interpret results, compare to prior work, state limitations honestly. Limitations should be specific and actionable, not vague disclaimers.

**Conclusion**: Short summarizing paragraph. Do NOT repeat material from the Abstract or Introduction. Make original claims more concrete (e.g., reference quantitative results). Include future work as bullet list — if actively pursuing follow-up, say so to mark territory.

#### Writing Quality Rules

- Define all notation/terminology before use, only once. Group global definitions in Preliminaries.
- Do NOT use nonreferential "this", "that", "these", "it". Always specify the referent. BAD: "This is important because..." GOOD: "This accuracy gap is important because..."
- Do NOT use "etc." unless remaining items are completely obvious. BAD: "We measure volatility, scalability, etc." GOOD: "We measure volatility and scalability."
- Do NOT write "for various reasons" — state the actual reasons.
- "That" is defining, "which" is nondefining. "The algorithms that are easy to implement" vs "The algorithms, which are easy to implement."
- Use italics for definitions and quotes, not for emphasis. Context alone should provide emphasis.

### Figure Format

Figures use a hybrid marker + structured array approach. ALL figures are generated by a separate pipeline step using an AI image model — your `image_gen_detailed_description` is the ONLY input that model sees. It cannot read files or access data. Do NOT generate actual image files yourself (no matplotlib, no PIL, no image generation scripts).

**In paper_text**: Place `[FIGURE:fig_id]` markers where figures should appear.

**In figures array**: Provide full specs as structured objects with these fields:
- `id` — matches the `[FIGURE:id]` marker in paper_text
- `title` — short descriptive title
- `caption` — LaTeX caption that appears below the figure in the paper
- `image_gen_detailed_description` — detailed prompt for the image generator (axes, ALL values, colors, layout)
- `summary` — brief summary of what the figure communicates

Example in paper_text:
```
...our method achieves state-of-the-art results as shown below.

[FIGURE:fig_1]

The results in Figure 1 demonstrate...
```

Example figure spec in figures array:
```json
{"id": "fig_1", "title": "Performance Comparison", "caption": "Comparison of geometric mean query latency across optimizers on JOB benchmark. RLQOpt achieves 2.3x speedup over PostgreSQL.", "image_gen_detailed_description": "Grouped bar chart. X-axis: model names. Y-axis: accuracy (0.0-1.0). Values: ModelA=0.847, ModelB=0.762, Baseline=0.531. Error bars with std: 0.02, 0.03, 0.05. Sans-serif font, white background.", "summary": "Compares accuracy of proposed methods vs baseline."}
```

Every marker in text MUST have a matching figure in the array, and vice versa.

#### Data Precision Requirement

`image_gen_detailed_description` MUST include exact numbers from artifact output files. Read the actual output files before writing figure specs.

- BAD: "Compare accuracy metrics across configurations"
- GOOD: "Grouped bar chart. X-axis: model names. Y-axis: accuracy (0.0-1.0). Values: K=3: 0.765, K=5: 0.729, Baseline: 0.121."

#### Figure vs Table Decision

Do NOT create figures for tabular data (rows/columns of text or numbers). Use `\begin{table}` in LaTeX instead. Figures are for actual visualizations only (charts, plots, diagrams).

#### Figure Placement Strategy

Be intentional with figure ordering. The architectural/method overview figure explaining the proposed approach MUST appear early — in the Introduction or at the start of Methods — so readers can immediately orient themselves. Readers skim papers top-down; if the first figure they see is a results bar chart, they have no mental model for interpreting it.

Recommended ordering:
1. **Architecture/method diagram** — Introduction or early Methods (so readers understand the approach before diving into details)
2. **Conceptual/analogy figures** — Introduction or Methods (to build intuition)
3. **Results figures** (bar charts, line plots, scatter plots) — Results section
4. **Analysis/ablation figures** — Discussion or later Results

#### Guidelines

- Plan 3-6 figures total across the paper
- Place [FIGURE:fig_id] markers INLINE where referenced in text
- Include axes, labels, ALL numeric values in figure descriptions
- Both data-driven figures (bar charts, line plots) and conceptual diagrams (architecture, flowcharts)
- Be as detailed as possible in descriptions: specify aspect ratio, preferred colors, all data values, axis labels, ranges, legend entries, and any other visual details. The more specific the description, the better the generated figure

### Bibliography with Semantic Scholar

Build `./references.bib` using the aii-semscholar-bib skill (real BibTeX from Semantic Scholar):

1. Collect DOIs, ArXiv IDs, or titles for all papers you need to cite
2. Call `aii_semscholar_bib__fetch` with the full list in one batch
3. Write the returned .bib text into `./references.bib`

Rules:
- Do NOT fabricate BibTeX entries — always fetch from Semantic Scholar
- If a paper isn't found (very recent preprint), write the entry manually as fallback
- Use `\bibliography{references}` and `\bibliographystyle{plainnat}`
- Do NOT use inline `thebibliography` environment

### Citation Format (for Research Artifacts)

When writing research with numbered citations:

1. Every factual claim MUST have a numbered citation: `[1]`, `[2]`, `[1, 3]`, etc.
2. Each source in the "sources" array MUST have an "index" field
3. The index MUST EXACTLY MATCH citation numbers in the text
4. NEVER cite a number without a matching source index
5. Example: "LLMs show 40% improvement with multi-agent collaboration [1]."
````

### [4] SKILL-INPUT — aii-semscholar-bib · 2026-06-15 21:52:59 UTC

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

### [5] SYSTEM-USER prompt · 2026-06-15 22:05:01 UTC

````
YOUR PREVIOUS SESSION WAS INTERRUPTED: A single operation exceeded the 720s message timeout. Each individual operation must complete within 720s. Do NOT mock, skip, or compromise your execution — still do the real work. Try to make operations run faster if possible. If a command genuinely takes longer than 720s, split it into sequential parts that each complete within the time limit.

Last messages before interruption:
  - [agent_response]: Now I'll write the revised paper. This is a substantively revised paper that honestly addresses all the major reviewer critiques. Let me write it section by section.
  - [agent_tool_call] file_editor: Tool: file_editor
{
  "command": "create",
  "path": "/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/paper_text.md",
  "file_text": "# MDL-Based Neuro-Symbolic Translation of Natural Language to First-Order Logic: A Proof-of-Concept\n\n## Abstract\n
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "File created successfully at: /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/paper_text.md"}], "is_error": false, "command": "create", "path": "/ai-inventor/aii_
  - [agent_response]: I've written the paper text. Now let me update the task list, create the figure specifications, and save the output JSON file. Let me first update the paper to fix the figure markers and add the proper LaTeX structure.
  - [agent_tool_call] task_tracker: Tool: task_tracker
{
  "command": "plan",
  "task_list": [
    {
      "title": "Read and follow aii-paper-writing and aii-semscholar-bib skills",
      "notes": "Loaded skills for paper structure, figure format, and bibliography building",
      "status": "done"
    },
    {
      "title": "Read NE
  - [agent_tool_result] task_tracker: Tool: task_tracker
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "Task list has been updated with 9 item(s)."}], "is_error": false, "command": "plan", "task_list": [{"title": "Read and follow aii-paper-writing and aii-semscholar-bib skills", "notes": "Loaded skills for paper s
  - [agent_response]: Now let me create the figure specifications. I need three figures: (1) architecture diagram (hero, 21:9), (2) pipeline flow diagram (21:9), and (3) results table/figure (16:9 or 4:3). Let me also update the paper text to use proper LaTeX and add the figure specs.

Let me first create the figure spec
  - [agent_tool_call] file_editor: Tool: file_editor
{
  "command": "str_replace",
  "path": "/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/paper_text.md",
  "file_text": null,
  "old_str": "# MDL-Based Neuro-Symbolic Translation of Natural Language to First-Order Logic: A Proof-of-
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No replacement was performed, old_str `# MDL-Based Neuro-Symbolic Translation of Natural Language to First-Order Logic: A Proof-of-Concept\n\n## Abstract\n\nWe present a neuro-symbolic pipeline that translates un
  - [agent_response]: Let me take a different approach and write the complete JSON output file directly, since I'm having trouble with the file_editor tool for a large replacement. Let me also create the figure specifications.
  - [agent_tool_call] file_editor: Tool: file_editor
{
  "command": "view",
  "path": "/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/paper_text.md",
  "file_text": null,
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the result of running `cat -n` on /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/paper_text.md:\n     1\t# MDL-Based Neuro-Symbolic Translation of Natural
  - [agent_think]: The paper text has been written to `paper_text.md`. Now I need to:

1. Fix the `paper_text.md` file (it has malformed LaTeX commands with backticks)
2. Create the figure specifications 
3. Write the final JSON output file

The key issues I see in the paper text:
- Has `\bibliographystyle{plainnat}` 
  - [agent_response]: I see the paper was written but has formatting issues with the LaTeX bibliography commands (they have backticks instead of being proper LaTeX). Let me now create the final output JSON with the corrected paper text and figure specifications. Let me first view more of the paper to understand its full 
  - [agent_tool_call] terminal: Tool: terminal
{
  "command": "wc -l /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/paper_text.md",
  "is_input": false,
  "timeout": null,
  "reset": false
}
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "280 /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/paper_text.md"}], "is_error": false, "command": "wc -l /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_lo
  - [agent_response]: The paper text is 280 lines. Now I need to create the final JSON output. Let me write the complete output JSON file with the paper text (fixed LaTeX), figure specifications, and all required fields.
  - [agent_tool_call] file_editor: Tool: file_editor
{
  "command": "view",
  "path": "/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/paper_text.md",
  "file_text": null,
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": [
    1,
    50
  ]
}
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the result of running `cat -n` on /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/paper_text.md:\n     1\t# MDL-Based Neuro-Symbolic Translation of Natural
  - [agent_think]: Now I understand the structure. The paper text has issues - the `\bibliography` commands have backticks in the displayed text. Let me now write the complete JSON output file. I need to:

1. Fix the paper text (remove backticks from LaTeX commands)
2. Create figure specifications
3. Write the complet

CONTINUE FOLLOWING THESE INSTRUCTIONS:

<previous_paper>
STARTING POINT: This is your paper draft from the previous iteration.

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
</previous_paper>

<reviewer_feedback>
STEP 1 — REVIEW: A reviewer evaluated the previous paper draft above and produced this feedback.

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

<pipeline_steps>
STEP 2 — STRATEGY: The pipeline's strategy generator (gen_strat) read the reviewer feedback
and designed a new research strategy to address the critiques.

STEP 3 — PLANNING: The planner (gen_plan) turned the strategy into concrete artifact plans —
specific experiments, datasets, or research tasks to execute.

STEP 4 — EXECUTION: The executor (gen_art) ran those plans and produced the new artifacts
shown in <new_artifacts_this_iteration> below.
</pipeline_steps>

<hypothesis>
STEP 5 — HYPOTHESIS UPDATE: The hypothesis was revised based on evidence from previous iterations.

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

<all_artifacts>
FULL EVIDENCE BASE: All 5 research artifacts across all iterations.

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

--- Item 4 ---
id: art_Y5ewnwC-RqBP
type: experiment
title: Neuro-Symbolic NL-to-FOL Pipeline with MDL Selection
summary: >-
  Successfully implemented complete neuro-symbolic NL-to-FOL translation pipeline with all core components: (1) FixedNLToFOLTranslator
  with mock translation and ontology type checking, (2) MDLScorer with weighted complexity scoring and token overlap for L(text|FOL),
  (3) FuzzyPrologReasoner with lazy embedding loading and recursion-protected backward chaining, (4) NeuroSymbolicPipeline
  orchestrating the full pipeline, (5) Evaluation framework with syntactic correctness and hallucination metrics. Tested on
  9 preview examples with 100% syntactic correctness. Baseline comparison framework implemented. Known limitations: mock translation
  mode (no API key), simplified FOL output, embedding model loading can timeout.
workspace_path: >-
  /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_art/gen_art_experiment_1
out_expected_files:
- method.py
- full_method_out.json
- mini_method_out.json
- preview_method_out.json

--- Item 5 ---
id: art_V2ZukcEDTmw5
type: research
title: SUMO Integration with Owlready2 and Dynamic LLM Embeddings for NL-to-FOL
summary: >-
  This research provides comprehensive implementation guidance for two key enhancements to the neuro-symbolic NL-to-FOL translation
  pipeline: (1) SUMO Ontology Integration with Owlready2 for comprehensive type checking - including SUMO structure (25,000
  terms, 80,000 axioms), Owlready2 loading code, type checking operations, and SUMO-to-FOL type mapping scheme; (2) Dynamic
  LLM Embedding Approaches for context-conditioned similarity in fuzzy unification - including context concatenation, weighted
  embedding combination, INSTRUCTOR instruction-finetuned embeddings (SOTA on 70 datasets), and LLM hidden states approaches.
  The research also covers document chunking strategies for scaling to larger documents, and provides a concrete implementation
  roadmap for the paper's Future Work section. All findings include numbered citations, code examples, and contradicting evidence
  where applicable.
workspace_path: >-
  /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_art/gen_art_research_1
out_expected_files:
- research_out.json
</all_artifacts>

<new_artifacts_this_iteration>
NEW THIS ITERATION: These 2 artifacts were created to address the reviewer
feedback. Their findings should be the primary basis for your revisions.

summary: >-
  Successfully implemented complete neuro-symbolic NL-to-FOL translation pipeline with all core components: (1) FixedNLToFOLTranslator
  with mock translation and ontology type checking, (2) MDLScorer with weighted complexity scoring and token overlap for L(text|FOL),
  (3) FuzzyPrologReasoner with lazy embedding loading and recursion-protected backward chaining, (4) NeuroSymbolicPipeline
  orchestrating the full pipeline, (5) Evaluation framework with syntactic correctness and hallucination metrics. Tested on
  9 preview examples with 100% syntactic correctness. Baseline comparison framework implemented. Known limitations: mock translation
  mode (no API key), simplified FOL output, embedding model loading can timeout.
title: Neuro-Symbolic NL-to-FOL Pipeline with MDL Selection
id: art_Y5ewnwC-RqBP
type: experiment

summary: >-
  This research provides comprehensive implementation guidance for two key enhancements to the neuro-symbolic NL-to-FOL translation
  pipeline: (1) SUMO Ontology Integration with Owlready2 for comprehensive type checking - including SUMO structure (25,000
  terms, 80,000 axioms), Owlready2 loading code, type checking operations, and SUMO-to-FOL type mapping scheme; (2) Dynamic
  LLM Embedding Approaches for context-conditioned similarity in fuzzy unification - including context concatenation, weighted
  embedding combination, INSTRUCTOR instruction-finetuned embeddings (SOTA on 70 datasets), and LLM hidden states approaches.
  The research also covers document chunking strategies for scaling to larger documents, and provides a concrete implementation
  roadmap for the paper's Future Work section. All findings include numbered citations, code examples, and contradicting evidence
  where applicable.
title: SUMO Integration with Owlready2 and Dynamic LLM Embeddings for NL-to-FOL
id: art_V2ZukcEDTmw5
type: research
</new_artifacts_this_iteration>

<data_files>
Data files come in three sizes:
- preview_*_out.json — READ THIS to inspect the data structure
- mini_*_out.json (~3 examples) — use for prototyping/testing
- full_*_out.json (complete) — use for the final production run. NEVER open it directly (too large to read into context). Instead, extract values programmatically with shell commands (e.g. grep) or a Python script (use aii-long-running-tasks skill for scripts).
</data_files>

<task>
Write a research paper draft with LaTeX-ready text, BibTeX citations, and figure placeholders.

YOUR TURN (gen_paper_text): Revise the paper.

You are a researcher improving your paper after receiving a conference review.
Take the feedback seriously and make substantive changes, not cosmetic ones.

1. ADDRESS REVIEWER FEEDBACK: For each critique in <reviewer_feedback>, either fix the
   issue in the paper or argue convincingly why it doesn't apply. Major critiques MUST
   be resolved -- they would cause rejection if left unaddressed.
2. USE THE NEW EVIDENCE: The artifacts in <new_artifacts_this_iteration> were created
   specifically to address the reviewer's concerns. Reference their findings to
   strengthen the sections that were flagged as weak.
3. REWRITE, DON'T PATCH: Don't just append new paragraphs. Restructure and rewrite
   the sections the reviewer identified as problematic.
4. MAINTAIN CONSISTENCY: Ensure the paper aligns with the updated hypothesis.
</task>

<figure_instructions>
FIGURE FORMAT: Use [FIGURE:fig_id] markers in paper_text to indicate where each figure goes.
Then provide the full figure specs in the separate `figures` structured output array.
Each figure in the array must have an `id` matching a marker in the text. Set the `aspect_ratio`
field per figure: 21:9 for architecture / pipeline / flow-chart diagrams (the hero figure should
be one of these — place its marker near the END of the Introduction so it floats to the top of
page 2), 16:9 for comparisons / multi-panel results, 4:3 for dense charts, 1:1 for heatmaps /
confusion matrices / scatter plots.

Example in paper_text:
  "...our method achieves state-of-the-art results as shown below.\n\n[FIGURE:fig3]\n\nThe results demonstrate..."

Example in figures array (results comparison):
  {"id": "fig3", "title": "Performance Comparison", "caption": "Comparison of geometric mean query latency across optimizers.", "image_gen_detailed_description": "Grouped bar chart. X-axis: model names. Y-axis: latency (seconds, 0-5). Values: PostgreSQL=4.6s (red), Bao=2.8s (blue), RLQOpt=2.0s (green). Error bars +/-0.3-0.8. Sans-serif font, white background.", "aspect_ratio": "16:9", "summary": "Compares latency across optimizers"}

Example in figures array (architecture diagram, hero):
  {"id": "fig1", "title": "System Architecture", "caption": "End-to-end pipeline: encoder feeds latents into the planner, which queries the value head before emitting actions.", "image_gen_detailed_description": "Horizontal flow diagram, left to right. Five labeled boxes: 'Input' (gray), 'Encoder' (blue), 'Latent (z, 256-dim)' (light blue, narrow), 'Planner' (green), 'Action Head' (orange). Arrows labeled with shapes. Value head as separate green box below 'Planner', bidirectional arrow. Sans-serif font, clean white background, no 3D.", "aspect_ratio": "21:9", "summary": "Hero architecture diagram"}

CRITICAL: Before writing figure specs, look through artifact workspace output files (*_out.json)
and code to find ALL the exact values. The figure generator cannot read files — every exact number
and value MUST be in the image_gen_detailed_description.
</figure_instructions>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-paper-writing, aii-semscholar-bib.
TODO 2. LITERATURE REVIEW: Use web search tools to research the landscape — search key terms from
<hypothesis> and <all_artifacts>. Then use aii_semscholar_bib__fetch to batch-fetch real
BibTeX entries. Build a comprehensive Related Work section. Do NOT fabricate entries.
TODO 3. READ ARTIFACTS: Before writing each section, READ the relevant artifact source code, output
files, and data in the workspace. Extract concrete implementation details, technical innovations,
algorithmic specifics, and quantitative results. Do NOT write surface-level descriptions.

ARTIFACT REFERENCES: When you reference results, methodology, or findings from a specific artifact,
place an [ARTIFACT:artifact_id] marker inline. These become footnotes linking to the artifact's code
in the GitHub repository (first mention gets a footnote with URL, subsequent mentions are omitted).
Use the exact artifact ID from <all_artifacts>. Place the marker right after the claim it supports.
Example:
  "Our evaluation showed a 15% improvement over baselines [ARTIFACT:art_4f9d2c81ab37]." 
TODO 4. WRITE PAPER: Write the full paper text with [FIGURE:fig_id] markers per <figure_instructions>,
and provide the figure specs in the figures array. Cite with numeric references [1], [2], etc.
At the end of the paper text, include a full bibliography section. Do NOT compile LaTeX or generate
actual image/figure files. Your ONLY output is the structured JSON.
</todos><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "FigureSpec": {
      "description": "Figure specification \u2014 structured output from paper writing agent.\n\nThe LLM fills these as a list in PaperText.figures.\nLater converted to Figure objects for viz gen.",
      "properties": {
        "id": {
          "description": "Figure ID matching the [FIGURE:id] marker in paper_text (e.g., 'fig1')",
          "title": "Id",
          "type": "string"
        },
        "title": {
          "description": "Short descriptive figure title",
          "title": "Title",
          "type": "string"
        },
        "caption": {
          "description": "LaTeX figure caption \u2014 appears below the figure in the paper. Should describe what the figure shows and highlight key takeaways.",
          "title": "Caption",
          "type": "string"
        },
        "image_gen_detailed_description": {
          "description": "Detailed image generation prompt \u2014 axes, labels, ALL numeric values, colors, aspect ratio, layout. The image generator cannot read files; this is its ONLY input.",
          "title": "Image Gen Detailed Description",
          "type": "string"
        },
        "summary": {
          "description": "Brief summary of what this figure communicates",
          "title": "Summary",
          "type": "string"
        }
      },
      "required": [
        "id",
        "title",
        "caption",
        "image_gen_detailed_description",
        "summary"
      ],
      "title": "FigureSpec",
      "type": "object"
    }
  },
  "description": "Paper text \u2014 structured output from paper writing agent.\n\nStructured output fields (LLMPrompt + LLMStructOut):\n- title, abstract, paper_text, figures, summary\n\npaper_text contains [FIGURE:fig_id] markers for positioning.\nfigures contains the full specs as structured objects.\n\nMetadata fields (plain, set by pipeline code):\n- id",
  "properties": {
    "title": {
      "description": "Paper title - concise, descriptive, captures the main contribution",
      "title": "Title",
      "type": "string"
    },
    "abstract": {
      "description": "Paper abstract",
      "title": "Abstract",
      "type": "string"
    },
    "paper_text": {
      "description": "Full paper body text with markdown section headers (# Introduction, # Methods, # Results, # Discussion, # Conclusion). Use [FIGURE:fig_id] markers (e.g. [FIGURE:fig1]) to indicate where each figure should appear.",
      "title": "Paper Text",
      "type": "string"
    },
    "figures": {
      "description": "List of figure specifications. Each must have an id matching a [FIGURE:id] marker in paper_text.",
      "items": {
        "$ref": "#/$defs/FigureSpec"
      },
      "title": "Figures",
      "type": "array"
    },
    "summary": {
      "description": "Brief summary of the paper's main contribution and findings",
      "title": "Summary",
      "type": "string"
    }
  },
  "required": [
    "title",
    "abstract",
    "paper_text",
    "summary"
  ],
  "title": "PaperText",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/.sdk_openhands_agent_struct_out.json`.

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
````
