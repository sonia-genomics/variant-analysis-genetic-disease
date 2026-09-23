import pandas as pd

FILE = "./results/clinvar_annotated_variants.csv"

df = pd.read_csv(FILE)

print("\nTOTAL VARIANTS:", len(df))
print("\nGENE COUNTS:\n", df["DISEASE_GENE"].value_counts())
print("\nCLINICAL SIGNIFICANCE:\n", df["CLNSIG"].value_counts())