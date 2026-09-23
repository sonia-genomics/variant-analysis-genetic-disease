# Variant Analysis for Genetic Disease

## A Computational Genomics Pipeline for Identification, Annotation, and Prioritization of Disease-Associated Variants from NGS Data

---

#  Overview

This project implements a complete end-to-end computational pipeline for analyzing genetic variants derived from Next-Generation Sequencing (NGS) data.

The workflow focuses on:

- Variant filtering and quality control  
- Clinical annotation using ClinVar logic  
- Disease gene prioritization  
- Pathogenicity scoring  
- Population frequency filtering (gnomAD concept)  
- Visualization and biological interpretation  

This pipeline is designed for applications in:

- Hereditary disease research  
- Cancer genomics  
- Rare disease analysis  
- Translational bioinformatics  

---

# Research Objectives

This study focuses on clinically relevant genes:

- Breast Cancer: BRCA1, BRCA2, TP53  
- Spinal Muscular Atrophy (SMA): SMN1  

These represent:

- Complex polygenic disease (cancer)  
- Monogenic disorder (SMA)  

---

# Pipeline Workflow

```text
Raw VCF Data
    ↓
Quality Filtering (DP, QUAL)
    ↓
ClinVar Annotation (CLNSIG, Gene Mapping)
    ↓
Gene Prioritization
    ↓
Variant Scoring System
    ↓
gnomAD-style Frequency Filtering (Rare Variants)
    ↓
Visualization & Reporting
    ↓
Final Candidate Variant List
```

---

# Methodology

## 1. VCF Parsing
Extraction of variant-level information:
- Chromosome (CHROM)
- Position (POS)
- Reference / Alternate alleles
- Quality score (QUAL)

---

## 2. Variant Filtering
Quality-based filtering criteria:
- QUAL > 30
- DP > 10

This ensures removal of low-confidence sequencing artifacts.

---

## 3. ClinVar Annotation
Variants are annotated using clinical metadata:
- CLNSIG (Pathogenic, Likely pathogenic, Benign, Uncertain)
- Gene association (GENEINFO)

This enables clinically relevant interpretation.

---

## 4. Variant Scoring System

Each variant is assigned a pathogenicity score:

| Feature | Score |
|---|---|
| Pathogenic | +5 |
| Likely Pathogenic | +4 |
| Disease gene | +3 |
| Uncertain significance | +1 |
| Benign | -2 |

Variants are ranked based on cumulative scores.

---

## 5. Population Frequency Filtering (gnomAD Logic)

Rare variant prioritization:
- AF < 0.01 → retained
- AF ≥ 0.01 → filtered out

This step reduces common polymorphisms.

---

## 6. Visualization

Generated plots include:
- Variant count distribution
- QUAL score distribution
- Gene-wise variant distribution
- Clinical significance distribution
- Chromosome-wise variant mapping

---

# Results

The pipeline outputs:

- Filtered high-confidence variant set  
- Clinically annotated variant dataset  
- Ranked pathogenic variants  
- Rare disease candidate variants  
- Visualization figures for interpretation  

---

# Biological Interpretation

This pipeline supports genotype–phenotype interpretation:

- BRCA1/BRCA2: DNA repair deficiency → breast cancer susceptibility  
- TP53: Tumor suppressor dysfunction → cancer progression  
- SMN1: Motor neuron degeneration → SMA pathology  

---

# Tools & Technologies

### Programming
- Python
- Pandas
- Matplotlib

### Concepts
- VCF processing  
- Variant filtering  
- Clinical annotation (ClinVar)  
- Population genetics (gnomAD concept)  
- Variant prioritization scoring  

---

# Repository Structure

```
scripts/
    0.1.VCF-level filtering.sh
    0.2.functional_annotation.sh
    1.vcf_parser.py
    2.variant_qc.py
    3.gene_prioritization.py
    4.clinvar_annotation.py
    5.summary_report.py
    6.variant_consequence.py
    7.variant_scoring.py
    8.1.download_gnomad_subset.sh
    8.2.gnomad_filter.py
    9.variant_visualization.py
    10.clean_results.py

results/
    scored_variants.csv
    rare_variants.csv
    plots/

notebooks/
    variant_analysis_report.ipynb

run_pipeline.sh
```

---

# How to Run

## Step 1 — Clone repository
```bash
git clone https://github.com/sonia-genomics/variant-analysis-genetic-disease
cd variant-analysis-genetic-disease
```

## Step 2 — Run full pipeline
```bash
chmod +x run_pipeline.sh
./run_pipeline.sh
```

---

# Scientific Significance

This project demonstrates a translational genomics workflow bridging:

```
NGS Data → Computational Analysis → Clinical Interpretation
```

It reflects methodologies used in:

- Clinical genomics laboratories  
- Cancer research pipelines  
- Rare disease diagnostics  
- Bioinformatics research workflows  

---

# Future Improvements

- Integration of VEP / ANNOVAR annotation tools  
- Functional prediction (SIFT, PolyPhen, CADD)  
- Snakemake / Nextflow workflow automation  
- Machine learning-based variant classification  
- Multi-omics integration (RNA-seq + genomics)  

---

# Author

**Sonia**  
MSc Biotechnology  
Bioinformatics & Genomics  

Aspiring researcher in:

- Cancer Genomics
- Transcriptomics
- Computational Biology
- Precision Medicine 

---

# Research Value

This project demonstrates:

✔ End-to-end NGS pipeline design  
✔ Clinical variant interpretation  
✔ Disease gene prioritization  
✔ Bioinformatics workflow engineering  
✔ Research-grade documentation  

---

# Status

✔ Pipeline Implemented  
✔ Clinical Annotation Integrated  
✔ Variant Scoring System Built  
✔ Rare Variant Filtering Added  
✔ Visualization Completed  
✔ Reproducible Workflow Ready  
```