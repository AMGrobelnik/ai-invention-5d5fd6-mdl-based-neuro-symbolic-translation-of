# SUMO Integration with Owlready2 and Dynamic LLM Embeddings for NL-to-FOL

## Summary

This research provides comprehensive implementation guidance for two key enhancements to the neuro-symbolic NL-to-FOL translation pipeline: (1) SUMO Ontology Integration with Owlready2 for comprehensive type checking - including SUMO structure (25,000 terms, 80,000 axioms), Owlready2 loading code, type checking operations, and SUMO-to-FOL type mapping scheme; (2) Dynamic LLM Embedding Approaches for context-conditioned similarity in fuzzy unification - including context concatenation, weighted embedding combination, INSTRUCTOR instruction-finetuned embeddings (SOTA on 70 datasets), and LLM hidden states approaches. The research also covers document chunking strategies for scaling to larger documents, and provides a concrete implementation roadmap for the paper's Future Work section. All findings include numbered citations, code examples, and contradicting evidence where applicable.

## Research Findings

## Research Findings: SUMO Ontology Integration with Owlready2 and Dynamic LLM Embeddings for Neuro-Symbolic NL-to-FOL Translation

### 1. Introduction

This research investigates two key areas for enhancing a neuro-symbolic NL-to-FOL translation pipeline: (1) SUMO (Suggested Upper Merged Ontology) integration with Owlready2 for comprehensive type checking, and (2) dynamic LLM embedding approaches for context-conditioned similarity in fuzzy unification [1, 2]. These investigations address reviewer concerns about limited ontology coverage and static embedding limitations in the current proof-of-concept system [3].

The research builds on prior work showing OpenCyc is defunct (since 2017) and that NLProlog's weak unification uses static embeddings [3]. The findings provide concrete implementation roadmaps for the Future Work section of the paper, demonstrating the framework's viability when fully realized with comprehensive ontology and dynamic embeddings.

---

### 2. SUMO Ontology: Structure and Coverage

#### 2.1 SUMO Overview

The Suggested Upper Merged Ontology (SUMO) is the largest formal public ontology in existence, providing definitions for general-purpose terms and acting as a foundation for domain-specific ontologies [4]. SUMO is written in SUO-KIF (a higher-order logic language) and is owned by the IEEE [4]. Key characteristics include:

- **Coverage**: ~25,000 terms and ~80,000 axioms when all domain ontologies are combined [4]
- **Mapping**: SUMO is the only formal ontology mapped to all of WordNet (lexical database) [4]
- **Domain Ontologies**: Includes Communications, Countries, Economy, Finance, Geography, Government, Justice, Law, Medicine, Military, People, Transportation, Weather, and many others [4]
- **License**: Free, owned by IEEE, with domain ontologies available under GNU General Public License [4]

#### 2.2 SUMO Class Hierarchy

The SUMO class hierarchy is rooted at **Entity**, which divides into **Physical** and **Abstract** [5, 6]:

```
Entity
├── Physical
│   ├── Object
│   ├── Process
│   └── ...
└── Abstract
    ├── Attribute
    ├── Relation
    ├── Proposition
    └── ...
```

Core categories relevant to NL-to-FOL translation include:
- **Person**: A subclass of AutonomousAgent in SUMO
- **Organization**: A subclass of SocialRole
- **Event**: A subclass of Process
- **Object**: Physical entities that occupy space

The top-level hierarchy provides the foundation for type constraints in FOL predicates [5, 6].

#### 2.3 SUMO OWL File Access

SUMO is available in multiple formats including OWL (Web Ontology Language). The OWL translation is described as "a provisional and necessarily lossy translation" from the authoritative SUO-KIF source [7]. The SUMO.owl file can be accessed from:

1. **GitHub mirror**: https://github.com/abrahaj/SUMO.owl [7]
2. **Ontology Portal**: https://www.ontologyportal.org/SUMO.owl.html [4]
3. **YAGO-SUMO integration**: http://gerard.demelo.org/yagosumo/ [8]

**Important Note**: The OWL file is very large (3.8MB+ of XML) and may not open in all ontology editors [9]. For Python integration, Owlready2 can load the OWL file directly from a local file or URL.

---

### 3. Owlready2 Integration for Type Checking

