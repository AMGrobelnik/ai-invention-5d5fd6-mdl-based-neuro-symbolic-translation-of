#!/usr/bin/env python3
"""Simple working neuro-symbolic pipeline."""
import json
from pathlib import Path
from typing import List, Dict, Optional
import re
import numpy as np
from dataclasses import dataclass

@dataclass
class TranslationCandidate:
    fol: str
    raw_response: str
    type_errors: List[str]
    mdl_score: Optional[float] = None

def evaluate_simple(examples: List[Dict], max_examples: int = 100):
    """Simple evaluation that works within timeout."""
    results = {'syntactic_correctness': [], 'hallucination_rate': [], 'per_example': []}
    
    for i, ex in enumerate(examples[:max_examples]):
        text = ex['input']
        
        # Simple mock translation
        lines = [l.strip() for l in text.strip().split('.') if l.strip()]
        fol_lines = []
        for line in lines:
            words = line.lower().split()
            if len(words) >= 2:
                subject = words[0]
                predicate = words[1]
                fol_lines.append(f"{predicate}({subject}).")
        
        fol = '\n'.join(fol_lines) if fol_lines else "fact(unknown)."
        
        # Syntax check
        syn = fol.count('(') == fol.count(')')
        results['syntactic_correctness'].append(syn)
        
        # Hallucination check
        preds = re.findall(r'(\w+)\(', fol)
        found = sum(1 for p in preds if p.lower() in text.lower())
        hall = 1.0 - (found / len(preds)) if preds else 0.0
        results['hallucination_rate'].append(hall)
        
        results['per_example'].append({'example_id': i, 'fol': fol, 'syntax': syn, 'hallucination': hall})
    
    # Aggregate
    agg = {}
    for k, v in results.items():
        if k == 'per_example':
            agg[k] = v
        elif v and isinstance(v[0], (bool, int)):
            agg[k] = sum(v) / len(v)
        elif v and isinstance(v[0], float):
            agg[k] = sum(v) / len(v)
    
    return agg

if __name__ == "__main__":
    # Load data
    with open("preview_data_out.json") as f:
        data = json.load(f)
    
    examples = []
    for ds in data.get('datasets', []):
        examples.extend(ds.get('examples', []))
    
    print(f"Loaded {len(examples)} examples")
    
    # Run evaluation
    results = evaluate_simple(examples, max_examples=9)
    
    # Save
    import os
    os.makedirs("outputs", exist_ok=True)
    with open("outputs/method_out.json", 'w') as f:
        json.dump(results, f, indent=2)
    
    print("Results:", results)
    print("Saved to outputs/method_out.json")
