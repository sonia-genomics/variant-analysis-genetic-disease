import pandas as pd
import re

INPUT_FILE = "./results/rare_variants.csv"

OUTPUT_FILE = (
    "./results/"
    "final_prioritized_variants.csv"
)

print("Creating clean results table...")

df = pd.read_csv(INPUT_FILE)

# -----------------------------
# EXTRACT CONSEQUENCE
# -----------------------------
def extract_consequence(info):

    match = re.search(
        r"ANN=[^|]*\|([^|]+)",
        str(info)
    )

    if match:
        return match.group(1)

    return "Unknown"

df["CONSEQUENCE"] = df[
    "INFO"
].apply(extract_consequence)


clean_df = df[[
    "CHROM",
    "POS",
    "REF",
    "ALT",
    "DISEASE_GENE",
    "CONSEQUENCE",
    "CLNSIG",
    "SCORE",
    "GNOMAD_AF",
    "PRIORITY"
]]

# Rename columns
clean_df.columns = [
    "Chromosome",
    "Position",
    "Reference",
    "Alternate",
    "Gene",
    "Consequence",
    "Clinical_Significance",
    "Pathogenicity_Score",
    "gnomAD_AF",
    "Priority"
]

# Save
clean_df.to_csv(
    OUTPUT_FILE,
    index=False
)

print("Clean results exported!")