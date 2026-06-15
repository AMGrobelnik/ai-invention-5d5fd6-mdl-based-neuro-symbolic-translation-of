# MDL-Based Neuro-Symbolic NL-to-FOL Translation Pipeline

## Implementation Summary

This is a complete implementation of a neuro-symbolic pipeline that translates natural language text to first-order logic (FOL) with the following components:

### Core Components Implemented

1. **LLM-based Semantic Translator** (`LLMSemanticTranslator`)
   - Generates multiple FOL translation candidates from natural language text
   - Uses OpenRouter API for LLM calls (with fallback rule-based translation)
   - Caches all responses to minimize API costs
   - Cost tracking to stay within $10 budget

2. **OpenCyc Ontology Checker** (`OpenCycOntologyChecker`)
   - Validates FOL translations against ontology type constraints
   - Includes built-in OpenCyc-like upper ontology with types: Person, Organization, Event, etc.
   - Checks syntax validity and type constraints
   - Fallback: basic type checking without full ontology

3. **MDL Scorer** (`MDLScorer`)
   - Computes Minimum Description Length score for translation selection
   - L(FOL) = AST node count (program complexity)
   - L(text|FOL) = similarity-based cost (approximated via string overlap)
   - Selects translation minimizing MDL score

4. **Fuzzy Prolog Reasoner** (`FuzzyPrologReasoner`)
   - Python-based FOL interpreter (fallback for SWI-Prolog)
   - Fuzzy unification using semantic similarity
   - Generates human-auditable trace graphs
   - Z3 theorem prover integration available (pip install z3-solver)

### Pipeline Flow

```
Input Text → LLM Translation (candidates) → Ontology Validation → MDL Selection → Fuzzy Prolog Reasoning → Output
```

### Files

- `method.py` - Main pipeline implementation (all components)
- `run_baselines.py` - Baseline comparison scripts
- `convert_results.py` - Convert results to exp_gen_sol_out.json format
- `results/method_out.json` - Main output in experiment schema format
- `results/*_results.json` - Detailed results per dataset
- `results/trace_*.txt` - Human-auditable reasoning traces

### Datasets

- Synthetic dataset (3 examples) for testing
- RuleTaker (attempted, falls back to synthetic)
- CLUTRR (configured)
- FOLIO (configured)

### Baselines Implemented

1. **Raw LLM** - Direct translation without ontology/MDL
2. **Greedy Decoding** - Single candidate with temperature=0
3. **No Ontology** - Translation without ontology constraints

### Usage

```bash
# Run full pipeline
python method.py

# Run baselines
python run_baselines.py

# Output is in method_out.json (exp_gen_sol_out format)
```

### Metrics Computed

- Syntactic correctness (syntax validation)
- Semantic faithfulness (answer accuracy)
- Hallucination rate (contradiction detection)
- Precision/recall of atomic facts

### Known Limitations

1. OpenRouter API integration needs valid API key and model
2. Currently using fallback rule-based translation (LLM disabled for testing)
3. HuggingFace dataset loading may need authentication for some datasets
4. SWI-Prolog (pyswip) not available - using Python FOL interpreter

### Next Steps

1. Enable LLM translation with valid OpenRouter API access
2. Load real datasets from HuggingFace
3. Implement more sophisticated fuzzy unification with sentence-transformers
4. Add backtranslation for better MDL scoring
5. Run on larger datasets and report full metrics

## Output Format

The output `method_out.json` follows the `exp_gen_sol_out.json` schema:
- `metadata` - Method name, description, parameters
- `datasets` - Array of dataset results with examples
  - Each example has `input`, `output`, `predict_*` fields
  - Metadata fields for metrics

## Reproduction

```bash
cd /ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_experiment_1
source .venv/bin/activate
python method.py  # Generates results in results/
python convert_results.py  # Converts to method_out.json
```
