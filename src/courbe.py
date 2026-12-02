"""Courbe du taux de succès en fonction de la température T (compromis_10).

Commande (depuis la racine du dépôt) : python src/courbe.py
Taux d'un réglage = total des succès / total des tentatives (3 graines).
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

RACINE = Path(__file__).resolve().parent.parent
CSV = Path(sys.argv[1]) if len(sys.argv) > 1 else RACINE / "resultats" / "compromis_10.csv"
SORTIE = RACINE / "figures" / "courbe_temperature.png"

df = pd.read_csv(CSV)

g = df.groupby("reglage", sort=False).agg(
    T=("T", "first"),
    tentatives=("tentatives", "sum"),
    succes=("succes", "sum"),
)
g["taux"] = g["succes"] / g["tentatives"]
print(g.assign(taux=(100 * g["taux"]).round(1)).to_string())

soft = g[g.index.str.startswith("softmax")].sort_values("T")
uniforme = g.loc["uniforme", "taux"]
glouton = g.loc["glouton_densite", "taux"]
meilleur = soft["taux"].idxmax()
T_best, taux_best = soft.loc[meilleur, "T"], soft.loc[meilleur, "taux"]

fig, ax = plt.subplots(figsize=(7.5, 4.8))
ax.plot(soft["T"], 100 * soft["taux"], "o-", color="tab:blue", label="softmax (densités normalisées)")
ax.axhline(100 * uniforme, color="gray", linestyle="--", label=f"uniforme ({100 * uniforme:.1f} %)")
ax.axhline(100 * glouton, color="red", linestyle=":", label=f"glouton densité ({100 * glouton:.1f} %)")
ax.annotate(f"meilleur : T = {T_best:g}\n{100 * taux_best:.1f} %",
            xy=(T_best, 100 * taux_best), xytext=(T_best * 1.3, 100 * taux_best + 8),
            arrowprops={"arrowstyle": "->"})
ax.set_xscale("log")
ax.set_xticks(soft["T"])
ax.set_xticklabels([f"{t:g}" for t in soft["T"]])
ax.set_xlabel("Température T (échelle log)")
ax.set_ylabel("Taux de succès (%)")
ax.set_title("compromis_10 : succès selon T (3 graines × 300 tentatives)")
ax.set_ylim(-2, 72)
ax.grid(alpha=0.3)
ax.legend(loc="center right")
fig.tight_layout()
SORTIE.parent.mkdir(exist_ok=True)
fig.savefig(SORTIE, dpi=150)
print(f"\nMeilleur réglage : {meilleur} ({100 * taux_best:.1f} %)")
print("Figure :", SORTIE)