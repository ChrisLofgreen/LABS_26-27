

from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
DATA = Path(__file__).parent
apartments = pd.read_csv(DATA / "apartments.csv")
churn = pd.read_csv(DATA / "churn.csv")


# 1.

dummies = pd.get_dummies(apartments[["district"]], dtype=int)

apartments = pd.concat([apartments, dummies], axis=1)

X = apartments[["area_m2", "rooms", "floor", "year_built", "distance_center_km", "balcony", "monthly_fee_kr", "district_Centrum", 
                "district_Eriksberg", "district_Gottsunda", "district_Luthagen", "district_Sävja"]]

y = apartments["price_kr"]

print(X.head())


# 2.

