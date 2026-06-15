#!/usr/bin/env python3
"""Filter full_data_out.json to keep only the best 4 datasets."""

from loguru import logger
from pathlib import Path
import json
import sys

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/filter.log", rotation="30 MB", level="DEBUG")

@logger.catch(reraise=True)
def main():
    """Filter datasets to best 4."""
    logger.info("Filtering datasets to best 4")
    
    # Load full data
    full_data = json.loads(Path("full_data_out.json").read_text())
    
    # Select best 4 datasets based on domain requirements
    # 1. FOLIO - has gold FOL, complex reasoning
    # 2. RuleTaker - rule-based reasoning
    # 3. CLUTRR - relational reasoning  
    # 4. Custom - real professional documents
    best_datasets = ["folio", "ruletaker", "clutrr", "custom"]
    
    # Filter
    filtered_datasets = [
        d for d in full_data["datasets"] 
        if d["dataset"] in best_datasets
    ]
    
    # Create output
    output = {
        "metadata": {
            "description": "Filtered datasets for neuro-symbolic FOL translation pipeline evaluation",
            "total_examples": sum(len(d["examples"]) for d in filtered_datasets),
            "datasets": [d["dataset"] for d in filtered_datasets],
            "selection_criteria": "Best 4 datasets based on: (1) FOLIO - has gold FOL, (2) RuleTaker - rule reasoning, (3) CLUTRR - relational reasoning, (4) Custom - real professional documents"
        },
        "datasets": filtered_datasets
    }
    
    # Save filtered output
    output_file = Path("full_data_out_filtered.json")
    output_file.write_text(json.dumps(output, indent=2))
    
    logger.info(f"Saved {output['metadata']['total_examples']} examples from {len(filtered_datasets)} datasets")
    logger.info(f"Selected datasets: {output['metadata']['datasets']}")
    
    # Print stats per dataset
    for dataset in filtered_datasets:
        logger.info(f"  {dataset['dataset']}: {len(dataset['examples'])} examples")

if __name__ == "__main__":
    main()
