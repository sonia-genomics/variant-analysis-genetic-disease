#!/bin/bash

cut -d',' -f1,2 results/candidate_variants.csv
python - <<EOF
import pandas as pd

df = pd.read_csv(
    "results/candidate_variants.csv"
)

df[["CHROM","POS"]].drop_duplicates().to_csv(
    "results/variant_positions.tsv",
    sep="\t",
    index=False,
    header=False
)
EOF

set -e

INPUT="results/variant_positions.tsv"

OUTPUT="data/reference/gnomad_subset.tsv"

echo -e "CHROM\tPOS\tREF\tALT\tGNOMAD_AF" > $OUTPUT

while IFS=$'\t' read -r CHROM POS
do

URL="https://storage.googleapis.com/gcp-public-data--gnomad/release/3.1.2/vcf/genomes/gnomad.genomes.v3.1.2.sites.${CHROM}.vcf.bgz"

bcftools query \
-f '%CHROM\t%POS\t%REF\t%ALT\t%INFO/AF\n' \
-r ${CHROM}:${POS}-${POS} \
$URL \
>> $OUTPUT

done < $INPUT

echo "gnomAD subset created!"