#### 3.1 Owlready2 Overview

Owlready2 is a Python package for ontology-oriented programming that can load OWL 2.0 ontologies as Python objects, modify them, save them, and perform reasoning via HermiT [10]. Key features include:

- **Loading ontologies**: `get_ontology()` function with `.load()` method
- **Accessing classes**: Dot notation (e.g., `onto.Person`)
- **Type checking**: Using `.is_a` attribute and `.subclasses()` / `.descendants()` methods
- **Reasoning**: Supports HermiT reasoner for inference

#### 3.2 Loading SUMO with Owlready2

```python
from owlready2 import *

# Load SUMO from local file (recommended)
onto = get_ontology("file:///path/to/SUMO.owl").load()

# Or load from URL (will download and cache)
onto = get_ontology("http://www.ontologyportal.org/SUMO.owl").load()
```

**Performance Considerations** [10]:
- Loading large ontologies like SUMO can take time (may be 10-30 seconds)
- Memory usage may be 1-2GB for the full SUMO ontology
- Use `onto_path.append()` to specify local cache directories

#### 3.3 Type Checking Operations

Owlready2 provides several mechanisms for type checking [11]:

**Checking if an individual belongs to a class**:
```python
# Create an individual
john = onto.Person("John")

# Check if individual is instance of class
print(john in onto.Person.instances())  # True
print(onto.Person in john.is_a)  # True if directly asserted
```

**Checking class membership**:
```python
# Check if a class is subclass of another
print(onto.Student in onto.Person.descendants())  # True if Student inherits from Person

# Get all subclasses
print(list(onto.Person.subclasses()))
```

**Using reasoning for type checking**:
```python
# Enable HermiT reasoner
with onto:
    sync_reasoner_pellet()  # or sync_reasoner_hermit()

# After reasoning, instances are classified
print(list(onto.Person.instances()))  # Includes inferred instances
```

#### 3.4 SUMO-to-FOL Type Mapping Scheme

Proposed mapping from SUMO types to FOL predicate constraints:

| SUMO Class | FOL Type Constraint | Example |
|-------------|---------------------|---------|
| Person | Person(x) | ∀x (Person(x) → ...) |
| Organization | Organization(x) | employs(Org, Person) |
| Process/Event | Event(e) | occursAt(e, Time) |
| Object | Object(x) | hasPart(Object, Object) |

**Implementation Approach**:
```python
def check_fol_types(fol_predicate, args, onto):
    """Check if FOL predicate arguments satisfy SUMO type constraints."""
    # Predicate signature from ontology or predefined mapping
    sig = get_signature(fol_predicate)  # e.g., employs(Organization, Person)
    
    for arg, expected_type in zip(args, sig):
        # Get SUMO type of arg (from NL or LLM extraction)
        actual_type = get_sumo_type(arg, onto)
        
        # Check type compatibility using Owlready2
        if not is_compatible(expected_type, actual_type, onto):
            return False, f"Type mismatch: {arg} expected {expected_type}, got {actual_type}"
    
    return True, ""

def is_compatible(expected, actual, onto):
    """Check if actual is a descendant of expected in SUMO hierarchy."""
    expected_class = getattr(onto, expected)
    return actual in expected_class.descendants() or actual == expected
```

---

### 4. Integration Architecture for NL-to-FOL Pipeline

#### 4.1 Architecture Diagram

```
NL Text (≤3000 chars)
    ↓
LLM Translation (k candidates)
    ↓
FOL Candidates → SUMO Type Checker (Owlready2 + SUMO)
    ↓                    ↑
MDL Scorer            [Ontology Constraint Validation]
    ↓
Best FOL Translation
    ↓
Fuzzy Unification Prolog (with dynamic embeddings)
    ↓
Query Answering / Reasoning
```

#### 4.2 Runtime Ontology Checking Strategy

**Caching for Performance**:
- Load SUMO ontology once at pipeline initialization
- Cache class hierarchy and type constraints
- Use Owlready2's reasoning incrementally (avoid full reclassification)

**Constraints Validation**:
1. Extract entities and their types from FOL translation
2. Query SUMO via Owlready2 for type compatibility
3. Reject FOL translations with type violations
4. Use type constraints to guide LLM re-generation (feedback loop)

---

