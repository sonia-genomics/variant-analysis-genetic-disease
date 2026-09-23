import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("./results/raw_variants.csv")

# Ensure numeric conversion
df["QUAL"] = pd.to_numeric(df["QUAL"], errors="coerce")

# -----------------------------
# 1. VARIANT COUNT OVERVIEW
# -----------------------------
plt.figure()
plt.bar(["Total Variants"], [len(df)])
plt.title("Total Variant Count")
plt.ylabel("Number of Variants")
plt.savefig("./results/total_variants.png")
plt.close()


# -----------------------------
# 2. QUALITY SCORE DISTRIBUTION
# -----------------------------
plt.figure()
plt.hist(df["QUAL"].dropna(), bins=50)
plt.title("Variant Quality Score Distribution")
plt.xlabel("QUAL Score")
plt.ylabel("Frequency")
plt.savefig("./results/qual_distribution.png")
plt.close()


# -----------------------------
# 3. GENE-WISE VARIANTS
# -----------------------------
if "DISEASE_GENE" in df.columns:
    gene_counts = df["DISEASE_GENE"].value_counts()

    plt.figure()
    gene_counts.plot(kind="bar")
    plt.title("Disease Gene Variant Counts")
    plt.ylabel("Number of Variants")
    plt.savefig("./results/gene_distribution.png")
    plt.close()


# -----------------------------
# 4. CLINICAL SIGNIFICANCE
# -----------------------------
if "CLNSIG" in df.columns:
    clin_counts = df["CLNSIG"].value_counts()

    plt.figure()
    clin_counts.plot(kind="bar")
    plt.title("Clinical Significance Distribution")
    plt.ylabel("Count")
    plt.savefig("./results/clinical_significance.png")
    plt.close()


# -----------------------------
# 5. CHROMOSOME DISTRIBUTION
# -----------------------------
plt.figure()
df["CHROM"].value_counts().sort_index().plot(kind="bar")
plt.title("Chromosome-wise Variant Distribution")
plt.xlabel("Chromosome")
plt.ylabel("Variant Count")
plt.savefig("./results/chromosome_distribution.png")
plt.close()

print("All plots generated successfully!")