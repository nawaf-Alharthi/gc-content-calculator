def analyze_sequence(sequence):
    dna = "".join(sequence.upper().split())
    if not dna:
        raise ValueError("Enter a DNA sequence containing A, T, G and C.")
    invalid = sorted(set(dna) - set("ATGC"))
    if invalid:
        raise ValueError("Unsupported characters: " + ", ".join(invalid))
    counts = {base: dna.count(base) for base in "ATGC"}
    return {
        "length": len(dna),
        "counts": counts,
        "gc_content": (counts["G"] + counts["C"]) / len(dna) * 100,
    }


def main():
    import streamlit as st
    st.set_page_config(page_title="DNA GC Content Analyzer")
    st.title("DNA GC Content Analyzer")
    st.write("Calculate nucleotide counts and GC content.")
    sequence = st.text_area("DNA Sequence", placeholder="ATGCGC")
    if sequence:
        try:
            result = analyze_sequence(sequence)
        except ValueError as error:
            st.error(str(error))
        else:
            length, gc = st.columns(2)
            length.metric("Sequence Length", result["length"])
            gc.metric("GC Content", f'{result["gc_content"]:.2f}%')
            st.subheader("Nucleotide Counts")
            for base, count in result["counts"].items():
                st.write(f"{base}: {count}")


if __name__ == "__main__":
    main()