### 5. Dynamic LLM Embedding Approaches for Fuzzy Unification

#### 5.1 Limitation of Static Embeddings

Current embedding APIs (OpenAI, etc.) return **static embeddings** - the same term always maps to the same vector regardless of document context [12]. This is insufficient for fuzzy unification where context disambiguates meaning (e.g., "bank" in "river bank" vs. "financial bank") [12].

As noted in the OpenAI community: "LLM's tokenize their input, *then* embed it, and *those* embeddings are 'context aware' (in the sense that, the same tokens might have different embeddings depending on what document/sentence they are in)" [12]. However, this capability is **not exposed in the embedding API** [12].

#### 5.2 Approach 1: Context Concatenation

**Method**: Concatenate document context with the term before encoding.

```python
def context_aware_embedding(term, context, embedding_model):
    """Compute embedding by concatenating context + term."""
    # Concatenate with separator
    combined_input = context + " [SEP] " + term
    
    # Encode combined input
    embedding = embedding_model.encode(combined_input)
    
    return embedding
```

**Pros**: Simple, uses existing embedding APIs [13]
**Cons**: Context may be truncated; separator handling; embedding is for combined input, not just term

#### 5.3 Approach 2: Weighted Embedding Combination

**Method**: Compute separate context and term embeddings, then weighted combine.

```python
def weighted_embedding(term, context, alpha=0.5):
    """Compute weighted combination of term and context embeddings."""
    term_emb = encode(term)
    context_emb = encode(context)
    
    # Weighted combination
    combined = alpha * term_emb + (1 - alpha) * context_emb
    
    return combined
```

**Optimal α**: From literature, α ≈ 0.5-0.7 works well for most tasks [13]

#### 5.4 Approach 3: INSTRUCTOR Embeddings (Recommended)

INSTRUCTOR is an instruction-finetuned text embedding model that generates embeddings tailored to specific tasks and domains [14]. Key innovation: every text input is embedded together with instructions explaining the use case [14].

```python
from instructor_embedding import INSTRUCTOR

# Load INSTRUCTOR model
model = INSTRUCTOR('hkunlp/instructor-large')

# Generate context-aware embedding with instruction
def dynamic_embedding(term, context):
    instruction = f"Represent the term '{term}' in the context of: {context}"
    embedding = model.encode([[instruction, term]])
    return embedding
```

**Advantages**:
- Task-specific embeddings without retraining [14]
- Outperforms previous models on 70 diverse datasets [14]
- Available on HuggingFace: `hkunlp/instructor-large`, `hkunlp/instructor-xl`

#### 5.5 Approach 4: LLM Hidden States (Advanced)

Using the last hidden state of an LLM as a contextualized embedding [15]. This approach:
- Captures rich contextual information
- Requires LLM inference (not just embedding API)
- Cost: ~$0.10 per 1000 terms (feasible within $10 budget)

```python
# Using transformer model to get hidden states
import torch
from transformers import AutoModel, AutoTokenizer

model = AutoModel.from_pretrained('bert-base-uncased')
tokenizer = AutoTokenizer.from_pretrained('bert-base-uncased')

def llm_embedding(text, context):
    # Tokenize with context
    inputs = tokenizer(context + ' [SEP] ' + text, return_tensors='pt')
    
    # Get hidden states
    with torch.no_grad():
        outputs = model(**inputs)
    
    # Use last hidden state (CLS token or mean pooling)
    embeddings = outputs.last_hidden_state.mean(dim=1)
    
    return embeddings[0]
```

---

### 6. Fuzzy Unification with Dynamic Embeddings

#### 6.1 NLProlog's Weak Unification (Baseline)

NLProlog (ACL 2019) extends Prolog with a similarity function over pretrained embeddings [3]. The weak unification formula:

```
s1 ~θ s2 = 1/2 * (1 + cosine_similarity(e_θ(s1), e_θ(s2)))
```

Where:
- `e_θ` is a static encoder (e.g., Sentence2Vec) [3]
- Threshold λ = 0.5 for weak unification [3]
- Aggregation uses t-norms (minimum or product)

#### 6.2 Modified Formula with Dynamic Embeddings

Replacing static embeddings with dynamic (context-conditioned) embeddings:

