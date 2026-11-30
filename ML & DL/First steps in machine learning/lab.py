from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
DATA = Path(__file__).parent # the folder this .py file is in
df = pd.read_csv(DATA / "apartments.csv")


# 1.

#print(sklearn.__version__) # Returns 1.9.1
#print(pd.__version__) # Returns 3.0.5

# 2.

#print(df.head())
#print(df.shape)

# 3.

#print(df["price_kr"].describe().round(2))
# Min = 450000
# Max = 5460000
# Mean = 3061000

# 4.

#for district, price in df.groupby("district")["price_kr"].mean().sort_values(ascending=False).round().items():
#    print(district, price)

# Returns:
#Centrum 3409885.0
#Luthagen 3227333.0
#Eriksberg 3163194.0
#Gottsunda 2800741.0
#Sävja 2718588.0

# 5.

# Label (y) would be "price_kr". Given three columns (X) i would choose: "area_m2", "distance_center_km" and "monthly_fee_kr"
# I could probably defend that choice to some extent, but I might be wrong (i predict an inverse relationship for "distance_center_km" and "monthly_fee_kr").
# This would be a regression since the answer is a number.