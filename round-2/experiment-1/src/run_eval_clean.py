import json
import sys
from collections import defaultdict
sys.path.insert(0, '.')
from method import *

# Load data  
with open('/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/full_data_out.json') as f:
    data = json.load(f)

examples = []
for dataset in data.get('datasets', []):
    examples.extend(dataset.get('examples', []))

print(f"Total examples: {len(examples)}")

# Run on 100 examples with MDL selection
pipeline = NeuroSymbolicPipeline()
results = evaluate_pipeline(examples, pipeline, max_examples=100)

# Print aggregate results
print("\n=== AGGREGATE RESULTS (100 examples) ===")
for k, v in results.items():
    if k != 'per_example':
        print(f"  {k}: {v}")

# Per-dataset breakdown
dataset_results = defaultdict(lambda: {'syntax': [], 'mdl_scores': []})
for ex in results.get('per_example', []):
    ds = ex['dataset']
    dataset_results[ds]['syntax'].append(ex.get('syntax_ok', False))
    if ex.get('mdl_score'):
        dataset_results[ds]['mdl_scores'].append(ex['mdl_score'])

print("\n=== PER-DATASET SYNTAX RESULTS ===")
for ds, vals in dataset_results.items():
    syntax_rate = sum(vals['syntax']) / len(vals['syntax']) if vals['syntax'] else 0
    avg_mdl = sum(vals['mdl_scores']) / len(vals['mdl_scores']) if vals['mdl_scores'] else 0
    print(f"  {ds}: syntactic_correctness={syntax_rate:.2f} ({len(vals['syntax'])} examples), avg_mdl={avg_mdl:.1f}")
