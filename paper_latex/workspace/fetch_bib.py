#!/usr/bin/env python3
"""Fetch BibTeX entries for paper references using Semantic Scholar API."""
import sys
import json
import os

# Add skill directory to path
skill_dir = '/ai-inventor/.claude/skills/aii-semscholar-bib/scripts'
sys.path.insert(0, skill_dir)

from aii_semscholar_bib__fetch import aii_semscholar_bib__fetch

# References extracted from the paper text
references = [
    {'arxiv': '2505.01081', 'author': 'MADIL', 'year': 2025},
    {'arxiv': '2508.06230', 'author': 'MML', 'year': 2025},
    {'title': 'NLProlog weak unification for Prolog', 'author': 'Weber', 'year': 2019},
    {'title': 'FOLIO: Natural Language Reasoning with First-Order Logic', 'author': 'Chen', 'year': 2022},
    {'title': 'CLUTRR: A Diagnostic Benchmark for Inductive Reasoning from Text', 'author': 'Sinha', 'year': 2019},
    {'title': 'Transformers as Soft Reasoners over Language', 'author': 'Clark', 'year': 2020},
    {'title': 'Owlready: Ontological Python programming', 'author': 'Lamy', 'year': 2017},
    {'title': 'Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks', 'author': 'Reimers', 'year': 2019},
]

# Call the function
result = aii_semscholar_bib__fetch(references)

if result['success']:
    print("=== BIBTEX ENTRIES ===")
    print(result['bib_text'])
    print("\n=== FAILED ENTRIES ===")
    if result['failed']:
        for f in result['failed']:
            print(f"  - {f}")
    else:
        print("  None")
    
    # Save to file
    with open('references.bib', 'w') as f:
        f.write(result['bib_text'])
    print("\nSaved to references.bib")
else:
    print(f"ERROR: {result.get('error', 'Unknown error')}")
    sys.exit(1)
