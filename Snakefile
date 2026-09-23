############################################
# Variant Analysis Pipeline
# Snakefile
############################################

rule all:
    input:
        "results/final_prioritized_variants.csv",
        "results/variant_scores.png"


############################################
# STEP 0.1
# VCF FILTERING
############################################
rule variant_filter:
    input:
        "data/raw/sample_1.vcf.gz"

    output:
        "results/filtered.vcf.gz"

    shell:
        """
        bcftools filter \
        -i 'QUAL>30' \
        -Oz \
        -o {output} \
        {input}

        tabix -f -p vcf {output}
        """


############################################
# STEP 0.2
# FUNCTIONAL ANNOTATION
############################################
rule functional_annotation:
    input:
        "results/filtered.vcf.gz"

    output:
        "results/annotated.vcf"

    shell:
        """
        bcftools view \
        -r chr5,chr13,chr17 \
        -Oz \
        -o results/target_regions.vcf.gz \
        {input}

        tabix -f -p vcf results/target_regions.vcf.gz

        snpEff \
        -Xmx2g \
        -noStats \
        GRCh38.99 \
        results/target_regions.vcf.gz \
        > {output}
        """


############################################
# STEP 1
# VCF -> CSV
############################################
rule vcf_to_csv:
    input:
        "results/annotated.vcf"

    output:
        "results/annotated_variants.csv"

    shell:
        """
        python scripts/1.vcf_parser.py
        """


############################################
# STEP 2
# VARIANT QC
############################################
rule variant_qc:
    input:
        "results/annotated_variants.csv"

    output:
        "results/filtered_variants.csv"

    shell:
        """
        python scripts/2.variant_filter.py
        """


############################################
# STEP 3
# GENE PRIORITIZATION
############################################
rule gene_prioritization:
    input:
        "results/filtered_variants.csv"

    output:
        "results/candidate_variants.csv"

    shell:
        """
        python scripts/3.gene_prioritization.py
        """


############################################
# STEP 4
# CLINVAR ANNOTATION
############################################
rule clinvar_annotation:
    input:
        "results/candidate_variants.csv"

    output:
        "results/clinvar_annotated_variants.csv"

    shell:
        """
        python scripts/4.clinvar_annotation.py
        """


############################################
# STEP 5
# SUMMARY REPORT
############################################
rule summary_report:
    input:
        "results/clinvar_annotated_variants.csv"

    output:
        "results/summary_report.txt"

    shell:
        """
        python scripts/5.summary_report.py \
        > {output}
        """


############################################
# STEP 6
# VARIANT CONSEQUENCE
############################################
rule variant_consequence:
    input:
        "results/clinvar_annotated_variants.csv"

    output:
        "results/functional_variants.csv"

    shell:
        """
        python scripts/6.variant_consequence.py
        """


############################################
# STEP 7
# VARIANT SCORING
############################################
rule variant_scoring:
    input:
        "results/functional_variants.csv"

    output:
        "results/scored_variants.csv"

    shell:
        """
        python scripts/7.variant_scoring.py
        """


############################################
# STEP 8.1
# DOWNLOAD GNOMAD SUBSET
############################################
rule download_gnomad_subset:
    input:
        "results/scored_variants.csv"

    output:
        "data/reference/gnomad_subset.tsv"

    shell:
        """
        bash scripts/8.1.download_gnomad_subset.sh
        """


############################################
# STEP 8.2
# GNOMAD FILTERING
############################################
rule gnomad_filter:
    input:
        variants="results/scored_variants.csv",
        gnomad="data/reference/gnomad_subset.tsv"

    output:
        "results/rare_variants.csv"

    shell:
        """
        python scripts/8.2.gnomad_filter.py
        """


############################################
# STEP 9
# VISUALIZATION
############################################
rule visualization:
    input:
        "results/rare_variants.csv"

    output:
        "results/variant_scores.png"

    shell:
        """
        python scripts/9.variant_visualization.py
        """


############################################
# STEP 10
# CLEAN RESULTS
############################################
rule clean_results:
    input:
        "results/rare_variants.csv"

    output:
        "results/final_prioritized_variants.csv"

    shell:
        """
        python scripts/10.clean_results.py
        """