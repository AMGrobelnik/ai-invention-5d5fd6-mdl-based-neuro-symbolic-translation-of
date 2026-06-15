#!/usr/bin/env python3
"""Convert standardized datasets to exp_sel_data_out.json schema."""

from loguru import logger
from pathlib import Path
import json
import sys

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/data_conversion.log", rotation="30 MB", level="DEBUG")

@logger.catch(reraise=True)
def convert_folio(data: list) -> list:
    """Convert FOLIO dataset to experiment schema."""
    logger.info(f"Converting FOLIO dataset ({len(data)} examples)")
    
    examples = []
    for item in data:
        # Input: premises text
        input_text = item["text"]
        
        # Output: conclusion + label (True/False/Uncertain)
        output_text = f"Conclusion: {item['metadata']['conclusion']}\nLabel: {item['metadata']['label']}"
        
        # Create example
        example = {
            "input": input_text,
            "output": output_text,
            "metadata_dataset": "folio",
            "metadata_has_gold_fol": item["metadata"]["has_fol"],
            "metadata_label": item["metadata"]["label"],
            "metadata_story_id": item["metadata"]["story_id"]
        }
        
        # Add gold FOL if available
        if item["metadata"]["has_fol"] and len(item["gold_fol"]) > 0:
            example["metadata_gold_fol"] = item["gold_fol"]
        
        examples.append(example)
    
    return examples

@logger.catch(reraise=True)
def convert_ruletaker(data: list) -> list:
    """Convert RuleTaker dataset to experiment schema."""
    logger.info(f"Converting RuleTaker dataset ({len(data)} examples)")
    
    examples = []
    for item in data:
        # Input: context text
        input_text = item["text"]
        
        # Output: question + label (entailment/not entailment)
        output_text = f"Question: {item['metadata']['question']}\nAnswer: {item['metadata']['label']}"
        
        # Create example
        example = {
            "input": input_text,
            "output": output_text,
            "metadata_dataset": "ruletaker",
            "metadata_question": item["metadata"]["question"],
            "metadata_label": item["metadata"]["label"],
            "metadata_depth": item["metadata"]["depth"]
        }
        
        examples.append(example)
    
    return examples

@logger.catch(reraise=True)
def convert_proofwriter(data: list) -> list:
    """Convert ProofWriter dataset to experiment schema."""
    logger.info(f"Converting ProofWriter dataset ({len(data)} examples)")
    
    examples = []
    for item in data:
        # Input: theory text
        input_text = item["text"]
        
        # Output: question + answer (True/False)
        output_text = f"Question: {item['metadata']['question']}\nAnswer: {item['metadata']['answer']}"
        
        # Create example
        example = {
            "input": input_text,
            "output": output_text,
            "metadata_dataset": "proofwriter",
            "metadata_question": item["metadata"]["question"],
            "metadata_answer": item["metadata"]["answer"],
            "metadata_depth": item["metadata"]["depth"]
        }
        
        examples.append(example)
    
    return examples

@logger.catch(reraise=True)
def convert_clutrr(data: list) -> list:
    """Convert CLUTRR dataset to experiment schema."""
    logger.info(f"Converting CLUTRR dataset ({len(data)} examples)")
    
    examples = []
    for item in data:
        # Input: story text
        input_text = item["text"]
        
        # Output: query + target (relation)
        output_text = f"Query: {item['metadata']['query']}\nTarget: {item['metadata']['target_text']}"
        
        # Create example
        example = {
            "input": input_text,
            "output": output_text,
            "metadata_dataset": "clutrr",
            "metadata_query": item["metadata"]["query"],
            "metadata_target": item["metadata"]["target_text"],
            "metadata_has_story_edges": item["metadata"]["has_story_edges"]
        }
        
        examples.append(example)
    
    return examples

@logger.catch(reraise=True)
def convert_custom(data: list) -> list:
    """Convert custom dataset to experiment schema."""
    logger.info(f"Converting custom dataset ({len(data)} examples)")
    
    examples = []
    for item in data:
        # Input: text
        input_text = item["text"]
        
        # Output: gold FOL (Prolog syntax)
        output_text = "Gold FOL:\n" + "\n".join(item["gold_fol"])
        
        # Create example
        example = {
            "input": input_text,
            "output": output_text,
            "metadata_dataset": "custom",
            "metadata_document_type": item["metadata"]["document_type"],
            "metadata_ontology_grounded": item["metadata"]["ontology_grounded"],
            "metadata_predicates_used": item["metadata"]["predicates_used"]
        }
        
        examples.append(example)
    
    return examples

@logger.catch(reraise=True)
def main():
    """Convert all datasets to experiment schema."""
    logger.info("Starting dataset conversion to experiment schema")
    
    # Create logs directory
    Path("logs").mkdir(exist_ok=True)
    
    # Load standardized datasets
    standardized_dir = Path("temp/datasets/standardized")
    
    datasets = []
    
    # Convert FOLIO
    folio_file = standardized_dir / "folio/folio_standardized.json"
    if folio_file.exists():
        folio_data = json.loads(folio_file.read_text())
        folio_examples = convert_folio(folio_data)
        datasets.append({
            "dataset": "folio",
            "examples": folio_examples
        })
    
    # Convert RuleTaker (limit to 1000 for manageability)
    ruletaker_file = standardized_dir / "ruletaker/ruletaker_standardized.json"
    if ruletaker_file.exists():
        ruletaker_data = json.loads(ruletaker_file.read_text())
        ruletaker_examples = convert_ruletaker(ruletaker_data[:1000])
        datasets.append({
            "dataset": "ruletaker",
            "examples": ruletaker_examples
        })
    
    # Convert ProofWriter (limit to 1000)
    proofwriter_file = standardized_dir / "proofwriter/proofwriter_standardized.json"
    if proofwriter_file.exists():
        proofwriter_data = json.loads(proofwriter_file.read_text())
        proofwriter_examples = convert_proofwriter(proofwriter_data[:1000])
        datasets.append({
            "dataset": "proofwriter",
            "examples": proofwriter_examples
        })
    
    # Convert CLUTRR
    clutrr_file = standardized_dir / "clutrr/clutrr_standardized.json"
    if clutrr_file.exists():
        clutrr_data = json.loads(clutrr_file.read_text())
        clutrr_examples = convert_clutrr(clutrr_data)
        datasets.append({
            "dataset": "clutrr",
            "examples": clutrr_examples
        })
    
    # Convert custom dataset
    custom_file = Path("temp/datasets/custom/custom_standardized.json")
    if custom_file.exists():
        custom_data = json.loads(custom_file.read_text())
        custom_examples = convert_custom(custom_data)
        datasets.append({
            "dataset": "custom",
            "examples": custom_examples
        })
    
    # Create output
    output = {
        "metadata": {
            "description": "Datasets for neuro-symbolic FOL translation pipeline evaluation",
            "total_examples": sum(len(d["examples"]) for d in datasets),
            "datasets": [d["dataset"] for d in datasets]
        },
        "datasets": datasets
    }
    
    # Save to full_data_out.json
    output_file = Path("full_data_out.json")
    output_file.write_text(json.dumps(output, indent=2))
    
    logger.info(f"Saved {output['metadata']['total_examples']} total examples to {output_file}")
    logger.info(f"Datasets: {output['metadata']['datasets']}")
    
    # Print example counts per dataset
    for dataset in datasets:
        logger.info(f"  {dataset['dataset']}: {len(dataset['examples'])} examples")

if __name__ == "__main__":
    main()
