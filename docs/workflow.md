# Variant Analysis Workflow

This project follows a standard NGS variant analysis pipeline.

---

## Pipeline Overview

```text
FASTQ (Raw Sequencing Data)
        ↓
Quality Control (FastQC concept)
        ↓
Alignment (BWA / STAR concept)
        ↓
Variant Calling
        ↓
VCF File
        ↓
Quality Filtering (DP, QUAL)
        ↓
ClinVar Annotation (Clinical Significance)
        ↓
Gene Prioritization (BRCA1, TP53, SMN1)
        ↓
Variant Scoring System
        ↓
gnomAD Frequency Filtering (Rare Variants)
        ↓
Final Candidate Variants
        ↓
Visualization + Biological Interpretation
```

---

## Interpretation

Each stage progressively reduces noise and increases biological relevance, enabling identification of disease-associated variants.