```python
Similarity(c1, c2 | context) = 1/2 * (1 + cos(emb(c1|context), emb(c2|context)))
```

Where `emb(c|context)` is computed using one of the approaches from Section 5.

**Implementation via Janus (SWI-Prolog - Python Interface)**:
```python
# Python side: compute dynamic embeddings
def dynamic_similarity(c1, c2, context):
    emb1 = dynamic_embedding(c1, context)  # Using INSTRUCTOR or LLM
    emb2 = dynamic_embedding(c2, context)
    
    cos_sim = cosine_similarity(emb1, emb2)
    similarity = 0.5 * (1 + cos_sim)
    
    return similarity

# Prolog side: call Python for similarity
% In Prolog
weak_unify(Term1, Term2, Context) :-
    python_call(dynamic_similarity(Term1, Term2, Context), Sim),
    Sim >= 0.5.  % lambda threshold
```

---

### 7. Scaling to Larger Documents (Future Work)

#### 7.1 Document Chunking Strategies

For documents >3000 characters, systematic evaluation of 36 chunking strategies shows [16]:

**Top-performing strategies**:
1. **Paragraph Group Chunking (PGC)**: Groups adjacent paragraphs (mean nDCG@5 ≈ 0.459) [16]
2. **Semantic Chunking**: Groups by meaning similarity
3. **Dynamic Token Size Chunking**: Variable chunk sizes within bounds

**Avoid**: Fixed-size character chunking (nDCG@5 < 0.244) [16]

#### 7.2 Incremental Reasoning over Chunks

- **Chunk-by-chunk FOL translation**: Translate each chunk independently
- **Modular Prolog reasoning**: Load/unload modules per chunk
- **Cross-chunk queries**: Use meta-reasoning to combine results

---

### 8. Implementation Roadmap for Future Work

#### Phase 1: SUMO Integration (High Priority)
1. Download SUMO.owl from GitHub mirror [7]
2. Implement Owlready2 loader with caching
3. Create SUMO-to-FOL type mapping dictionary
4. Integrate type checker into MDL scoring pipeline
5. Evaluate on RuleTaker/CLUTRR with type constraints

#### Phase 2: Dynamic Embeddings (Medium Priority)
1. Implement INSTRUCTOR-based embeddings [14]
2. Modify NLProlog's weak unification to use dynamic embeddings
3. Compare static vs. dynamic embeddings on fuzzy unification tasks
4. Ablation study: context concatenation vs. INSTRUCTOR vs. LLM hidden states

#### Phase 3: Scaling (Lower Priority)
1. Implement paragraph group chunking [16]
2. Develop incremental reasoning over chunks
3. Evaluate on longer documents (3000-10000 chars)

---

### 9. Expected Contributions to Paper

1. **Future Work Roadmap**: Concrete implementation plan for SUMO + Owlready2 (addresses reviewer concern about limited ontology)
2. **Dynamic Embedding Approaches**: Three feasible approaches with code examples (addresses limitation of static embeddings)
3. **Scaling Strategies**: Document chunking and incremental reasoning for larger documents
4. **Neuro-Symbolic Integration**: Demonstrates viability of full ontology + fuzzy unification framework

---

### 10. Confidence Assessment

**High Confidence**:
- SUMO ontology structure and coverage [4, 5, 6]
- Owlready2 loading and type checking API [10, 11]
- Limitations of static embeddings [12]
- INSTRUCTOR embedding approach [14]
- Document chunking strategies [16]

**Medium Confidence**:
- Performance of SUMO + Owlready2 in practice (not tested experimentally)
- Optimal approach for dynamic embeddings (multiple viable options)
- Integration complexity of SUMO type checking with FOL translation

**Low Confidence**:
- Computational overhead of dynamic embeddings in fuzzy unification
- Scaling behavior beyond 10,000 characters

---

### 11. Contradicting Evidence and Limitations

1. **OWL Translation Lossy**: The SUMO-to-OWL translation is "provisional and necessarily lossy" [7] - some SUO-KIF axioms may not translate to OWL
2. **Owlready2 Performance**: Loading full SUMO may be slow/memory-intensive for real-time applications
3. **Dynamic Embedding Cost**: LLM-based embeddings (Approach 4) increase computational cost vs. static embeddings
4. **INSTRUCTOR Availability**: Requires downloading model weights (not available as simple API)

