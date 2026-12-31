# GC Content Calculator

A simple bioinformatics learning project built with Python and Streamlit. It calculates the percentage of guanine (G) and cytosine (C) in a DNA sequence.

## Features

- Accepts a DNA sequence as text.
- Displays sequence length and nucleotide counts (A, T, G, C).
- Calculates GC content as (G + C) / sequence length × 100.

## Getting started

```bash
git clone https://github.com/nawaf-Alharthi/gc-content-calculator.git
cd gc-content-calculator
python -m pip install -r requirements.txt
python -m streamlit run Content_Calculator.py
```

Try a sequence such as `ATGC`; its expected GC content is 50%.

**Limitation:** Enter unspaced sequences containing only A, T, G, and C. The current implementation does not validate unsupported characters or remove whitespace. This is an educational calculator, not a clinical tool.
