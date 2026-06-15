#!/usr/bin/env python3
"""Download and standardize CLUTRR dataset."""

from loguru import logger
from pathlib import Path
import json
import sys
from datasets import load_dataset

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/clutrr.log", rotation="30 MB", level="DEBUG")

@logger.catch(reraise=True)
def download_clutrr():
    """Download CLUTRR dataset from HuggingFace."""
    logger.info("Downloading CLUTRR dataset from HuggingFace")
    
    # Create output directory
    output_dir = Path("temp/datasets/clutrr")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    try:
        # Load from HuggingFace - nnonta/clutrr works
        dataset = load_dataset("nnonta/clutrr", split="train")
        
        # Convert to list (limit to 5000 to keep size reasonable)
        data = [dict(row) for row in dataset]
        data = data[:5000]
        
        # Save as JSON
        output_file = output_dir / "clutrr_train.json"
        output_file.write_text(json.dumps(data, indent=2))
        logger.info(f"Saved {len(data)} examples to {output_file}")
        
    except Exception as e:
        logger.error(f"Failed to download CLUTRR: {e}")
        return None
    
    return output_dir

@logger.catch(reraise=True)
def standardize_clutrr(input_dir: Path, output_dir: Path):
    """Standardize CLUTRR dataset to target schema."""
    logger.info("Standardizing CLUTRR dataset")
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    input_file = input_dir / "clutrr_train.json"
    if not input_file.exists():
        logger.warning(f"File not found: {input_file}")
        return None
    
    data = json.loads(input_file.read_text())
    
    all_data = []
    
    for i, example in enumerate(data):
        # Use story as text
        text = example.get("story", "")
        
        # Use query and target for FOL (simplified)
        # CLUTRR has family relationships that can be converted to FOL
        query = example.get("query", "")
        target = example.get("target", "")
        
        # Create simplified FOL representation
        # In practice, would need proper conversion of story edges to FOL
        gold_fol = []
        
        # Create standardized example
        standardized = {
            "id": f"clutrr_train_{example.get('id', i)}",
            "text": text,
            "gold_fol": gold_fol,
            "metadata": {
                "source": "CLUTRR",
                "split": "train",
                "query": query,
                "target": target,
                "target_text": example.get("target_text", ""),
                "has_story_edges": len(example.get("story_edges", [])) > 0,
                "needs_fol_conversion": True
            }
        }
        all_data.append(standardized)
    
    # Save standardized data
    output_file = output_dir / "clutrr_standardized.json"
    output_file.write_text(json.dumps(all_data, indent=2))
    logger.info(f"Saved {len(all_data)} standardized examples to {output_file}")
    
    # Create mini/preview versions
    preview = all_data[:3]
    for ex in preview:
        if len(ex["text"]) > 200:
            ex["text"] = ex["text"][:200] + "..."
    
    preview_file = output_dir / "preview_clutrr_standardized.json"
    preview_file.write_text(json.dumps(preview, indent=2))
    
    mini = all_data[:10]
    mini_file = output_dir / "mini_clutrr_standardized.json"
    mini_file.write_text(json.dumps(mini, indent=2))
    
    logger.info(f"Created preview and mini versions")
    
    return output_dir

@logger.catch(reraise=True)
def main():
    """Download and standardize CLUTRR dataset."""
    logger.info("Starting CLUTRR dataset acquisition")
    
    # Create logs directory
    Path("logs").mkdir(exist_ok=True)
    
    # Download CLUTRR
    input_dir = download_clutrr()
    
    if input_dir:
        # Standardize
        output_dir = standardize_clutrr(input_dir, Path("temp/datasets/standardized/clutrr"))
        logger.info(f"CLUTRR dataset ready at: {output_dir}")
    else:
        logger.error("Failed to download CLUTRR dataset")

if __name__ == "__main__":
    main()