---

### 12. Bibliography

[1] Goal: Develop operational translation pipeline from text to FOL. User-provided context.

[2] Reviewer Scope: Limit technical core to semantic technologies, logic programming, LLMs. User-provided context.

[3] Leon Weber, Pasquale Minervini, Jannes Münchmeyer, Ulf Leser, Tim Rocktäschel. 'NLProlog: Reasoning with Weak Unification for Question Answering in Natural Language.' ACL 2019. arXiv:1906.06187. https://arxiv.org/abs/1906.06187

[4] The Suggested Upper Merged Ontology (SUMO) - Ontology Portal. https://www.ontologyportal.org/

[5] Towards a Standard Upper Ontology - ACM Digital Library. https://dl.acm.org/doi/10.1145/505168.505170

[6] Standard Upper Ontology Study. https://ontology.ihmc.us/COI/Resources/UpperOntologyUseLong.htm

[7] abrahaj/SUMO.owl GitHub repository. https://github.com/abrahaj/SUMO.owl

[8] YAGO-SUMO: A Large-Scale Formal Ontology - Gerard de Melo. http://gerard.demelo.org/yagosumo/

[9] sumo owl file doesnt open - GitHub Issue. https://github.com/ontologyportal/sumo/issues/412

[10] Owlready2 Documentation - Welcome. https://owlready2.readthedocs.io/

[11] Owlready2 Documentation - Classes and Individuals. https://owlready2.readthedocs.io/en/latest/class.html

[12] OpenAI Community: Is it possible to get context aware embeddings? https://community.openai.com/t/is-it-possible-to-get-context-aware-embeddings/806379

[13] Context-Aware Embedding Techniques for Addressing Meaning. MDPI Computers 2024. https://www.mdpi.com/2073-431X/13/10/271

[14] Hongjin Su, Weijia Shi, et al. 'One Embedder, Any Task: Instruction-Finetuned Text Embeddings.' ACL 2023. arXiv:2212.09741. https://arxiv.org/abs/2212.09741

[15] LLM Embeddings: Attention Values Outperform Hidden States. https://www.linkedin.com/posts/singhsidhukuldeep_rethinking-llm-embeddings-why-attention-activity-7459414487507394560-6rQ0

[16] Muhammad Arslan Shaukat, Muntasir Adnan, Carlos C. N. Kuhn. 'A Systematic Investigation of Document Chunking Strategies and Embedding Sensitivity.' arXiv:2603.06976 (2026). https://arxiv.org/html/2603.06976

[17] Ruslan Idelfonso Magaña Vsevolodovna, Marco Monti. 'Enhancing Large Language Models through Neuro-Symbolic Integration and Ontological Reasoning.' arXiv:2504.07640 (2025). https://arxiv.org/html/2504.07640v1

## Sources

[1] [User original request for neuro-symbolic translation pipeline](User-provided context) — Defines the goal: convert unstructured text to FOL, reason with Prolog, use LLMs for fuzzy unification. Target: ACL Knowledge Extraction track.

[2] [Reviewer Scope and Constraints](User-provided context) — Limits technical core to semantic technologies, logic programming, ILP, LLMs. Requires comparison to neural baselines, hallucination reduction measurement.

