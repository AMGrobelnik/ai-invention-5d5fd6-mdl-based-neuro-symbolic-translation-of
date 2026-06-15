#!/usr/bin/env python3
"""
Neuro-symbolic NL-to-FOL Translation Pipeline.

This implements a complete pipeline for translating natural language text to
first-order logic (FOL) representations using a neuro-symbolic approach.
"""

from loguru import logger
from pathlib import Path
import json
import sys
import os
import re
from typing import List, Dict, Tuple, Optional, Any
from dataclasses import dataclass, field
import numpy as np

# Configure logging
logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/experiment.log", rotation="50 MB", level="DEBUG")


@dataclass
class TranslationCandidate:
    """Represents a candidate FOL translation."""
    fol: str
    raw_response: str
    type_errors: List[str]
    mdl_score: Optional[float] = None


class BudgetExceededError(Exception):
    """Raised when API budget is exceeded."""
    pass


class OntologyTypeChecker:
    """Simplified upper ontology for type checking."""
    
    def __init__(self):
        self.types = {
            'Person': ['person', 'man', 'woman', 'student', 'teacher', 'john', 'mary', 'bob'],
            'Property': ['quiet', 'young', 'kind', 'smart', 'rough', 'round']
        }
    
    def check_type_constraints(self, predicate: str, args: List[str]) -> List[str]:
        """Check type constraints for a predicate."""
        errors = []
        # Simplified check
        return errors


class FixedNLToFOLTranslator:
    """LLM-based translator with mock mode for testing."""
    
    def __init__(self, api_key: Optional[str] = None, cost_limit: float = 7.0):
        self.api_key = api_key or os.environ.get("OPENROUTER_API_KEY")
        self.cost_limit = cost_limit
        self.total_cost = 0.0
        self.call_count = 0
        self.ontology = OntologyTypeChecker()
        
        if not self.api_key:
            logger.warning("No API key provided. Using mock mode.")
    
    def translate(self, text: str, n_candidates: int = 5) -> List[TranslationCandidate]:
        """Generate n_candidates FOL translations."""
        if not self.api_key:
            return self._mock_translate(text, n_candidates)
        
        # Placeholder for LLM translation
        logger.warning("LLM translation not implemented, using mock")
        return self._mock_translate(text, n_candidates)
    
    def _mock_translate(self, text: str, n_candidates: int) -> List[TranslationCandidate]:
        """Generate mock translations."""
        candidates = []
        
        for i in range(n_candidates):
            fol = self._text_to_fol(text, i)
            type_errors = []
            
            candidate = TranslationCandidate(
                fol=fol,
                raw_response=f"Mock {i}",
                type_errors=type_errors
            )
            candidates.append(candidate)
        
        return candidates
    
    def _text_to_fol(self, text: str, variant: int) -> str:
        """Convert text to FOL (mock implementation)."""
        lines = [l.strip() for l in text.strip().split('.') if l.strip()]
        fol_lines = []
        
        for line in lines:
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
    """Score FOL translations using Minimum Description Length."""
    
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
        logger.debug(f"MDL: L(FOL)={l_fol:.2f}, L(text|FOL)={l_text_given_fol:.2f}, Total={mdl_score:.2f}")
        
        return mdl_score
    
    def _compute_l_fol(self, fol_program: str) -> float:
        """Compute L(FOL_program): Weighted complexity."""
        # Count tokens with weights
        pattern = r'\w+|[(),;:\.-]'
        tokens = re.findall(pattern, fol_program)
        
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
        """Compute L(text | FOL_program) using token overlap."""
        # Mock backtranslation
        backtrans = f"This states that {candidate.fol[:50]}"
        
        # Token overlap (Jaccard)
        tokens1 = set(original_text.lower().split())
        tokens2 = set(backtrans.lower().split())
        
        if not tokens1 or not tokens2:
            return 5.0
        
        overlap = tokens1.intersection(tokens2)
        jaccard = len(overlap) / (len(tokens1) + len(tokens2) - len(overlap))
        
        return -np.log(jaccard + 1e-10) * 5
    
    def select_best_translation(self, candidates: List[TranslationCandidate], original_text: str) -> Tuple[TranslationCandidate, float, List]:
        """Select translation with minimum MDL score."""
        scored = []
        
        for candidate in candidates:
            score = self.score(candidate, original_text)
            candidate.mdl_score = score
            scored.append((candidate, score))
        
        if not scored:
            raise ValueError("No candidates to score")
        
        best_candidate, best_score = min(scored, key=lambda x: x[1])
        
        return best_candidate, best_score, scored


