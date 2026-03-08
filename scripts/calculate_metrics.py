import pandas as pd
import gzip

input_fastq = snakemake.input[0]
output_csv = snakemake.output[0]

results = []

def mean_quality(quality_string):
    scores = [ord(c) - 33 for c in quality_string]
    return sum(scores) / len(scores)

def gc_content(sequence):
    gc = sequence.count("G") + sequence.count("C")
    return (gc / len(sequence)) * 100

with gzip.open(input_fastq, "rt") as f:
    while True:
        header = f.readline().strip()
        if not header:
            break

        sequence = f.readline().strip()
        plus = f.readline().strip()
        quality = f.readline().strip()

        read_id = header.replace("@", "")

        length = len(sequence)
        gc = gc_content(sequence)
        mean_q = mean_quality(quality)

        results.append({
            "read_id": read_id,
            "read_length": length,
            "gc_content": gc,
            "mean_quality": mean_q
        })

df = pd.DataFrame(results)
df.to_csv(output_csv, index=False)