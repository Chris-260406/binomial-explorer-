# Binomial Coefficient Explorer

Number theory and applications of binomial coefficients — built for learning Python, Git, and GitHub.

## Modules

- **`kummer.py`** — Kummer's theorem: p-adic valuation of C(n,k) via base-p carries
- **`lucas.py`** — Lucas' theorem: C(n,k) mod p from base-p digit expansion
- **`pascal_mod_p.py`** — Pascal's triangle mod p, visualized (Sierpinski-like fractal)
- **`crr_pricing.py`** — Cox-Ross-Rubinstein binomial option pricing model

## Setup

\`\`\`bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
\`\`\`

## Run tests

\`\`\`bash
python3 -m pytest -v
\`\`\`

## Example

\`\`\`python
from src.kummer import kummer_valuation
from src.lucas import lucas_theorem_mod_p
from src.crr_pricing import crr_option_price

kummer_valuation(10, 3, 2)          # p-adic valuation
lucas_theorem_mod_p(10, 3, 2)       # C(10,3) mod 2
crr_option_price(100, 100, 1, 0.05, 0.2, 50, "call")
\`\`\`

![Pascal's triangle mod 2](pascal_mod_2.png)
