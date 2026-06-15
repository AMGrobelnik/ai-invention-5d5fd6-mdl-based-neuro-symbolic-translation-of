"""
Convert pipeline results to exp_gen_sol_out.json format.
"""
import json
from pathlib import Path

def convert_to_exp_gen_sol_out(results_dir: str, output_file: str):
    """Convert results to the expected experiment output format."""
    
    results_path = Path(results_dir)
    
    # Load all result files
    datasets = []
    
    for result_file in results_path.glob("*_results.json"):
        dataset_name = result_file.stem.replace("_results", "")
        
        with open(result_file, 'r') as f:
            results = json.load(f)
        
        examples = []
        for result in results:
            example = {
                "input": result["original_text"],
                "output": result["selected_fol"],
                "predict_our_method": result["selected_fol"],
                "metadata_syntax_valid": str(result["ontology_validation"].get("syntax_valid", False)),
                "metadata_type_check": str(result["ontology_validation"].get("type_check", False)),
            }
            
            # Add reasoning trace if available
            if result.get("reasoning_trace"):
                example["metadata_reasoning_conclusion"] = result["reasoning_trace"].get("conclusion", "")
                example["metadata_reasoning_confidence"] = str(result["reasoning_trace"].get("confidence", 0.0))
            
            # Add metrics if available
            if result.get("metrics"):
                for key, value in result["metrics"].items():
                    example[f"metadata_{key}"] = str(value)
            
            examples.append(example)
        
        datasets.append({
            "dataset": dataset_name,
            "examples": examples
        })
    
    # Write output in exp_gen_sol_out format
    output = {
        "metadata": {
            "method_name": "MDL-Based Neuro-Symbolic NL-to-FOL Pipeline",
            "description": "Translates natural language to FOL using MDL optimization, OpenCyc ontology, and fuzzy-unification Prolog",
            "parameters": {
                "max_candidates": 5,
                "use_opencyc": True,
                "use_fuzzy_unification": True,
                "mdl_weight_complexity": 1.0,
                "mdl_weight_fit": 1.0
            }
        },
        "datasets": datasets
    }
    
    with open(output_file, 'w') as f:
        json.dump(output, f, indent=2)
    
    print(f"Converted {len(datasets)} datasets to {output_file}")
    for ds in datasets:
        print(f"  - {ds['dataset']}: {len(ds['examples'])} examples")

if __name__ == "__main__":
    convert_to_exp_gen_sol_out("results", "method_out.json")
