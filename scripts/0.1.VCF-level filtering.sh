#!/bin/bash

INPUT_VCF="./data/raw/HG001_GRCh38_1_22_v4.2.1_benchmark.vcf.gz"

OUTPUT_VCF="./results/filtered.vcf.gz"

echo "Filtering variants..."

bcftools filter \
-i 'QUAL>30' \
-Oz \
-o $OUTPUT_VCF \
$INPUT_VCF

tabix -p vcf $OUTPUT_VCF

echo "Variant filtering completed!"