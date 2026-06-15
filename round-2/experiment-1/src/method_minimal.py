#!/usr/bin/env python3
"""Minimal neuro-symbolic NL-to-FOL pipeline for testing."""

from loguru import logger
import sys
from pathlib import Path
import json
import os
import re
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass

# Configure logging
logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")


@dataclass
class TranslationCandidate:
    """Represents a candidate FOL translation."""
    fol: str
    raw_response: str
    type_errors: List[str]
    mdl_score: Optional[float] = None


class FixedNLToFOLTranslator:
    """LLM-based translator with mock mode."""
    
    def __init__(self, api_key: Optional[str] = None, cost_limit: float = 7.0):
        self.api_key = api_key
        self.cost_limit = cost_limit
        self.total_cost = 0.0
        self.call_count = 0
    
    def translate(self, text: str, n_candidates: int = 5) -> List[TranslationCandidate]:
        """Generate mock translations for testing."""
        candidates = []
        
        for i in range(n_candidates):
            fol = self._mock_translate(text, i)
            candidate = TranslationCandidate(
                fol=fol,
                raw_response=f"Mock {i}",
                type_errors=[]
            )
            candidates.append(candidate)
        
        return candidates
    
    def _mock_translate(self, text: str, variant: int) -> str:
        """Generate mock FOL translation."""
        lines = text.strip().split('.')
        fol_lines = []
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            words = line.lower().split()
            if len(words) >= 2:
                subject = words[0]
                predicate = words[1] if len(words) > 1 else "is"
                fol_lines.append(f"{predicate}({subject}).")
        
        result = '\n'.join(fol_lines) if fol_lines else "fact(unknown)."
        
        if variant > 0:
            result = f"% Variant {variant}\n{result}"
        
        return result


class MDLScorer:
    """MDL scorer with mock backtranslation."""
    
    def __init__(self, api_key: Optional[str] = None, cost_limit: float = 7.0):
        self.api_key = api_key
        self.cost_limit = cost_limit
        self.weights = {
            'predicate': 2.0,
            'quantifier': 1.5,
            'connective': 1.0,
            'variable': 0.5,
            'constant': 0.5
        }
    
    def score(self, candidate: TranslationCandidate, original_text: str) -> float:
        """Compute MDL score."""
        l_fol = self._compute_l_fol(candidate.fol)
        l_text_given_fol = self._compute_l_text_given_fol(candidate, original_text)
        
        mdl_score = l_fol + l_text_given_fol
        return mdl_score
    
    def _compute_l_fol(self, fol_program: str) -> float:
        """Compute L(FOL) - weighted token count."""
        tokens = re.findall(r"\w+|[(),;:.-]", fol_program)
        
        weighted_count = 0.0
        for token in tokens:
            if token in ['forall', 'exists']:
                weighted_count += self.weights['quantifier']
            elif token in ['and', 'or', 'implies', 'not', ':-']:
                weighted_count += self.weights['connective']
            elif token[0].islower() and token not in ['and', 'or', 'not', 'implies']:
                weighted_count += self.weights['predicate']
            elif token[0].isupper() or token.isdigit():
                weighted_count += self.weights['constant']
        
        return weighted_count
    
    def _compute_l_text_given_fol(self, candidate: TranslationCandidate, original_text: str) -> float:
        """Compute L(text|FOL) - mock implementation."""
        import numpy as np
        
        backtrans = f"This states that {candidate.fol[:50]}..."
        
        tokens1 = set(original_text.lower().split())
        tokens2 = set(backtrans.lower().split())
        
        if not tokens1 or not tokens2:
            return 5.0
        
        overlap = tokens1.intersection(tokens2)
        jaccard = len(overlap) / (len(tokens1) + len(tokens2) - len(overlap))
        
        return -np.log(jaccard + 1e-10) * 5
    
    def select_best_translation(self, candidates: List[TranslationCandidate], original_text: str) -> Tuple[TranslationCandidate, float, List]:
        """Select best translation."""
        scored = []
        
        for candidate in candidates:
            score = self.score(candidate, original_text)
            candidate.mdl_score = score
            scored.append((candidate, score))
        
        if not scored:
            raise ValueError("No candidates")
        
        best_candidate, best_score = min(scored, key=lambda x: x[1])
        return best_candidate, best_score, scored


class FuzzyPrologReasoner:
    """Simplified Prolog reasoner with exact matching."""
    
    def __init__(self, similarity_threshold: float = 0.5):
        self.threshold = similarity_threshold
        self.facts = []
        self.rules = []
    
    def load_program(self, fol_program: str) -> None:
        """Parse FOL program."""
        self.facts = []
        self.rules = []
        
        for line in fol_program.strip().split('\n'):
            line = line.strip()
            if not line or line.startswith('%'):
                continue
            
            if line.endswith('.'):
                line = line[:-1]
            
            if ':-' in line:
                head, body = line.split(':-', 1)
                self.rules.append({'head': head.strip(), 'body': body.strip()})
            else:
                self.facts.append(line)
    
    def query(self, query_str: str) -> Tuple[bool, float, List]:
        """Answer query using exact matching."""
        for fact in self.facts:
            if self._unify(query_str, fact):
                return True, 1.0, [{'step': 'fact_match', 'fact': fact}]
        
        for rule in self.rules:
            if self._unify(query_str, rule['head']):
                body = rule['body']
                subgoals = [sg.strip() for sg in body.split(',')]
                
                all_true = True
                for sg in subgoals:
                    if not any(self._unify(sg, f) for f in self.facts):
                        all_true = False
                        break
                
                if all_true:
                    return True, 0.8, [
                        {'step': 'rule_apply', 'rule': rule['head']},
                        {'step': 'subgoals_proved', 'subgoals': subgoals}
                    ]
        
        return False, 0.0, []
    
    def _unify(self, term1: str, term2: str) -> bool:
        """Simple exact unification."""
        return term1.strip() == term2.strip()


def main():
    """Test the pipeline."""
    print("Testing Neuro-Symbolic Pipeline...")
    
    print("\n1. Testing Translator...")
    translator = FixedNLToFOLTranslator()
    candidates = translator.translate("John is a person. Mary is kind.", n_candidates=3)
    print(f"   Generated {len(candidates)} candidates")
    assert len(candidates) == 3
    
    print("\n2. Testing MDL Scorer...")
    scorer = MDLScorer()
    candidate = candidates[0]
    score = scorer.score(candidate, "John is a person.")
    print(f"   MDL score: {score}")
    assert score > 0
    
    print("\n3. Testing MDL Selection...")
    best, best_score, all_scores = scorer.select_best_translation(candidates, "John is a person.")
    print(f"   Best score: {best_score}")
    
    print("\n4. Testing Reasoner...")
    reasoner = FuzzyPrologReasoner()
    reasoner.load_program("person(john). mortal(X) :- person(X).")
    answer, conf, trace = reasoner.query("person(john)")
    print(f"   Query: person(john) => {answer}, confidence: {conf}")
    assert answer == True
    
    print("\n" + "="*50)
    print("ALL TESTS PASSED!")
    print("="*50)


if __name__ == "__main__":
    main()
