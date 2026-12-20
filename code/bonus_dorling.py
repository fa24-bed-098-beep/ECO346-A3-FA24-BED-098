# Bonus: Dorling cartogram. Run AFTER a3.py logic; this file is self-contained.
import io, requests
import numpy as np, pandas as pd, geopandas as gpd, matplotlib.pyplot as plt, matplotlib as mpl

B = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
R = B + "external/wb_remittances_raw/"
raw = pd.read_csv(R + "API_BX.TRF.PWKR.DT.GD.ZS_DS2_en_csv_v2_11345.csv", skiprows=4)
meta = pd.read_csv(R + "Metadata_Country_API_BX.TRF.PWKR.DT.GD.ZS_DS2_en_csv_v2_11345.csv")
d = raw.merge(meta[["Country Code", "Region"]], on="Country Code")
d = d[d.Region.notna()][["Country Code", "2023"]].rename(columns={"Country Code": "iso3", "2023": "remit"})
pop = pd.read_csv(B + "wdi_multi.csv").query("year == 2023")[["iso3", "pop"]]

g = gpd.read_file(io.BytesIO(requests.get(B + "geo/world_ne110.gpkg").content))
g.loc[g.ADMIN == "Kosovo", "ISO_A3_EH"] = "XKX"
g = g[g.ADMIN != "Antarctica"].merge(d, left_on="ISO_A3_EH", right_on="iso3").merge(pop, on="iso3")
g = g.dropna(subset=["remit", "pop"]).to_crs("EPSG:8857")

xy = np.column_stack([g.geometry.representative_point().x, g.geometry.representative_point().y])
r = np.sqrt(g["pop"].values); r = r / r.max() * 1_000_000     # area proportional to population
start = xy.copy()
for _ in range(400):                                          # push overlapping circles apart
    for i in range(len(r)):
        dv = xy[i] - xy; dist = np.hypot(dv[:, 0], dv[:, 1]); dist[i] = np.inf
        over = (r[i] + r) - dist
        for j in np.where(over > 0)[0]:
            push = dv[j] / max(dist[j], 1) * over[j] * 0.25
            xy[i] += push; xy[j] -= push
    xy += (start - xy) * 0.01                                 # stay near true position

fig, ax = plt.subplots(figsize=(13, 7))
cmap = plt.get_cmap("YlGnBu"); bins = np.quantile(g.remit, np.linspace(0, 1, 7))
col = cmap(np.clip(np.digitize(g.remit, bins[1:-1]) / 5, 0, 1))
for (x, y), rr, c in zip(xy, r, col):
    ax.add_patch(plt.Circle((x, y), rr, color=c, ec="white", lw=.3))
big = g["pop"].nlargest(12).index
for i in big: ax.text(*xy[g.index.get_loc(i)], g.loc[i, "iso3"], ha="center", va="center", fontsize=7)
ax.set_xlim(xy[:, 0].min() - 1.5e6, xy[:, 0].max() + 1.5e6); ax.set_ylim(xy[:, 1].min() - 1.5e6, xy[:, 1].max() + 1.5e6)
ax.set_aspect("equal"); ax.axis("off")
sm = mpl.cm.ScalarMappable(norm=mpl.colors.BoundaryNorm(bins, cmap.N), cmap=cmap)
fig.colorbar(sm, ax=ax, shrink=.5, label="Remittances received, % of GDP (quantile classes)")
ax.set_title("Dorling cartogram: remittances received, 2023 (% of GDP); circle area = population 2023. "
             "Source: World Bank WDI. Equal Earth (EPSG:8857)", fontsize=10)
plt.savefig("figures/fig4_dorling_bonus.svg", bbox_inches="tight")
print("circles:", len(g)); print(g.nlargest(8, "pop")[["ADMIN", "pop", "remit"]].round(1).to_string())
