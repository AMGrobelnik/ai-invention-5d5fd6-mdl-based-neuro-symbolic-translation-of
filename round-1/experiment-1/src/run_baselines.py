"""
Run baseline methods and compare with our neuro-symbolic pipeline.
"""
import json
from pathlib import Path
from loguru import logger
import sys

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")

from method import NeuroSymbolicPipeline, PipelineConfig, RawLLMBaseline, GreedyDecodingBaseline, NoOntologyBaseline, DatasetLoader

@logger.catch(reraise=True)
def main():
    """Run baselines and compare."""
    logger.info("=" * 60)
    logger.info("Running Baseline Comparisons")
    logger.info("=" * 60)
    
    # Initialize config
    config = PipelineConfig(
        max_candidates=3,
        output_dir="results"
    )
    
    # Load synthetic dataset
    loader = DatasetLoader()
    synthetic_data = loader._create_synthetic_dataset()
    
    # Run our pipeline
    logger.info("\n--- Our Pipeline (MDL + Ontology + Fuzzy Unification) ---")
    pipeline = NeuroSymbolicPipeline(config)
    our_results = []
    for sample in synthetic_data:
        result = pipeline.process_document(sample["text"], sample["id"])
        our_results.append(result)
    
    # Run baselines
    logger.info("\n--- Baseline: Raw LLM ---")
    baseline_raw = RawLLMBaseline(config)
    baseline_results = []
    for sample in synthetic_data:
        fol = baseline_raw.process(sample["text"])
        baseline_results.append({"id": sample["id"], "fol": fol})
    
    # Calculate metrics
    logger.info("\n--- Metrics Comparison ---")
    our_syntax = sum(1 for r in our_results if r.ontology_validation.get("syntax_valid", False))
    logger.info(f"Our Pipeline: {our_syntax}/{len(our_results)} syntactically correct")
    
    # Save comparison
    comparison = {
        "our_pipeline": [r.model_dump() for r in our_results],
        "baseline_raw_llm": baseline_results
    }
    
    output_file = Path(config.output_dir) / "baseline_comparison.json"
    output_file.write_text(json.dumps(comparison, indent=2))
    logger.info(f"Comparison saved to {output_file}")
    
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())
