import pandas as pd

bonds = pd.DataFrame({
    "bond": ["A", "B", "C"],
    "conversion_price": [25, 80, 40],
    "share_price": [30, 60, 50],
    "bond_price": [135, 100, 130],
})

bonds["shares"] = 100 / bonds["conversion_price"]
bonds["parity"] = bonds["shares"] * bonds["share_price"]
bonds["premium_%"] = ((bonds["bond_price"] / bonds["parity"] - 1) * 100).round(1)

print(bonds)

import matplotlib.pyplot as plt

plt.scatter(bonds["parity"], bonds["premium_%"])
for i, row in bonds.iterrows():
    plt.annotate(row["bond"], (row["parity"], row["premium_%"]))

plt.title("Premium vs Parity (sample data)")
plt.xlabel("Parity")
plt.ylabel("Premium %")
plt.tight_layout()
plt.savefig("premium_chart.png")
plt.show()