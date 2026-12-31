# DNA GC Content Analyzer

A lightweight bioinformatics application that calculates nucleotide counts and GC content from a DNA sequence using Python and Streamlit.

## Example visualization

![GC content and nucleotide count for example sequence ATGCGC](docs/sequence-example.png)

Computed from the analyzer's example input; this is a static output visualization, not a screenshot of the application.

## Project overview

| Aspect | Details |
| --- | --- |
| Domain | Bioinformatics |
| Input | DNA sequence entered as text |
| Output | Sequence length, A/T/G/C counts and GC content |
| Tools | Python, Streamlit |

## Workflow

1. Normalize uppercase and lowercase input, remove whitespace, and validate A/T/G/C characters.
2. Count each nucleotide (A, T, G and C).
3. Calculate GC content: (G + C) / sequence length × 100.
4. Display the results in a simple interactive interface.

## Run locally

```bash
git clone https://github.com/nawaf-Alharthi/gc-content-calculator.git
cd gc-content-calculator
python -m pip install -r requirements.txt
python -m streamlit run Content_Calculator.py
```

## Example

Input: `ATGCGC`

| Metric | Expected output |
| --- | ---: |
| Sequence length | 6 |
| A | 1 |
| T | 1 |
| G | 2 |
| C | 2 |
| GC content | 66.67% |

## Tests

Run `python -m unittest -v` to verify nucleotide counts, GC percentages, whitespace handling, and invalid input rejection.

## Limitations and next steps

The analyzer accepts A, T, G and C only. Whitespace and lowercase input are handled, but ambiguous nucleotide symbols such as N and FASTA headers are not supported. FASTA import is a possible next step.

This is an educational bioinformatics tool, not a clinical application.