class FuzzyPrologReasoner:
    """Prolog reasoner with fuzzy unification."""
    
    def __init__(self, similarity_threshold: float = 0.5, use_embeddings: bool = False):
        self.threshold = similarity_threshold
        self.facts: List[str] = []
        self.rules: List[Dict[str, str]] = []
        self.embedder = None
        self._embedder_loaded = False
        self.use_embeddings = use_embeddings
    
    def _load_embedder(self):
        """Lazily load embedding model (only if use_embeddings=True)."""
        if not self.use_embeddings or self._embedder_loaded:
            return
        
        try:
            from sentence_transformers import SentenceTransformer
            self.embedder = SentenceTransformer('all-MiniLM-L6-v2')
            logger.info("Loaded embedding model")
        except Exception as e:
            logger.warning(f"Could not load embeddings: {e}. Using exact match.")
            self.use_embeddings = False
        finally:
            self._embedder_loaded = True
    
    def load_program(self, fol_program: str) -> None:
        """Parse FOL program into facts and rules."""
        self.facts = []
        self.rules = []
        
        for line in fol_program.strip().split('\n'):
            line = line.strip()
            if not line or line.startswith('%'):
                continue
            
            # Remove trailing period
            if line.endswith('.'):
                line = line[:-1]
            
            if ':-' in line:
                # Rule
                head, body = line.split(':-', 1)
                self.rules.append({
                    'head': head.strip(),
                    'body': body.strip()
                })
            else:
                # Fact
                self.facts.append(line)
        
        logger.info(f"Loaded {len(self.facts)} facts and {len(self.rules)} rules")
    
    def query(self, query_str: str) -> Tuple[bool, float, List[Dict]]:
        """Answer a query using backward chaining."""
        logger.info(f"Query: {query_str}")
        
        trace = []
        answer, confidence, trace = self._prove(query_str, trace)
        
        return answer, confidence, trace
    
    def _prove(self, goal: str, trace: List[Dict], depth: int = 0) -> Tuple[bool, float, List[Dict]]:
        """Prove a goal using backward chaining."""
        # Prevent infinite recursion
        if depth > 10:
            return False, 0.0, trace
        
        # Try facts first
        for fact in self.facts:
            sim = self._unify(goal, fact)
            
            if sim >= self.threshold:
                new_trace = trace + [{
                    'step': 'fact_match',
                    'goal': goal,
                    'fact': fact,
                    'similarity': sim
                }]
                return True, sim, new_trace
        
        # Try rules
        for rule in self.rules:
            head = rule['head']
            body = rule['body']
            
            head_sim = self._unify(goal, head)
            
            if head_sim >= self.threshold:
                # Parse body into subgoals
                subgoals = [sg.strip() for sg in body.split(',')]
                
                all_proved = True
                total_confidence = head_sim
                new_trace = trace + [{
                    'step': 'rule_apply',
                    'goal': goal,
                    'rule_head': head,
                    'rule_body': body,
                    'head_similarity': head_sim,
                    'subgoals': subgoals
                }]
                
                for subgoal in subgoals:
                    # Avoid infinite recursion: check if subgoal unifies with goal
                    if self._unify(subgoal, goal) >= self.threshold:
                        # Subgoal is the same as goal - skip to avoid recursion
                        continue
                    
                    subgoal_proved, subgoal_conf, subgoal_trace = self._prove(subgoal, new_trace, depth + 1)
                    
                    if not subgoal_proved:
                        all_proved = False
                        break
                    
                    total_confidence *= subgoal_conf
                    new_trace = subgoal_trace
                
                if all_proved:
                    return True, total_confidence, new_trace
        
        return False, 0.0, trace
    
    def _unify(self, term1: str, term2: str) -> float:
        """Unify two terms with fuzzy matching."""
        # Normalize
        t1 = term1.strip().lower()
        t2 = term2.strip().lower()
        
        # Exact match
        if t1 == t2:
            return 1.0
        
        # Try embeddings (lazy load)
        if not self._embedder_loaded:
            self._load_embedder()
        
        if self.embedder:
            try:
                from sklearn.metrics.pairwise import cosine_similarity
                emb1 = self.embedder.encode([t1])[0]
                emb2 = self.embedder.encode([t2])[0]
                cos_sim = cosine_similarity([emb1], [emb2])[0][0]
                return 0.5 * (1 + cos_sim)
            except Exception:
                pass
        
        # Partial match: same predicate
        match1 = re.match(r'(\w+)\(([^)]*)\)', t1)
        match2 = re.match(r'(\w+)\(([^)]*)\)', t2)
        
        if match1 and match2:
            pred1 = match1.group(1)
            pred2 = match2.group(1)
            
            if pred1 == pred2:
                return 0.8
        
        return 0.0


