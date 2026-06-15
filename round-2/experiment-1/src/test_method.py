#!/usr/bin/env python3
"""
Test script to verify basic functionality of the neuro-symbolic pipeline.
"""

from loguru import logger
from pathlib import Path
import json
import sys

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from method import (
    FixedNLToFOLTranslator,
    MDLScorer,
    FuzzyPrologReasoner,
    NeuroSymbolicPipeline,
    TranslationCandidate
)

logger.remove()
logger.add(sys.stdout, level="DEBUG", format="{time:HH:mm:ss}|{level:<7}|{message}")


def test_translator():
    """Test the translator component."""
    logger.info("=== Testing Translator ===")
    
    translator = FixedNLToFOLTranslator(api_key=None)  # No API key = mock mode
    
    test_text = "All people who drink coffee are dependent. John drinks coffee."
    candidates = translator.translate(test_text, n_candidates=3)
    
    logger.info(f"Generated {len(candidates)} candidates")
    for i, cand in enumerate(candidates):
        logger.info(f"Candidate {i}: {cand.fol[:100]}...")
        logger.info(f"  Type errors: {cand.type_errors}")
    
    assert len(candidates) == 3, "Should generate 3 candidates"
    logger.info("✓ Translator test passed\n")


def test_mdl_scorer():
    """Test the MDL scorer component."""
    logger.info("=== Testing MDL Scorer ===")
    
    scorer = MDLScorer()
    
    # Create mock candidates
    candidate1 = TranslationCandidate(
        fol="person(john).",
        raw_response="mock1",
        type_errors=[]
    )
    
    candidate2 = TranslationCandidate(
        fol="forall(x, implies(person(x), mortal(x))). exists(y, person(y)).",
        raw_response="mock2",
        type_errors=[]
    )
    
    test_text = "All people are mortal. There exists a person."
    
    # Score candidates
    score1 = scorer.score(candidate1, test_text)
    score2 = scorer.score(candidate2, test_text)
    
    logger.info(f"Simple FOL score: {score1}")
    logger.info(f"Complex FOL score: {score2}")
    
    # Complex should have higher L(FOL)
    assert score2 > score1, "Complex FOL should have higher MDL score"
    
    # Test selection
    best, best_score, all_scores = scorer.select_best_translation(
        [candidate1, candidate2], test_text
    )
    
    logger.info(f"Best candidate score: {best_score}")
    logger.info(f"All scores: {[s for _, s in all_scores]}")
    
    logger.info("✓ MDL Scorer test passed\n")


def test_fuzzy_reasoner():
    """Test the fuzzy Prolog reasoner."""
    logger.info("=== Testing Fuzzy Reasoner ===")
    
    reasoner = FuzzyPrologReasoner(similarity_threshold=0.5)
    
    # Load simple program
    program = """
    person(john).
    person(mary).
    mortal(X) :- person(X).
    """
    
    reasoner.load_program(program)
    
    logger.info(f"Loaded {len(reasoner.facts)} facts and {len(reasoner.rules)} rules")
    
    # Test exact match
    answer1, conf1, trace1 = reasoner.query("person(john)")
    logger.info(f"Query: person(john) => Answer: {answer1}, Confidence: {conf1}")
    assert answer1 == True, "Exact match should succeed"
    
    # Test with fuzzy matching (if embedding works)
    answer2, conf2, trace2 = reasoner.query("human(john)")
    logger.info(f"Query: human(john) => Answer: {answer2}, Confidence: {conf2}")
    
    # Test rule application
    answer3, conf3, trace3 = reasoner.query("mortal(john)")
    logger.info(f"Query: mortal(john) => Answer: {answer3}, Confidence: {conf3}")
    assert answer3 == True, "Rule application should succeed"
    
    logger.info("✓ Fuzzy Reasoner test passed\n")


def test_full_pipeline():
    """Test the full pipeline."""
    logger.info("=== Testing Full Pipeline ===")
    
    pipeline = NeuroSymbolicPipeline(api_key=None)  # Mock mode
    
    test_text = "All humans are mortal. Socrates is a human."
    
    result = pipeline.process(test_text, query="mortal(socrates)")
    
    logger.info(f"Selected FOL: {result['selected']['fol']}")
    logger.info(f"MDL score: {result['selected']['mdl_score']}")
    
    if 'query_result' in result:
        logger.info(f"Query answer: {result['query_result']['answer']}")
        logger.info(f"Query confidence: {result['query_result']['confidence']}")
    
    assert 'selected' in result, "Pipeline should return selected translation"
    assert result['selected']['fol'], "Selected FOL should not be empty"
    
    logger.info("✓ Full Pipeline test passed\n")


def test_evaluation():
    """Test evaluation metrics."""
    logger.info("=== Testing Evaluation ===")
    
    # Create mock examples
    examples = [
        {
            'input': 'All humans are mortal. Socrates is a human.',
            'output': 'Is Socrates mortal? True',
            'metadata_dataset': 'folio',
            'metadata_label': 'True'
        },
        {
            'input': 'If it rains then the ground is wet. It rains.',
            'output': 'Is the ground wet? True',
            'metadata_dataset': 'custom'
        }
    ]
    
    pipeline = NeuroSymbolicPipeline(api_key=None)
    
    # Mock evaluation (simplified)
    from method import evaluate_pipeline
    
    results = evaluate_pipeline(examples, pipeline, max_examples=2)
    
    logger.info(f"Evaluation results: {results}")
    
    assert 'syntactic_correctness' in results, "Should compute syntactic correctness"
    
    logger.info("✓ Evaluation test passed\n")


if __name__ == "__main__":
    logger.info("Starting tests...\n")
    
    try:
        test_translator()
        test_mdl_scorer()
        test_fuzzy_reasoner()
        test_full_pipeline()
        test_evaluation()
        
        logger.info("=" * 50)
        logger.info("ALL TESTS PASSED!")
        logger.info("=" * 50)
        
    except Exception as e:
        logger.error(f"Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