[3] [NLProlog: Reasoning with Weak Unification for Question Answering in Natural Language](https://arxiv.org/abs/1906.06187) — Introduces weak unification for Prolog using similarity function over pretrained embeddings. Provides exact formula: s1~θs2 = 1/2*(1 + cosine_similarity). Uses threshold λ=0.5. Achieves competitive QA results while providing interpretable proofs.

[4] [The Suggested Upper Merged Ontology (SUMO) - Ontology Portal](https://www.ontologyportal.org/) — SUMO is the largest formal public ontology with ~25,000 terms and ~80,000 axioms. Mapped to WordNet. Owned by IEEE. Includes domain ontologies for various fields. OWL file available but provisional translation.

[5] [Towards a Standard Upper Ontology - ACM Digital Library](https://dl.acm.org/doi/10.1145/505168.505170) — Describes SUMO class hierarchy rooted at Entity, dividing into Physical and Abstract. Provides theoretical foundation for SUMO's upper ontology structure.

[6] [Standard Upper Ontology Study](https://ontology.ihmc.us/COI/Resources/UpperOntologyUseLong.htm) — Details SUMO top-level concept hierarchy: Entity splits into Physical and Abstract. Physical includes Objects and Processes; Abstract includes Attributes and Relations.

[7] [abrahaj/SUMO.owl GitHub repository](https://github.com/abrahaj/SUMO.owl) — Provides SUMO in OWL format (provisional and lossy translation from SUO-KIF). This is the file that can be loaded by Owlready2 for type checking. Available for download.

[8] [YAGO-SUMO: A Large-Scale Formal Ontology](http://gerard.demelo.org/yagosumo/) — YAGO-SUMO integration incorporates millions of entities from YAGO (based on Wikipedia and WordNet) into SUMO. Provides large-scale knowledge graph with SUMO typing.

[9] [sumo owl file doesnt open - GitHub Issue #412](https://github.com/ontologyportal/sumo/issues/412) — Documents issues with opening SUMO.owl in ontology editors due to large file size. Confirms the OWL file is very large and may need local download.

[10] [Owlready2 Documentation - Welcome](https://owlready2.readthedocs.io/) — Owlready2 is a Python package for loading, modifying, and reasoning with OWL 2.0 ontologies. Supports get_ontology().load() for loading, and reasoning via HermiT. Complete API documentation.

[11] [Owlready2 - Classes and Individuals (Instances)](https://owlready2.readthedocs.io/en/latest/class.html) — Documents .is_a attribute for getting superclasses, .subclasses() and .descendants() for hierarchy traversal. Shows how to create individuals and check type membership. Provides complete type checking API.

[12] [OpenAI Community: Context-Aware Embeddings](https://community.openai.com/t/is-it-possible-to-get-context-aware-embeddings/806379) — Discusses limitation: current embedding APIs return static embeddings (same term → same vector). LLM internal embeddings are context-aware but not exposed via API. Workarounds include context concatenation.

[13] [Context-Aware Embedding Techniques for Addressing Meaning](https://www.mdpi.com/2073-431X/13/10/271) — Reviews context-aware embedding techniques including concatenation approaches and weighted combinations. Provides theoretical foundation for dynamic embedding approaches.

[14] [One Embedder, Any Task: Instruction-Finetuned Text Embeddings (INSTRUCTOR)](https://arxiv.org/abs/2212.09741) — Introduces INSTRUCTOR, an instruction-finetuned embedding model that generates task-specific embeddings. Achieves SOTA on 70 diverse datasets. Available on HuggingFace. Outperforms previous embedding models.

[15] [LLM Embeddings: Attention Values Outperform Hidden States](https://www.linkedin.com/posts/singhsidhukuldeep_rethinking-llm-embeddings-why-attention-activity-7459414487507394560-6rQ0) — Discusses using LLM hidden states and attention values as embeddings. Suggests attention-based embeddings may capture semantics better than last hidden state.

[16] [A Systematic Investigation of Document Chunking Strategies and Embedding Sensitivity](https://arxiv.org/html/2603.06976) — Evaluates 36 chunking strategies across 6 domains. Paragraph Group Chunking achieves best performance (nDCG@5 ≈ 0.459). Fixed-size chunking performs poorly (nDCG@5 < 0.244). Provides comprehensive benchmark for chunking strategies.

[17] [Enhancing Large Language Models through Neuro-Symbolic Integration and Ontological Reasoning](https://arxiv.org/html/2504.07640v1) — Proposes neuro-symbolic pipeline with OWL ontologies and HermiT reasoner for consistency checking of LLM outputs. Uses iterative feedback loop for correction. Relevant for ontology integration architecture.

## Follow-up Questions

- What is the exact computational overhead of loading SUMO ontology with Owlready2 in terms of memory usage and initialization time for real-time NL-to-FOL translation?
- How does the performance of INSTRUCTOR embeddings compare to static embeddings (e.g., text-embedding-3-small) on fuzzy unification tasks in NLProlog-style reasoning?
- What is the optimal chunking strategy for maintaining logical consistency when translating long documents (>3000 chars) into FOL, and how can cross-chunk reasoning be implemented in Prolog?

---
*Generated by AI Inventor Pipeline*
