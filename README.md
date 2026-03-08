# Mini Bioinformatics Pipeline

This project implements a reproducible pipeline for performing quality control and analysis of long-read sequencing data.

## Pipeline Overview

The pipeline performs:

1. Quality control using NanoPlot
2. Calculation of read statistics:
   - GC content
   - Read length
   - Mean quality score
3. Data visualization

## Requirements

Install Conda and create environment:

conda env create -f environment.yml
conda activate bio_pipeline

## Running the Pipeline

Place your FASTQ file inside:

data/barcode77.fastq.gz

Run:

snakemake --cores 1

## Output

The pipeline generates:

results/read_metrics.csv
results/gc_distribution.png
results/read_length_distribution.png
results/quality_distribution.png
results/nanoplot_qc/

## Metrics Explained

GC Content: Percentage of G and C bases in each read.

Read Length: Total number of nucleotides in the read.

Mean Quality Score: Average Phred quality score across the read.