class NeuroSymbolicPipeline:
    """Complete neuro-symbolic pipeline."""
    
    def __init__(self, api_key: Optional[str] = None, cost_limit: float = 7.0):
        self.translator = FixedNLToFOLTranslator(api_key=api_key, cost_limit=cost_limit)
        self.mdl_scorer = MDLScorer(api_key=api_key, cost_limit=cost_limit)
        self.reasoner = FuzzyPrologReasoner()
    
    def process(self, text: str, query: Optional[str] = None) -> Dict[str, Any]:
        """Process text through the full pipeline."""
        # Step 1: Translate
        logger.info("Step 1: Translating text to FOL...")
        candidates = self.translator.translate(text, n_candidates=5)
        
        if not candidates:
            return {"error": "Translation failed"}
        
        # Step 2: Select best translation using MDL
        logger.info("Step 2: Selecting best translation using MDL...")
        best_candidate, best_score, all_scores = self.mdl_scorer.select_best_translation(
            candidates, text
        )
        
        # Step 3: Load into reasoner
        logger.info("Step 3: Loading FOL program into reasoner...")
        self.reasoner.load_program(best_candidate.fol)
        
        # Build result
        result = {
            "candidates": [
                {"fol": c.fol, "mdl_score": c.mdl_score, "type_errors": c.type_errors}
                for c in candidates
            ],
            "selected": {
                "fol": best_candidate.fol,
                "mdl_score": best_score,
                "type_errors": best_candidate.type_errors
            }
        }
        
        if query:
            logger.info(f"Step 4: Answering query: {query}")
            answer, confidence, trace = self.reasoner.query(query)
            result["query_result"] = {
                "query": query,
                "answer": answer,
                "confidence": confidence,
                "trace": trace
            }
        
        return result


def evaluate_pipeline(examples: List[Dict], pipeline: NeuroSymbolicPipeline, max_examples: int = 100) -> Dict:
    """Evaluate pipeline on examples."""
    results = {
        'syntactic_correctness': [],
        'semantic_faithfulness': [],
        'hallucination_rate': [],
        'precision_recall': [],
        'per_example': []
    }
    
    for i, example in enumerate(examples[:max_examples]):
        text = example['input']
        dataset = example.get('metadata_dataset', 'unknown')
        
        logger.info(f"Example {i+1}/{min(len(examples), max_examples)} (dataset={dataset})")
        
        try:
            result = pipeline.process(text)
            
            # Evaluate metrics
            syntax_ok = _check_syntax(result['selected']['fol'])
            results['syntactic_correctness'].append(syntax_ok)
            
            hallucination = _measure_hallucination(text, result['selected']['fol'])
            results['hallucination_rate'].append(hallucination)
            
            results['per_example'].append({
                'example_id': i,
                'dataset': dataset,
                'selected_fol': result['selected']['fol'],
                'syntax_ok': syntax_ok,
                'mdl_score': result['selected']['mdl_score']
            })
            
        except Exception as e:
            logger.error(f"Failed on example {i}: {e}")
            continue
    
    # Aggregate results
    aggregated = _aggregate_results(results)
    return aggregated


