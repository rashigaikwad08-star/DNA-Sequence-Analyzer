# DNA SEQUENCE ANALYZER
# My First Bioinformatics Project

# 1. Enter DNA sequence
dna = "ATGCGATACGTTAGC"

# 2. Convert sequence to uppercase
dna = dna.upper()

# 3. Check DNA sequence
valid_bases = "ATGC"

if len(dna) == 0:
    print("Error: Empty DNA sequence")

elif any(base not in valid_bases for base in dna):
    print("Error: Invalid DNA sequence")

else:

    # 4. Calculate sequence length
    length = len(dna)

    # 5. Count nucleotides
    A = dna.count("A")
    T = dna.count("T")
    G = dna.count("G")
    C = dna.count("C")

    # 6. Calculate GC content
    gc = ((G + C) / length) * 100

    # 7. Calculate AT content
    at = ((A + T) / length) * 100

    # 8. Find complementary DNA
    complement = dna.translate(
        str.maketrans("ATGC", "TACG")
    )

    # 9. Display results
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
