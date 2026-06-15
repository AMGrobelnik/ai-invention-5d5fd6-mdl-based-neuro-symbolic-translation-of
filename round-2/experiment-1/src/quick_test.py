#!/usr/bin/env python3
"""Quick test script - runs in under 60 seconds."""
import sys
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from method import FixedNLToFOLTranslator, MDLScorer, FuzzyPrologReasoner, TranslationCandidate

# Test 1: Translator (mock mode)
print("Test 1: Translator...")
translator = FixedNLToFOLTranslator(api_key=None)
candidates = translator.translate("John is a person. Mary is kind.", n_candidates=2)
print(f"  Generated {len(candidates)} candidates")
assert len(candidates) == 2
print("  PASSED")

# Test 2: MDL Scorer
print("Test 2: MDL Scorer...")
scorer = MDLScorer()
cand = TranslationCandidate(fol="person(john).", raw_response="test", type_errors=[])
score = scorer.score(cand, "John is a person.")
print(f"  MDL score: {score}")
assert score > 0
print("  PASSED")

# Test 3: Fuzzy Reasoner
print("Test 3: Fuzzy Reasoner...")
reasoner = FuzzyPrologReasoner()
reasoner.load_program("person(john). mortal(X) :- person(X).")
answer, conf, trace = reasoner.query("person(john)")
print(f"  Query result: {answer}, confidence: {conf}")
assert answer == True
print("  PASSED")

# Test 4: MDL Selection
print("Test 4: MDL Selection...")
cand1 = TranslationCandidate(fol="fact(a).", raw_response="", type_errors=[])
cand2 = TranslationCandidate(fol="forall(x, p(x)). exists(y, q(y)).", raw_response="", type_errors=[])
best, _, _ = scorer.select_best_translation([cand1, cand2], "test")
print(f"  Selected: {best.fol[:50]}")
print("  PASSED")

print("\n" + "="*50)
print("ALL TESTS PASSED!")
print("="*50)
