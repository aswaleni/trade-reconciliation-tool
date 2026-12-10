import pandas as pd

trades = pd.DataFrame({
    "trade_id": range(1, 11),
    "quantity": [1000, 2000, 1500, 3000, 1000, 2500, 4000, 1000, 2000, 3500],
    "price": [101, 99, 105, 110, 98, 102, 120, 97, 100, 115],
})

# break their book
custodian = trades.copy()
custodian.loc[3, "price"] = 111
custodian.loc[6, "quantity"] = 9000
custodian = custodian.drop(8)

# break our book
trades.loc[4, "price"] = None
trades = pd.concat([trades, trades.loc[[1]]])

# the four checks
import sqlite3

db = sqlite3.connect(":memory:")
trades.to_sql("ours", db, index=False)
custodian.to_sql("theirs", db, index=False)

checks = {
    "Duplicates": """
        SELECT trade_id FROM ours
        GROUP BY trade_id HAVING COUNT(*) > 1""",
    "Blanks": """
        SELECT trade_id FROM ours
        WHERE quantity IS NULL OR price IS NULL""",
    "Missing": """
        SELECT o.trade_id FROM ours o
        LEFT JOIN theirs t ON o.trade_id = t.trade_id
        WHERE t.trade_id IS NULL""",
    "Mismatches": """
        SELECT DISTINCT o.trade_id FROM ours o
        JOIN theirs t ON o.trade_id = t.trade_id
        WHERE o.price <> t.price OR o.quantity <> t.quantity""",
}

for name, question in checks.items():
    print(name)
    print(pd.read_sql(question, db))