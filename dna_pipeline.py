
# DNA Sequence Analysis Pipeline

import csv
import json
from pathlib import Path

# PARAMETERS
SEQUENCE = "ATGCGTACGTAGCTAGCTAG"
OUTPUT_DIR = Path("output")

def analyze_dna(sequence):
    sequence = sequence.upper()

    if not sequence or any(base not in "ATGC" for base in sequence):
        raise ValueError("Invalid DNA sequence")

    length = len(sequence)
    counts = {base: sequence.count(base) for base in "ATGC"}
    gc_content = ((counts["G"] + counts["C"]) / length) * 100

    return {
        "sequence": sequence,
        "length": length,
        "counts": counts,
        "gc_content": gc_content
    }

def save_results(results):
    OUTPUT_DIR.mkdir(exist_ok=True)

    with open(OUTPUT_DIR / "intermediate.json", "w") as f:
        json.dump(results, f, indent=4)

    with open(OUTPUT_DIR / "final_results.csv", "w") as f:
        writer = csv.writer(f)
        writer.writerow(["Parameter", "Value"])
        writer.writerow(["Sequence Length", results["length"]])
        writer.writerow(["GC Content", results["gc_content"]])

        for base, count in results["counts"].items():
            writer.writerow([base + " Count", count])

    print("Analysis completed!")
    print("Sequence Length:", results["length"])
    print("GC Content:", results["gc_content"], "%")
    print("Files saved in output folder.")

def main():
    results = analyze_dna(SEQUENCE)
    save_results(results)

if __name__ == "__main__":
    main()
