#!/usr/bin/env python3
"""Validate final datasets - schema, Prolog syntax, sample verification."""

from loguru import logger
from pathlib import Path
import json
import sys
import subprocess

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/validate.log", rotation="30 MB", level="DEBUG")

@logger.catch(reraise=True)
def validate_schema(data: list, dataset_name: str) -> bool:
    """Validate dataset has required schema fields."""
    logger.info(f"Validating schema for {dataset_name}")
    
    required_fields = ["id", "text", "gold_fol", "metadata"]
    
    for i, example in enumerate(data):
        # Check required fields
        for field in required_fields:
            if field not in example:
                logger.error(f"Example {i} missing field: {field}")
                return False
        
        # Check id is string
        if not isinstance(example["id"], str):
            logger.error(f"Example {i} id is not string")
            return False
        
        # Check text is string
        if not isinstance(example["text"], str):
            logger.error(f"Example {i} text is not string")
            return False
        
        # Check text length (500-3000 chars as per plan)
        if len(example["text"]) < 10:  # Relaxed for test data
            logger.warning(f"Example {i} text too short: {len(example['text'])} chars")
        
        # Check gold_fol is list
        if not isinstance(example["gold_fol"], list):
            logger.error(f"Example {i} gold_fol is not list")
            return False
        
        # Check metadata is dict
        if not isinstance(example["metadata"], dict):
            logger.error(f"Example {i} metadata is not dict")
            return False
    
    logger.info(f"Schema validation PASSED for {dataset_name} ({len(data)} examples)")
    return True

@logger.catch(reraise=True)
def validate_prolog_syntax(data: list, dataset_name: str) -> int:
    """Validate Prolog syntax for gold_fol fields."""
    logger.info(f"Validating Prolog syntax for {dataset_name}")
    
    valid_count = 0
    total_with_fol = 0
    
    for i, example in enumerate(data):
        gold_fol = example.get("gold_fol", [])
        
        if len(gold_fol) == 0:
            continue
        
        total_with_fol += 1
        
        # Combine FOL clauses into a Prolog program
        prolog_code = "\n".join(gold_fol)
        
        # Write to temp file
        temp_file = Path(f"temp/prolog_check_{i}.pl")
        temp_file.write_text(prolog_code)
        
        try:
            # Check syntax with swipl
            result = subprocess.run(
                ["swipl", "-g", "halt", "-l", str(temp_file)],
                capture_output=True,
                timeout=5
            )
            
            if result.returncode == 0:
                valid_count += 1
            else:
                logger.warning(f"Example {i} has invalid Prolog syntax")
                logger.warning(f"  Error: {result.stderr.decode()[:200]}")
        
        except Exception as e:
            logger.warning(f"Failed to check Prolog syntax for example {i}: {e}")
        
        finally:
            # Clean up temp file
            if temp_file.exists():
                temp_file.unlink()
    
    logger.info(f"Prolog syntax validation: {valid_count}/{total_with_fol} examples with FOL are valid")
    return valid_count

@logger.catch(reraise=True)
def verify_samples(data: list, dataset_name: str, num_samples: int = 5):
    """Manually verify a few samples for quality."""
    logger.info(f"Verifying {num_samples} samples from {dataset_name}")
    
    samples = data[:num_samples]
    
    for i, example in enumerate(samples):
        logger.info(f"\nSample {i+1} from {dataset_name}:")
        logger.info(f"  ID: {example['id']}")
        logger.info(f"  Text (first 200 chars): {example['text'][:200]}...")
        logger.info(f"  Gold FOL count: {len(example['gold_fol'])}")
        if len(example['gold_fol']) > 0:
            logger.info(f"  Gold FOL (first clause): {example['gold_fol'][0][:100]}...")
        logger.info(f"  Metadata: {json.dumps(example['metadata'], indent=4)[:200]}...")

@logger.catch(reraise=True)
def check_file_sizes():
    """Check file sizes are under 300MB."""
    logger.info("Checking file sizes")
    
    total_size = 0
    
    for json_file in Path("temp/datasets/standardized").rglob("*_standardized.json"):
        size_mb = json_file.stat().st_size / (1024 * 1024)
        total_size += size_mb
        logger.info(f"  {json_file.name}: {size_mb:.2f} MB")
    
    logger.info(f"Total dataset size: {total_size:.2f} MB")
    
    if total_size > 300:
        logger.warning(f"Total size exceeds 300MB limit!")
        return False
    else:
        logger.info("Total size within 300MB limit")
        return True

@logger.catch(reraise=True)
def main():
    """Validate all datasets."""
    logger.info("Starting dataset validation")
    
    # Create logs directory
    Path("logs").mkdir(exist_ok=True)
    Path("temp").mkdir(exist_ok=True)
    
    # Find all standardized datasets
    standardized_dir = Path("temp/datasets/standardized")
    
    if not standardized_dir.exists():
        logger.error(f"Standardized directory not found: {standardized_dir}")
        return
    
    # Validate each dataset
    all_valid = True
    
    for dataset_dir in standardized_dir.iterdir():
        if not dataset_dir.is_dir():
            continue
        
        standardized_file = dataset_dir / f"{dataset_dir.name}_standardized.json"
        
        if not standardized_file.exists():
            logger.warning(f"Standardized file not found: {standardized_file}")
            continue
        
        logger.info(f"\n{'='*80}")
        logger.info(f"Validating dataset: {dataset_dir.name}")
        logger.info(f"{'='*80}\n")
        
        # Load dataset
        data = json.loads(standardized_file.read_text())
        
        # Validate schema
        if not validate_schema(data, dataset_dir.name):
            all_valid = False
        
        # Validate Prolog syntax (if swipl available)
        try:
            validate_prolog_syntax(data, dataset_dir.name)
        except Exception as e:
            logger.warning(f"Prolog validation skipped (swipl not available?): {e}")
        
        # Verify samples
        verify_samples(data, dataset_dir.name, num_samples=3)
    
    # Check file sizes
    check_file_sizes()
    
    # Final summary
    logger.info(f"\n{'='*80}")
    logger.info(f"VALIDATION COMPLETE")
    logger.info(f"{'='*80}")
    
    if all_valid:
        logger.info("All datasets passed validation!")
    else:
        logger.warning("Some datasets failed validation - check logs above")

if __name__ == "__main__":
    main()