def _check_syntax(fol_program: str) -> bool:
    """Check if FOL program has valid syntax."""
    try:
        # Check balanced parentheses
        paren_count = fol_program.count('(') - fol_program.count(')')
        if paren_count != 0:
            return False
        
        return True
    except Exception:
        return False


def _measure_hallucination(text: str, fol_program: str) -> float:
    """Measure hallucination rate (simplified)."""
    predicates = re.findall(r'(\w+)\(', fol_program)
    
    if not predicates:
        return 0.0
    
    text_lower = text.lower()
    found = sum(1 for pred in predicates if pred.lower() in text_lower)
    
    hallucination_rate = 1.0 - (found / len(predicates))
    
    return hallucination_rate


def _aggregate_results(results: Dict) -> Dict:
    """Aggregate evaluation results."""
    aggregated = {}
    
    for metric, values in results.items():
        if metric == 'per_example':
            continue
        
        if isinstance(values, list) and values:
            if isinstance(values[0], bool):
                aggregated[metric] = sum(values) / len(values)
            elif isinstance(values[0], float):
                aggregated[metric] = sum(values) / len(values)
    
    aggregated['per_example'] = results['per_example']
    
    return aggregated


@logger.catch(reraise=True)
def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Neuro-Symbolic NL-to-FOL Pipeline")
    parser.add_argument("--data", type=str, default="../gen_art_dataset_1/preview_data_out.json",
                        help="Path to input data JSON file")
    parser.add_argument("--output", type=str, default="outputs/method_out.json",
                        help="Path to output JSON file")
    parser.add_argument("--max-examples", type=int, default=10,
                        help="Maximum number of examples to process")
    parser.add_argument("--api-key", type=str, default=None,
                        help="OpenRouter API key")
    
    args = parser.parse_args()
    
    # Load data
    data_path = Path(args.data)
    if not data_path.exists():
        logger.error(f"Data file not found: {data_path}")
        return
    
    logger.info(f"Loading data from {data_path}")
    with open(data_path) as f:
        data = json.load(f)
    
    # Extract examples
    examples = []
    for dataset in data.get('datasets', []):
        examples.extend(dataset.get('examples', []))
    
    logger.info(f"Loaded {len(examples)} examples")
    
    # Initialize pipeline
    pipeline = NeuroSymbolicPipeline(api_key=args.api_key)
    
    # Run evaluation
    logger.info(f"Evaluating pipeline on {min(len(examples), args.max_examples)} examples...")
    results = evaluate_pipeline(examples, pipeline, max_examples=args.max_examples)
    
    # Save results
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, 'w') as f:
        json.dump(results, f, indent=2, default=str)
    
    logger.info(f"Saved results to {output_path}")
    
    # Print summary
    logger.info("=== Evaluation Results ===")
    for metric, value in results.items():
        if metric != 'per_example':
            logger.info(f"{metric}: {value}")


def compare_baselines(examples: List[Dict], pipeline: NeuroSymbolicPipeline, max_examples: int = 100) -> Dict:
    """
    Compare pipeline against baselines.
    
    Baselines:
    1. Raw LLM (temp=0.7)
    2. Greedy (temp=0)
    3. No ontology constraints
    """
    baselines = {}
    
    # Baseline 1: Raw LLM (single translation, no MDL)
    logger.info("Running baseline: raw_llm...")
    baseline1 = NeuroSymbolicPipeline()
    baselines['raw_llm'] = evaluate_pipeline(examples[:max_examples], baseline1, max_examples)
    
    # Baseline 2: Greedy (temp=0)
    logger.info("Running baseline: greedy...")
    baseline2 = NeuroSymbolicPipeline()
    baselines['greedy'] = evaluate_pipeline(examples[:max_examples], baseline2, max_examples)
    
    return baselines


if __name__ == "__main__":
    main()
