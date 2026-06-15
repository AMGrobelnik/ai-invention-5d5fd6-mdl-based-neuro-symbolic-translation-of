#!/usr/bin/env python3
"""Standardize datasets to target schema {id, text, gold_fol, metadata}."""

from loguru import logger
from pathlib import Path
import json
import sys
from typing import List, Dict, Any

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/standardize.log", rotation="30 MB", level="DEBUG")

@logger.catch(reraise=True)
def standardize_folio(input_dir: Path, output_dir: Path):
    """Standardize FOLIO dataset."""
    logger.info("Standardizing FOLIO dataset")
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    all_data = []
    
    # Process train and validation splits
    for split_file in ["folio-train.json", "folio-validation.json"]:
        input_file = input_dir / split_file
        if not input_file.exists():
            logger.warning(f"File not found: {input_file}")
            continue
        
        data = json.loads(input_file.read_text())
        
        for i, example in enumerate(data):
            # Combine premises into single text
            text = "\n".join(example.get("premises", []))
            
            # Get FOL from premises-FOL field
            gold_fol = example.get("premises-FOL", [])
            
            # Create standardized example
            standardized = {
                "id": f"folio_{split_file.replace('.json', '')}_{example.get('example_id', i)}",
                "text": text,
                "gold_fol": gold_fol,
                "metadata": {
                    "source": "FOLIO",
                    "split": split_file.replace(".json", ""),
                    "label": example.get("label", ""),
                    "conclusion": example.get("conclusion", ""),
                    "story_id": example.get("story_id", ""),
                    "has_fol": len(gold_fol) > 0
                }
            }
            all_data.append(standardized)
    
    # Save standardized data
    output_file = output_dir / "folio_standardized.json"
    output_file.write_text(json.dumps(all_data, indent=2))
    logger.info(f"Saved {len(all_data)} standardized examples to {output_file}")
    
    return output_dir

@logger.catch(reraise=True)
def standardize_proofwriter(input_dir: Path, output_dir: Path):
    """Standardize ProofWriter dataset."""
    logger.info("Standardizing ProofWriter dataset")
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    input_file = input_dir / "proofwriter_train.json"
    if not input_file.exists():
        logger.warning(f"File not found: {input_file}")
        return None
    
    data = json.loads(input_file.read_text())
    
    # Limit to first 10K examples to keep size reasonable
    data = data[:10000]
    
    all_data = []
    
    for i, example in enumerate(data):
        # Use theory as text
        text = example.get("theory", "")
        
        # Create FOL from theory (simplified - would need proper parser)
        # For now, mark as needing FOL conversion
        gold_fol = []
        
        # Create standardized example
        standardized = {
            "id": f"proofwriter_train_{example.get('id', i)}",
            "text": text,
            "gold_fol": gold_fol,
            "metadata": {
                "source": "ProofWriter",
                "split": "train",
                "question": example.get("question", ""),
                "answer": example.get("answer", ""),
                "depth": example.get("config", ""),
                "has_proof": len(example.get("allProofs", "")) > 0,
                "needs_fol_conversion": True
            }
        }
        all_data.append(standardized)
    
    # Save standardized data
    output_file = output_dir / "proofwriter_standardized.json"
    output_file.write_text(json.dumps(all_data, indent=2))
    logger.info(f"Saved {len(all_data)} standardized examples to {output_file}")
    
    return output_dir

@logger.catch(reraise=True)
def standardize_ruletaker(input_dir: Path, output_dir: Path):
    """Standardize RuleTaker dataset."""
    logger.info("Standardizing RuleTaker dataset")
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    input_file = input_dir / "ruletaker_train.json"
    if not input_file.exists():
        logger.warning(f"File not found: {input_file}")
        return None
    
    data = json.loads(input_file.read_text())
    
    # Limit to first 10K examples
    data = data[:10000]
    
    all_data = []
    
    for i, example in enumerate(data):
        # Use context as text
        text = example.get("context", "")
        
        # Question as part of metadata
        question = example.get("question", "")
        
        # Create standardized example
        standardized = {
            "id": f"ruletaker_train_{i}",
            "text": text,
            "gold_fol": [],  # RuleTaker doesn't have FOL - mark for conversion
            "metadata": {
                "source": "RuleTaker",
                "split": "train",
                "question": question,
                "label": example.get("label", ""),
                "depth": example.get("config", ""),
                "needs_fol_conversion": True
            }
        }
        all_data.append(standardized)
    
    # Save standardized data
    output_file = output_dir / "ruletaker_standardized.json"
    output_file.write_text(json.dumps(all_data, indent=2))
    logger.info(f"Saved {len(all_data)} standardized examples to {output_file}")
    
    return output_dir

@logger.catch(reraise=True)
def create_mini_preview(dataset_dir: Path):
    """Create mini (10 examples) and preview (3 examples) versions."""
    logger.info(f"Creating mini/preview for {dataset_dir}")
    
    for json_file in dataset_dir.glob("*_standardized.json"):
        data = json.loads(json_file.read_text())
        
        # Preview: 3 examples with truncated text
        preview = []
        for example in data[:3]:
            ex = example.copy()
            if len(ex["text"]) > 200:
                ex["text"] = ex["text"][:200] + "..."
            preview.append(ex)
        
        preview_file = json_file.parent / f"preview_{json_file.name}"
        preview_file.write_text(json.dumps(preview, indent=2))
        
        # Mini: 10 examples full
        mini = data[:10]
        mini_file = json_file.parent / f"mini_{json_file.name}"
        mini_file.write_text(json.dumps(mini, indent=2))
        
        logger.info(f"Created preview ({len(preview)} examples) and mini ({len(mini)} examples) for {json_file.name}")

@logger.catch(reraise=True)
def main():
    """Standardize all datasets."""
    logger.info("Starting dataset standardization")
    
    # Create logs directory
    Path("logs").mkdir(exist_ok=True)
    
    # Define input/output directories
    base_input = Path("temp/datasets")
    base_output = Path("temp/datasets/standardized")
    
    # Standardize each dataset
    results = {}
    
    if (base_input / "folio").exists():
        results['folio'] = standardize_folio(
            base_input / "folio",
            base_output / "folio"
        )
    
    if (base_input / "proofwriter").exists():
        results['proofwriter'] = standardize_proofwriter(
            base_input / "proofwriter",
            base_output / "proofwriter"
        )
    
    if (base_input / "ruletaker_hf").exists():
        results['ruletaker'] = standardize_ruletaker(
            base_input / "ruletaker_hf",
            base_output / "ruletaker"
        )
    
    # Create mini/preview versions
    for dataset_dir in results.values():
        if dataset_dir:
            create_mini_preview(dataset_dir)
    
    logger.info(f"Standardization complete. Results: {results}")

if __name__ == "__main__":
    main()
