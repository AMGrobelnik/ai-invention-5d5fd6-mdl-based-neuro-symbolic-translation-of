# MDL Formulation, OpenCyc Alternatives, Fuzzy Unification for NL-to-FOL

## Summary

This research provides comprehensive implementation guidance for three core components of a neuro-symbolic NL-to-FOL translation pipeline: (1) MDL formulation for selecting among candidate translations, including exact formulas from MADIL and MML papers; (2) OpenCyc status investigation (defunct since 2017) with SUMO and simplified ontology alternatives; (3) Fuzzy unification implementation based on NLProlog's weak unification with embedding similarity, including Janus Python-Prolog interface details. The research includes computational bottleneck analysis, risk mitigation strategies, and a phased implementation roadmap. All formulas are extracted from primary sources with exact citations.

## Research Findings

Research conducted across three phases: (1) MDL Formulation: Extracted exact MDL formula L(M,E) = L(M) + L(E|M) from MADIL paper [3] and MML cost function C(h,E) = -log P(h) - log P(E|h) from Sharma et al. [5]. Found that MML outperforms MDL on unbalanced data. (2) OpenCyc Integration: Discovered OpenCyc has been defunct since March 2017 [6]. Recommended alternatives: SUMO via Owlready2 [7], DOLCE [8], WordNet [9]. Provided implementation code for SUMO-based type checking. (3) Fuzzy Unification: Extracted weak unification formula from NLProlog [10]: s1 ~θ s2 = 1/2 * (1 + cosine_similarity). Found standard embeddings are not context-conditioned [11]. Recommended concatenation approach for context. Documented Janus Python-Prolog interface [12] for implementation. Provided computational bottleneck analysis showing MDL search and embedding computation as main bottlenecks. Included risk mitigation strategies and phased implementation roadmap.

## Sources

[1] [User original request for neuro-symbolic translation pipeline](User-provided context) — Defines the goal: convert unstructured text to FOL, reason with Prolog, use LLMs for fuzzy unification. Target: ACL Knowledge Extraction track.

[2] [Reviewer Scope and Constraints](User-provided context) — Limits technical core to semantic technologies, logic programming, ILP, LLMs. Requires comparison to neural baselines, hallucination reduction measurement.

[3] [MADIL: An MDL-based Framework for Efficient Program Synthesis in the ARC Benchmark](https://arxiv.org/abs/2505.01081) — Introduces MDL-based AI framework for program synthesis. Provides exact MDL formula: L(M,E) = L(M) + L(E|M). Shows MDL search can find complex models in <1 min on single CPU.

[4] [A Tutorial Introduction to the Minimum Description Length Principle](https://homepages.cwi.nl/~paulv/course-kc/mdlintro.pdf) — Comprehensive tutorial on MDL principle. Provides theoretical foundation for model selection via compression.

[5] [Learning Logical Rules using Minimum Message Length](https://arxiv.org/abs/2508.06230) — Introduces Bayesian ILP approach using MML. Shows MML outperforms MDL on unbalanced data and few-shot learning. Provides MML cost function: C(h,E) = -log P(h) - log P(E|h).

[6] [Fare Thee Well, OpenCyc](https://www.mkbergman.com/2034/fare-thee-well-opencyc/) — Announces OpenCyc defunct since March 2017. Last version (4.0) had 239,000 concepts. Explains Cycorp retired it due to 'fragmentation' and confusion with other Cyc versions.

[7] [Owlready2 Documentation - Python Ontology Programming](https://owlready2.readthedocs.io/) — Provides Python access to OWL 2.0 ontologies including SUMO. Supports loading, modifying, saving ontologies and reasoning via HermiT.

[8] [Upper Ontology - Wikipedia](https://en.wikipedia.org/wiki/Upper_ontology) — Overview of upper ontologies including SUMO, DOLCE, OpenCyc. Discusses their role in providing general-purpose terms for domain-specific ontologies.

[9] [NLTK WordNet Howto](https://www.nltk.org/howto/wordnet.html) — Documents Python access to WordNet lexicon. WordNet can provide semantic type information as alternative to formal upper ontologies.

[10] [NLProlog: Reasoning with Weak Unification for Question Answering in Natural Language](https://arxiv.org/abs/1906.06187) — Introduces weak unification for Prolog using similarity function over pretrained embeddings. Provides exact formula: s1~θs2 = 1/2*(1 + cosine_similarity). Uses threshold λ=0.5. Achieves competitive QA results while providing interpretable proofs.

[11] [OpenAI Community: Context-Aware Embeddings](https://community.openai.com/t/is-it-possible-to-get-context-aware-embeddings/806379) — Discusses limitations of current embedding APIs - they do not support true context-conditioned embeddings where same term has different embeddings based on document context.

[12] [SWI-Prolog Python Interface (Janus)](https://www.swi-prolog.org/pldoc/package/janus.html) — Documents bi-directional interface between SWI-Prolog and Python. Enables calling Python from Prolog and vice versa. Latency ~1 μs. Supports embedding Python objects in Prolog.

## Follow-up Questions

- How does the MML approach (with explicit priors) compare to MDL for NL-to-FOL translation when training data is limited?
- What is the exact computational complexity of MDL-based translation selection with beam search, and how does it scale with document length?
- Can SUMO's type hierarchy be effectively mapped to FOL predicate signatures for semantic type checking, and what is the coverage on common NLP datasets?

---
*Generated by AI Inventor Pipeline*
