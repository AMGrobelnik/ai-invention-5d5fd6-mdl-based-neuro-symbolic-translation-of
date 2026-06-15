import json
import sys
from collections import defaultdict
sys.path.insert(0, '.')
from method import *

# Load data  
with open('/ai-inventor/aii_data/runs/run_YbVHazTFe3m7/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/full_data_out.json') as f:
    data = json.load(f)

all_examples = []
for dataset in data.get('datasets', []):
    all_examples.extend(dataset.get('examples', []))

print(f"Total examples available: {len(all_examples)}")

# Run evaluation per dataset
datasets_to_eval = ['folio', 'ruletaker', 'clutrr']
max_per_dataset = 50

for ds_name in datasets_to_eval:
    # Filter examples for this dataset
    ds_examples = [e for e in all_examples if e.get('metadata_dataset') == ds_name]
    test_examples = ds_examples[:max_per_dataset]
    
    print(f"\n=== Evaluating {ds_name} ({len(test_examples)} examples) ===")
    
    pipeline = NeuroSymbolicPipeline()
    results = evaluate_pipeline(test_examples, pipeline, max_examples=len(test_examples))
    
    print(f"  syntactic_correctness: {results.get('syntactic_correctness', 'N/A')}")
    print(f"  hallucination_rate: {results.get('hallucination_rate', 'N/A')}")
    print(f"  per_example count: {len(results.get('per_example', []))}")
    
    # Show MDL score distribution
    mdl_scores = [e.get('mdl_score') for e in results.get('per_example', []) if e.get('mdl_score')]
    if mdl_scores:
        avg_mdl = sum(mdl_scores) / len(mdl_scores)
        print(f"  avg_mdl_score: {avg_mdl:.1f}")
