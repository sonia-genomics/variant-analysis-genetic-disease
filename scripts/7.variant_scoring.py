import pandas as pd

INPUT_FILE = "./results/clinvar_annotated_variants.csv"
OUTPUT_FILE = "./results/scored_variants.csv"

# Disease-relevant genes
GENES = ["BRCA1", "BRCA2", "TP53", "SMN1"]


# -----------------------------
# SCORING FUNCTION
# -----------------------------
def compute_score(row):

    score = 0

    clnsig = str(row.get("CLNSIG", "")).lower()
    gene = str(row.get("DISEASE_GENE", ""))

    # 1. Clinical significance scoring
    if "pathogenic" in clnsig and "likely" not in clnsig:
        score += 5
    elif "likely_pathogenic" in clnsig:
        score += 4
    elif "benign" in clnsig:
        score -= 2
    elif "uncertain" in clnsig or "unknown" in clnsig:
        score += 1

    # 2. Gene importance scoring
    if gene in GENES:
        score += 3

    return score


# -----------------------------
# PRIORITY LEVEL ASSIGNMENT
# -----------------------------
def assign_priority(score):

    if score >= 7:
        return "HIGH PRIORITY"
    elif score >= 4:
        return "MEDIUM PRIORITY"
    elif score >= 1:
        return "LOW PRIORITY"
    else:
        return "IGNORE"


# -----------------------------
# MAIN PIPELINE
# -----------------------------
if __name__ == "__main__":

    df = pd.read_csv(INPUT_FILE)

    # Compute scores
    df["SCORE"] = df.apply(compute_score, axis=1)

    # Assign priority
    df["PRIORITY"] = df["SCORE"].apply(assign_priority)

    # Sort by score (IMPORTANT for research use)
    df = df.sort_values(by="SCORE", ascending=False)

    # Summary
    print("\nScore distribution:")
    print(df["PRIORITY"].value_counts())

    print("\nTop 10 variants:")
    print(df[["CHROM", "POS", "DISEASE_GENE", "CLNSIG", "SCORE", "PRIORITY"]].head(10))

    df.to_csv(OUTPUT_FILE, index=False)

    print("\nVariant scoring completed successfully!")