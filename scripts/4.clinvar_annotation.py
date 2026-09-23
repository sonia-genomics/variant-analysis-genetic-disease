import pandas as pd
import gzip
import re

INPUT_FILE = "./results/candidate_variants.csv"

CLINVAR_VCF = "./data/reference/clinvar.vcf.gz"

OUTPUT_FILE = "./results/clinvar_annotated_variants.csv"

chunk_size = 20000

first_write = True

print("Loading ClinVar database...")

clinvar_dict = {}

with gzip.open(CLINVAR_VCF, "rt") as f:

    for line in f:

        if line.startswith("#"):
            continue

        cols = line.strip().split("\t")

        key = (
            f"{cols[0]}_"
            f"{cols[1]}_"
            f"{cols[3]}_"
            f"{cols[4]}"
        )

        clinvar_dict[key] = cols[7]

print(
    "ClinVar variants loaded:",
    len(clinvar_dict)
)

def extract_clnsig(info):

    match = re.search(
        r"CLNSIG=([^;]+)",
        str(info)
    )

    if match:
        return match.group(1)

    return "Unknown"

for chunk in pd.read_csv(
    INPUT_FILE,
    chunksize=chunk_size
):

    chunk["VARIANT_KEY"] = (
        chunk["CHROM"].astype(str) + "_" +
        chunk["POS"].astype(str) + "_" +
        chunk["REF"].astype(str) + "_" +
        chunk["ALT"].astype(str)
    )

    annotations = []

    for key in chunk["VARIANT_KEY"]:

        if key in clinvar_dict:
            annotations.append(
                clinvar_dict[key]
            )

        else:
            annotations.append(
                "NOT_FOUND"
            )

    chunk["CLINVAR_INFO"] = annotations

    chunk["CLNSIG"] = chunk[
        "CLINVAR_INFO"
    ].apply(extract_clnsig)

    if first_write:

        chunk.to_csv(
            OUTPUT_FILE,
            index=False,
            mode="w"
        )

        first_write = False

    else:

        chunk.to_csv(
            OUTPUT_FILE,
            index=False,
            mode="a",
            header=False
        )

    print(
        f"Annotated variants: "
        f"{len(chunk)}"
    )

print("ClinVar annotation completed!")