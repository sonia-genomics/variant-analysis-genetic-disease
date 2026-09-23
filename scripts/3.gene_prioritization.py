import pandas as pd

INPUT_FILE = "./results/filtered_variants.csv"

OUTPUT_FILE = "./results/candidate_variants.csv"

DISEASE_GENES = [
    "BRCA1",
    "BRCA2",
    "TP53",
    "SMN1"
]

chunk_size = 50000

first_write = True

print("🧬 Prioritizing disease genes...")

def find_gene(info):

    info = str(info)

    for gene in DISEASE_GENES:

        if gene in info:
            return gene

    return None

for chunk in pd.read_csv(
    INPUT_FILE,
    chunksize=chunk_size
):

    chunk["DISEASE_GENE"] = chunk[
        "INFO"
    ].apply(find_gene)

    candidates = chunk[
        chunk["DISEASE_GENE"].notnull()
    ]

    if first_write:

        candidates.to_csv(
            OUTPUT_FILE,
            index=False,
            mode="w"
        )

        first_write = False

    else:

        candidates.to_csv(
            OUTPUT_FILE,
            index=False,
            mode="a",
            header=False
        )

    print(
        f"Candidate variants: "
        f"{len(candidates)}"
    )

print("Gene prioritization completed!")