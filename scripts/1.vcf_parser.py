import pandas as pd

INPUT_VCF = "./results/annotated.vcf"

OUTPUT_CSV = "./results/raw_variants.csv"

chunk_size = 50000

columns = [
    "CHROM",
    "POS",
    "ID",
    "REF",
    "ALT",
    "QUAL",
    "FILTER",
    "INFO"
]

buffer = []

first_write = True

print("Converting annotated VCF to CSV...")

with open(INPUT_VCF, "r") as f:

    for line in f:

        if line.startswith("#"):
            continue

        cols = line.strip().split("\t")

        buffer.append([
            cols[0],
            cols[1],
            cols[2],
            cols[3],
            cols[4],
            cols[5],
            cols[6],
            cols[7]
        ])

        if len(buffer) >= chunk_size:

            df = pd.DataFrame(
                buffer,
                columns=columns
            )

            if first_write:

                df.to_csv(
                    OUTPUT_CSV,
                    index=False,
                    mode="w"
                )

                first_write = False

            else:

                df.to_csv(
                    OUTPUT_CSV,
                    index=False,
                    mode="a",
                    header=False
                )

            print(
                f"Processed chunk: "
                f"{len(df)} variants"
            )

            buffer = []

if buffer:

    df = pd.DataFrame(
        buffer,
        columns=columns
    )

    if first_write:

        df.to_csv(
            OUTPUT_CSV,
            index=False,
            mode="w"
        )

    else:

        df.to_csv(
            OUTPUT_CSV,
            index=False,
            mode="a",
            header=False
        )

print("CSV conversion completed!")