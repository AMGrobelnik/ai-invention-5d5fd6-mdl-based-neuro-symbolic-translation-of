#!/usr/bin/env python3
"""Preview HuggingFace datasets directly without using the skill scripts."""

from loguru import logger
from pathlib import Path
import json
import sys
from datasets import load_dataset

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/preview.log", rotation="30 MB", level="DEBUG")

@logger.catch(reraise=True)
def preview_dataset(dataset_id: str, num_rows: int = 3):
    """Preview a dataset by loading a few samples."""
    logger.info(f"Previewing dataset: {dataset_id}")
    
    try:
        # Try to load dataset
        dataset = load_dataset(dataset_id, split="train", streaming=True)
        
        logger.info(f"Dataset: {dataset_id}")
        logger.info(f"Columns: {list(dataset.column_names)}")
        
        # Get sample rows
        samples = []
        for i, row in enumerate(dataset):
            if i >= num_rows:
                break
            samples.append(row)
            logger.info(f"\nRow {i+1}:")
            for key, value in row.items():
                if isinstance(value, str) and len(value) > 200:
                    logger.info(f"  {key}: {value[:200]}...")
                else:
                    logger.info(f"  {key}: {value}")
        
        return samples
        
    except Exception as e:
        logger.error(f"Failed to preview {dataset_id}: {e}")
        return None

@logger.catch(reraise=True)
def main():
    datasets_to_preview = [
        "yale-nlp/FOLIO",
        "CLUTRR/v1",
        "tasksource/ruletaker",
        "tasksource/proofwriter",
    ]
    
    for dataset_id in datasets_to_preview:
        preview_dataset(dataset_id, num_rows=2)
        logger.info("\n" + "="*80 + "\n")

if __name__ == "__main__":
    main()
