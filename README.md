# DNA-Sequence-Analyzer

A beginner bioinformatics project using Python to analyze DNA sequences.

## Project Overview

DNA (Deoxyribonucleic Acid) contains genetic
information in the form of nucleotide sequences.

The DNA Sequence Analyzer is a beginner-level
bioinformatics project developed using Python.
It performs basic computational analysis of DNA
sequences by identifying nucleotide composition
and calculating important sequence characteristics.

# Step 2: Convert sequence to uppercase
dna = dna.upper()

# Step 3: Validate DNA sequence
valid_bases = "ATGC"

if len(dna) == 0:
    print("Error: Empty DNA sequence")

elif any(base not in valid_bases for base in dna):
    print("Error: Invalid DNA sequence")

else:
    # Step 4: Calculate sequence length
    length = len(dna)

    # Step 5: Count nucleotides
    A = dna.count("A")
    T = dna.count("T")
    G = dna.count("G")
    C = dna.count("C")

    # Step 6: Calculate GC content
    gc = ((G + C) / length) * 100

    # Step 7: Calculate AT content
    at = ((A + T) / length) * 100

    # Step 8: Find complementary DNA
    complement = dna.translate(
        str.maketrans("ATGC", "TACG")
    )

    # Step 9: Display results
    print("DNA SEQUENCE ANALYSIS")
    print("----------------------")
    print("Original DNA:", dna)
    print("Sequence Length:", length)
    print("Adenine:", A)
    print("Thymine:", T)
    print("Guanine:", G)
    print("Cytosine:", C)
    print("GC Content:", round(gc, 2), "%")
    print("AT Content:", round(at, 2), "%")
    print("Complementary DNA:", complement)
