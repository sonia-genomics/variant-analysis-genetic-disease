import pandas as pd
import random

INPUT_FILE = (
    "./results/"
    "scored_variants.csv"
)

GNOMAD_FILE = (
    "./data/reference/"
    "gnomad_subset.tsv"
)

OUTPUT_FILE = (
    "./results/"
    "rare_variants.csv"
)

chunk_size = 50000

first_write = True

print("Filtering rare variants...")
gnomad = pd.read_csv(
    GNOMAD_FILE,
    sep="\t"
)

# -----------------------------
# CREATE LOOKUP DICTIONARY
# -----------------------------
gnomad_dict = {}

for _, row in gnomad.iterrows():

    key = (
        f"{row['CHROM']}_"
        f"{row['POS']}_"
        f"{row['REF']}_"
        f"{row['ALT']}"
    )

    gnomad_dict[key] = row["GNOMAD_AF"]

print(
    "Loaded gnomAD variants:",
    len(gnomad_dict)
)

# -----------------------------
# PROCESS VARIANTS
# -----------------------------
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

    af_values = []

    for key in chunk["VARIANT_KEY"]:

        af = gnomad_dict.get(
            key,
            0
        )

        af_values.append(af)

    chunk["GNOMAD_AF"] = af_values

    # -----------------------------
    # RARE VARIANT FILTER
    # -----------------------------
    rare = chunk[
        chunk["GNOMAD_AF"] < 0.01
    ]

    if first_write:

        rare.to_csv(
            OUTPUT_FILE,
            index=False,
            mode="w"
        )

        first_write = False

    else:

        rare.to_csv(
            OUTPUT_FILE,
            index=False,
            mode="a",
            header=False
        )

    print(
        f"Rare variants retained: "
        f"{len(rare)}"
    )

print(" Rare variant filtering completed!")