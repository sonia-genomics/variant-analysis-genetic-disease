#!/bin/bash

set -e

INPUT_VCF="./results/filtered.vcf.gz"

OUTPUT_VCF="./results/annotated.vcf"

echo "🧬 Running snpEff annotation..."

bcftools view \
-r chr5,chr13,chr17 \
-Oz \
-o ./results/target_regions.vcf.gz \
$INPUT_VCF

tabix -p vcf ./results/target_regions.vcf.gz

snpEff \
-Xmx2g \
-noStats \
GRCh38.99 \
./results/target_regions.vcf.gz \
> $OUTPUT_VCF


echo "Functional annotation completed!"