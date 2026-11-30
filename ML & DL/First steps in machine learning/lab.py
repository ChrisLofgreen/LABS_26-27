from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
import seaborn as sns

sns.set_theme(style="whitegrid")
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

# Label (y) would be "price_kr". Given three columns (X) I would choose: "area_m2", "distance_center_km" and "monthly_fee_kr"
# I could probably defend that choice to some extent, but I might be wrong since there are other interesting columns.
# Ideally I would like "monthly_fee_kr" / "area_m2" to be the third column (inverse relationship to price).

# This would be a regression since the answer is a number.


# 6.

# a) Supervised - regression
# b) Supervised - classification
# c) Unsupervised
# d) Supervised - regression
# e) Supervised - clasification
# f) Unsupervised


# 7.

#m2_price = df[["area_m2", "price_kr"]].copy()
#m2_price["price_kr"] = m2_price["price_kr"] / 1000000

#fig, ax = plt.subplots(figsize=(8, 8))

#sns.scatterplot(data=m2_price, x="area_m2", y="price_kr", alpha=0.5, ax=ax) 

#ax.set_title("")
#ax.set_xlabel("Size in m2")
#ax.set_ylabel("Price in MSEK")
#ax.set_yticks([0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5])
#ax.set_xticks([20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130])

#plt.show()

