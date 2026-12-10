import pandas as pd

# what our records say now
bonds = pd.DataFrame({
    "bond": ["A", "B", "C"],
    "old_price": [50, 80, 120],
    "our_record": [25, 80, 120],
})

# splits that happened (2 means 1 share became 2)
splits = pd.DataFrame({"bond": ["A", "C"], "split": [2, 3]})

check = bonds.merge(splits, on="bond", how="left")
check["split"] = check["split"].fillna(1)
check["should_be"] = check["old_price"] / check["split"]

wrong = check[check["our_record"] != check["should_be"]]
print(wrong)