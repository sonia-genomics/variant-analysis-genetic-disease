#!/bin/bash

echo "Starting Variant Analysis Pipeline..."
# -------------------------
# Step 0: VCF_Filtering and annotation
# -------------------------
echo "Step 0.1: VCF_Filtering"
bash scripts/0.1.VCF-level filtering.sh

echo "Step 0.2: VCF_annotation"
bash scripts/0.2.functional_annotation.sh

# -------------------------
# Step 1: VCF --> CSV
# -------------------------
echo "Step 1: VCF Parsing"
python scripts/1.vcf_parser.py

# -------------------------
# Step 2: Filtering
# -------------------------
echo "Step 2: Variant Filtering"
python scripts/2.variant_qc.py

# -------------------------
# Step 3: Gene Prioritization
# -------------------------
echo "Step 3: Gene Prioritization"
python scripts/3.gene_prioritization.py

# -------------------------
# Step 4: ClinVar Annotation
# -------------------------
echo "Step 4: ClinVar Annotation"
python scripts/4.clinvar_annotation.py

# -------------------------
# Step 5: Summary Report
# -------------------------
echo "Step 5: Summary Report"
python scripts/5.summary_report.py

# -------------------------
# Step 6: Add variant consequence categories (missense, nonsense, splice)
# -------------------------
echo "Step 6: Add variant consequence categories (missense, nonsense, splice)"
python scripts/6.variant_consequence.py

# -------------------------
# Step 7: Scoring System
# -------------------------
echo "Step 7: Variant Scoring"
python scripts/7.variant_scoring.py

# -------------------------
# Step 8: gnomAD Filtering
# -------------------------
echo "Step 8: Rare Variant Filtering"
# Optional:
# Rebuild only when changing genes/regions

# bash scripts/8.1.download_gnomad_subset.sh
python scripts/8.2.gnomad_filter.py

# -------------------------
# Step 9: Visualization
# -------------------------
echo "Step 9: Visualization"
python scripts/9.variant_visualization.py

#----------------------------
# Step 10: Clean summarized results
#----------------------------
echo "Step 10: Clean summarized results"
python scripts/10.clean_results.py

echo " Pipeline completed successfully!"

