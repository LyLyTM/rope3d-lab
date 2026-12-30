"""Print the audit tables for rope3d-lab (exact fractions + decimals)."""
from fractions import Fraction as F

import rope3d_lab as lab


def show(title, rows):
    print(f"\n== {title} ==")
    for name, value in rows:
        if isinstance(value, F):
            print(f"  {name}: {value} ~= {float(value):.4f}")
        else:
            print(f"  {name}: {value}")


for name, row in lab.failure_census().items():
    show(name, list(row.items()))
for name, row in lab.pairwise_gaps().items():
    show(name, list(row.items()))
show("Summary of three rates", list(lab.summary_stats().items()))
show("Min episode count compatible with printed rate",
     [(name, lab.min_denominator(r)) for name, r in lab.RATES.items()])
show("Toy binomial SE (points) by assumed n",
     [(f"{name} n={n}", round(lab.se_toy(r, n), 3))
      for name, r in lab.RATES.items() for n in (100, 500, 1000)])
show("Visibility factorial", list(lab.visibility_factorial().items()))
show("Toy RoPE equivariance error (shift both positions by +1)",
     [("shared basis 1.0/1.0", lab.equivariance_error(1.0, 1.0)),
      ("heterogeneous 1.0/0.5", lab.equivariance_error(1.0, 0.5))])
for name, row in lab.gain_bounds().items():
    show(f"Gain bound {name}", list(row.items()))
