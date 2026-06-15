# Dataset Acquisition Summary

## Overview
Successfully acquired and standardized 5 datasets for the neuro-symbolic FOL translation pipeline evaluation.

## Acquired Datasets

### 1. FOLIO (Yale-LILY/FOLIO)
- **Source**: GitHub (https://github.com/Yale-LILY/FOLIO)
- **Size**: 1,208 examples (train: 1004, validation: 204)
- **Format**: Standardized JSON with schema {id, text, gold_fol, metadata}
- **Gold FOL**: YES - Dataset includes first-order logic annotations in `premises-FOL` field
- **File**: `temp/datasets/standardized/folio/folio_standardized.json`
- **Status**: ✅ Complete with gold FOL

### 2. RuleTaker (tasksource/ruletaker)
- **Source**: HuggingFace Hub (tasksource/ruletaker)
- **Size**: 10,000 examples (limited from 480,152)
- **Format**: Standardized JSON with schema {id, text, gold_fol, metadata}
- **Gold FOL**: NO - Marked with `needs_fol_conversion: true`
- **File**: `temp/datasets/standardized/ruletaker/ruletaker_standardized.json`
- **Status**: ✅ Downloaded and standardized

### 3. ProofWriter (tasksource/proofwriter)
- **Source**: HuggingFace Hub (tasksource/proofwriter)
- **Size**: 10,000 examples (limited from 585,552)
- **Format**: Standardized JSON with schema {id, text, gold_fol, metadata}
- **Gold FOL**: NO - Has proofs in `allProofs` field, marked with `needs_fol_conversion: true`
- **File**: `temp/datasets/standardized/proofwriter/proofwriter_standardized.json`
- **Status**: ✅ Downloaded and standardized

### 4. CLUTRR (nnonta/clutrr)
- **Source**: HuggingFace Hub (nnonta/clutrr)
- **Size**: 3,151 examples
- **Format**: Standardized JSON with schema {id, text, gold_fol, metadata}
- **Gold FOL**: NO - Has family relationships in `story_edges`, marked with `needs_fol_conversion: true`
- **File**: `temp/datasets/standardized/clutrr/clutrr_standardized.json`
- **Status**: ✅ Downloaded and standardized

### 5. Custom Professional Documents
- **Source**: Expert-created synthetic data
- **Size**: 10 examples
- **Format**: Standardized JSON with schema {id, text, gold_fol, metadata}
- **Gold FOL**: YES - Includes Prolog-compatible FOL clauses
- **Document Types**: Legal clauses, news snippets, contracts
- **File**: `temp/datasets/custom/custom_standardized.json`
- **Status**: ✅ Complete with gold FOL (Prolog syntax)

## Dataset Statistics

| Dataset | Examples | Has Gold FOL | Total Size |
|---------|-----------|---------------|------------|
| FOLIO | 1,208 | ✅ Yes | 1.12 MB |
| RuleTaker | 10,000 | ❌ No | 6.49 MB |
| ProofWriter | 10,000 | ❌ No | 6.57 MB |
| CLUTRR | 3,151 | ❌ No | 1.42 MB |
| Custom | 10 | ✅ Yes (Prolog) | 0.01 MB |
| **Total** | **24,369** | | **15.63 MB** |

## Standardization Details

All datasets standardized to target schema:
```json
{
  "id": "string (unique)",
  "text": "string (500-3000 chars)",
  "gold_fol": "list of strings (FOL clauses)",
  "metadata": {
    "source": "string",
    "split": "string",
    "...additional fields..."
  }
}
```

## Splits Created

For each dataset, created 3 splits:
- **preview**: 3 examples with truncated text (for quick inspection)
- **mini**: 10 examples with full content (for development/testing)
- **full**: All examples (for actual experiments)

## Validation Results

✅ **Schema validation**: All datasets passed
✅ **File sizes**: Total 15.63 MB (under 300MB limit)
✅ **Sample verification**: Manually verified samples from each dataset
⚠️ **Prolog syntax**: Not validated (SWI-Prolog not installed) - FOLIO uses FOL notation, not Prolog

## Next Steps

1. **Convert missing FOL**: RuleTaker, ProofWriter, and CLUTRR need FOL conversion
2. **Expand custom dataset**: Increase from 10 to 20-30 examples
3. **Install SWI-Prolog**: For proper Prolog syntax validation
4. **Create combined dataset**: Merge all benchmarks into single evaluation set

## File Inventory

```
temp/datasets/
├── clutrr/
│   └── clutrr_train.json
├── custom/
│   ├── custom_standardized.json
│   ├── mini_custom_standardized.json
│   └── preview_custom_standardized.json
├── folio/
│   ├── folio-train.json
│   └── folio-validation.json
├── proofwriter/
│   └── proofwriter_train.json
├── ruletaker_hf/
│   └── ruletaker_train.json
└── standardized/
    ├── clutrr/
    │   ├── clutrr_standardized.json
    │   ├── mini_clutrr_standardized.json
    │   └── preview_clutrr_standardized.json
    ├── folio/
    │   ├── folio_standardized.json
    │   ├── mini_folio_standardized.json
    │   └── preview_folio_standardized.json
    ├── proofwriter/
    │   ├── mini_proofwriter_standardized.json
    │   ├── preview_proofwriter_standardized.json
    │   └── proofwriter_standardized.json
    └── ruletaker/
        ├── mini_ruletaker_standardized.json
        ├── preview_ruletaker_standardized.json
        └── ruletaker_standardized.json
```

## Research Provenance

- **FOLIO**: Paper published at EMNLP 2022 (arXiv:2209.00840)
- **RuleTaker**: Paper published at IJCAI 2020
- **ProofWriter**: Paper published at ACL 2021 Findings
- **CLUTRR**: Paper published at EMNLP 2019

All datasets are from reputable sources with established citations in the literature.
