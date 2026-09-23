import pandas as pd
import re

INPUT_FILE = "./results/raw_variants.csv"
OUTPUT_FILE = "./results/filtered_variants.csv"

chunk_size = 50000
first_write = True

print("Filtering variants...")

# -----------------------------
# EXTRACT DP
# -----------------------------
def extract_dp(info):

    match = re.search(r"DP=([0-9]+)", str(info))

    if match:
        return int(match.group(1))

    return 0

# -----------------------------
# PROCESS CHUNKS
# -----------------------------
for chunk in pd.read_csv(
    INPUT_FILE,
    chunksize=chunk_size
):

    chunk["DP"] = chunk["INFO"].apply(extract_dp)

    filtered = chunk[
        (chunk["QUAL"] > 20) 
    ]

    if first_write:

        filtered.to_csv(
            OUTPUT_FILE,
            index=False,
            mode="w"
        )

        first_write = False

    else:

        filtered.to_csv(
            OUTPUT_FILE,
            index=False,
            mode="a",
            header=False
        )

    print(f"Processed chunk: {len(filtered)} variants")

print("Variant filtering completed!")