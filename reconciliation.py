import time
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 100_000
trades = pd.DataFrame({
    "trade_id": range(n),
    "quantity": rng.integers(1, 500, n) * 1000,
    "price": rng.uniform(80, 160, n).round(2),
})
custodian = trades.copy()

# hide 250 of each mistake, all in different rows
dup, blank, miss, wrong = rng.choice(n, (4, 250), replace=False)
custodian.loc[wrong, "quantity"] += 1000
custodian = custodian.drop(miss)
trades.loc[blank, "price"] = None
trades = pd.concat([trades, trades.loc[dup]])

start = time.time()
duplicates = trades[trades.duplicated("trade_id")]
blanks = trades[trades.isna().any(axis=1)]
missing = trades[~trades["trade_id"].isin(custodian["trade_id"])]
clean = trades.drop_duplicates("trade_id").dropna()
both = clean.merge(custodian, on="trade_id", suffixes=("_ours", "_theirs"))
mismatches = both[(both["price_ours"] != both["price_theirs"])
                  | (both["quantity_ours"] != both["quantity_theirs"])]

with pd.ExcelWriter("big_report.xlsx") as file:
    for name, table, hidden in [("Duplicates", duplicates, dup), ("Blanks", blanks, blank),
                                ("Missing", missing, miss), ("Mismatches", mismatches, wrong)]:
        table.to_excel(file, sheet_name=name, index=False)
        print(name, len(table), "correct:", set(table["trade_id"]) == set(hidden))

print("Seconds:", round(time.time() - start, 1))