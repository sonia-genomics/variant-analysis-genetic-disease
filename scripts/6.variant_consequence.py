import pandas as pd
import re

INPUT_FILE = (
    "./results/"
    "clinvar_annotated_variants.csv"
)

OUTPUT_FILE = (
    "./results/"
    "functional_variants.csv"
)

chunk_size = 50000

first_write = True

print("Extracting variant consequences...")

# -----------------------------
# CONSEQUENCE EXTRACTION
# -----------------------------
def extract_consequence(info):

    info = str(info)

    # Search ANN field
    match = re.search(
        r"ANN=[^|]*\|([^|]+)",
        info
    )

    if match:

        consequence = match.group(1)

        return consequence

    return "Unknown"

# -----------------------------
# CONSEQUENCE CLASSIFICATION
# -----------------------------
def classify_consequence(consequence):

    consequence = str(consequence)

    if "missense_variant" in consequence:
        return "Missense"

    elif "stop_gained" in consequence:
        return "Nonsense"

    elif "splice" in consequence:
        return "Splice"

    elif "synonymous_variant" in consequence:
        return "Synonymous"

    elif "frameshift_variant" in consequence:
        return "Frameshift"

    return "Other"

# -----------------------------
# PROCESS CHUNKS
# -----------------------------
for chunk in pd.read_csv(
    INPUT_FILE,
    chunksize=chunk_size
):

    chunk["CONSEQUENCE"] = chunk[
        "INFO"
    ].apply(extract_consequence)

    chunk["FUNCTIONAL_CLASS"] = chunk[
        "CONSEQUENCE"
    ].apply(classify_consequence)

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
        f"Processed variants: "
        f"{len(chunk)}"
    )

print("Variant consequence analysis completed!")