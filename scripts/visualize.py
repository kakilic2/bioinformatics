import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("results/read_metrics.csv")

gc = data["gc_content"]
length = data["read_length"]
quality = data["mean_quality"]

print("Summary Statistics")
print("------------------")
print("GC Content mean:", gc.mean())
print("GC Content median:", gc.median())
print()

print("Read Length mean:", length.mean())
print("Read Length median:", length.median())
print()

print("Mean Quality mean:", quality.mean())
print("Mean Quality median:", quality.median())

plt.figure()
plt.hist(gc, bins=50)
plt.title("GC Content Distribution")
plt.xlabel("GC Content (%)")
plt.ylabel("Frequency")
plt.savefig("results/gc_content_distribution.png")

plt.figure()
plt.hist(length, bins=50)
plt.title("Read Length Distribution")
plt.xlabel("Read Length")
plt.ylabel("Frequency")
plt.savefig("results/read_length_distribution.png")

plt.figure()
plt.hist(quality, bins=50)
plt.title("Mean Quality Distribution")
plt.xlabel("Mean Quality Score")
plt.ylabel("Frequency")
plt.savefig("results/mean_quality_distribution.png")

plt.show()