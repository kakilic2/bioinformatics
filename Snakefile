rule all:
    input:
        "results/read_metrics.csv"

rule calculate_metrics:
    input:
        "data/barcode77.fastq.gz"
    output:
        "results/read_metrics.csv"
    script:
        "scripts/calculate_metrics.py"