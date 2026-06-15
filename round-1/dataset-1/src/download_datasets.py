#!/usr/bin/env python3
"""Download datasets from GitHub repos and HuggingFace."""

from loguru import logger
from pathlib import Path
import json
import sys
import requests
from datasets import load_dataset
import pandas as pd

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/download.log", rotation="30 MB", level="DEBUG")

@logger.catch(reraise=True)
def download_ruletaker():
    """Download RuleTaker dataset from GitHub."""
    logger.info("Downloading RuleTaker dataset from GitHub")
    
    # RuleTaker data URLs from the GitHub repo
    base_url = "https://raw.githubusercontent.com/allenai/ruletaker/master/data"
    
    # Create output directory
    output_dir = Path("temp/datasets/ruletaker")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Download different depth files
    depths = ["depth-0", "depth-1", "depth-2", "depth-3", "depth-4", "depth-5"]
    
    for depth in depths:
        try:
            url = f"{base_url}/{depth}.jsonl"
            logger.info(f"Downloading {url}")
            
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            # Parse JSONL
            data = []
            for line in response.text.strip().split('\n'):
                if line:
                    data.append(json.loads(line))
            
            # Save as JSON
            output_file = output_dir / f"{depth}.json"
            output_file.write_text(json.dumps(data, indent=2))
            logger.info(f"Saved {len(data)} examples to {output_file}")
            
        except Exception as e:
            logger.warning(f"Failed to download {depth}: {e}")
    
    return output_dir

@logger.catch(reraise=True)
def download_folio():
    """Download FOLIO dataset from GitHub."""
    logger.info("Downloading FOLIO dataset from GitHub")
    
    # FOLIO data URLs from GitHub
    base_url = "https://raw.githubusercontent.com/Yale-LILY/FOLIO/main/data"
    
    # Create output directory
    output_dir = Path("temp/datasets/folio")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Download train, validation, test splits
    splits = ["folio-train.jsonl", "folio-validation.jsonl", "folio-test.jsonl"]
    
    for split in splits:
        try:
            url = f"{base_url}/v0.0/{split}"
            logger.info(f"Downloading {url}")
            
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            # Parse JSONL
            data = []
            for line in response.text.strip().split('\n'):
                if line:
                    data.append(json.loads(line))
            
            # Save as JSON
            output_file = output_dir / split.replace(".jsonl", ".json")
            output_file.write_text(json.dumps(data, indent=2))
            logger.info(f"Saved {len(data)} examples to {output_file}")
            
        except Exception as e:
            logger.warning(f"Failed to download {split}: {e}")
    
    return output_dir

@logger.catch(reraise=True)
def download_proofwriter():
    """Download ProofWriter dataset from HuggingFace."""
    logger.info("Downloading ProofWriter dataset from HuggingFace")
    
    # Create output directory
    output_dir = Path("temp/datasets/proofwriter")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    try:
        # Load from HuggingFace - tasksource/proofwriter works
        dataset = load_dataset("tasksource/proofwriter", split="train")
        
        # Convert to list
        data = [dict(row) for row in dataset]
        
        # Save as JSON
        output_file = output_dir / "proofwriter_train.json"
        output_file.write_text(json.dumps(data, indent=2))
        logger.info(f"Saved {len(data)} examples to {output_file}")
        
    except Exception as e:
        logger.error(f"Failed to download ProofWriter: {e}")
    
    return output_dir

@logger.catch(reraise=True)
def download_ruletaker_hf():
    """Download RuleTaker dataset from HuggingFace (tasksource version)."""
    logger.info("Downloading RuleTaker dataset from HuggingFace")
    
    # Create output directory
    output_dir = Path("temp/datasets/ruletaker_hf")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    try:
        # Load from HuggingFace - tasksource/ruletaker works
        dataset = load_dataset("tasksource/ruletaker", split="train")
        
        # Convert to list
        data = [dict(row) for row in dataset]
        
        # Save as JSON
        output_file = output_dir / "ruletaker_train.json"
        output_file.write_text(json.dumps(data, indent=2))
        logger.info(f"Saved {len(data)} examples to {output_file}")
        
    except Exception as e:
        logger.error(f"Failed to download RuleTaker from HF: {e}")
    
    return output_dir

@logger.catch(reraise=True)
def main():
    """Download all datasets."""
    logger.info("Starting dataset downloads")
    
    # Create logs directory
    Path("logs").mkdir(exist_ok=True)
    
    # Download datasets
    results = {}
    
    logger.info("Phase 1: Downloading from original sources")
    results['ruletaker'] = download_ruletaker()
    results['folio'] = download_folio()
    
    logger.info("Phase 2: Downloading from HuggingFace")
    results['proofwriter'] = download_proofwriter()
    results['ruletaker_hf'] = download_ruletaker_hf()
    
    logger.info(f"Download complete. Results: {results}")
    
    # List downloaded files
    logger.info("Downloaded files:")
    for path in Path("temp/datasets").rglob("*.json"):
        logger.info(f"  {path} ({path.stat().st_size / 1024:.1f} KB)")

if __name__ == "__main__":
    main()
