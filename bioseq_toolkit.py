# BioSeq Toolkit - Beginner Friendly Bioinformatics Project
# Author: Minnu
# Description: Interactive DNA sequence analysis tool
# bioseq_toolkit.py

def validate_dna(seq):
    for base in seq:
        if base not in "ATGC":
            return False
    return True


def gc_content(seq):
    g = seq.count("G")
    c = seq.count("C")
    return round(((g + c) / len(seq)) * 100, 2)


def transcription(seq):
    return seq.replace("T", "U")


def translation(seq):
    codon_table = {
        "ATA":"I","ATC":"I","ATT":"I","ATG":"M",
        "ACA":"T","ACC":"T","ACG":"T","ACT":"T",
        "AAC":"N","AAT":"N","AAA":"K","AAG":"K",
        "AGC":"S","AGT":"S","AGA":"R","AGG":"R",
        "CTA":"L","CTC":"L","CTG":"L","CTT":"L",
        "CCA":"P","CCC":"P","CCG":"P","CCT":"P",
        "CAC":"H","CAT":"H","CAA":"Q","CAG":"Q",
        "CGA":"R","CGC":"R","CGG":"R","CGT":"R",
        "GTA":"V","GTC":"V","GTG":"V","GTT":"V",
        "GCA":"A","GCC":"A","GCG":"A","GCT":"A",
        "GAC":"D","GAT":"D","GAA":"E","GAG":"E",
        "GGA":"G","GGC":"G","GGG":"G","GGT":"G",
        "TCA":"S","TCC":"S","TCG":"S","TCT":"S",
        "TTC":"F","TTT":"F","TTA":"L","TTG":"L",
        "TAC":"Y","TAT":"Y","TAA":"","TAG":"",
        "TGC":"C","TGT":"C","TGA":"*","TGG":"W"
    }

    protein = ""
    for i in range(0, len(seq) - 2, 3):
        codon = seq[i:i+3]
        protein += codon_table.get(codon, "?")
    return protein


def main():
    print("\n🧬 Welcome to BioSeq Toolkit 🧬\n")

    dna = input("Enter DNA sequence (A/T/G/C only): ").upper()

    if not validate_dna(dna):
        print("❌ Invalid DNA sequence!")
        return

    while True:
        print("\nChoose an option:")
        print("1. GC Content")
        print("2. Transcription (DNA → RNA)")
        print("3. Translation (DNA → Protein)")
        print("4. Exit")

        choice = input("Enter choice (1-4): ")

        if choice == "1":
            print(f"GC Content: {gc_content(dna)}%")

        elif choice == "2":
            print("RNA Sequence:", transcription(dna))

        elif choice == "3":
            print("Protein Sequence:", translation(dna))

        elif choice == "4":
            print("👋 Thank you for using BioSeq Toolkit!")
            break

        else:
            print("⚠️ Invalid choice!")


if __name__== "__main__":
    main()