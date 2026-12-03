from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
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

#print(df[["price_kr"]].describe().round(2))
# Min = 450000
# Max = 5460000
# Mean = 3061000


# 4.

#for district, price in df.groupby("district")["price_kr"].mean().sort_values(ascending=False).round().astype(int).items():
#    print(district, price)

# Returns:
#Centrum 3409885
#Luthagen 3227333
#Eriksberg 3163194
#Gottsunda 2800741
#Sävja 2718588

# Centrum has the highest average price(3409885) and Sävja has the lowest average price(2718588).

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
# e) Supervised - classification
# f) Unsupervised


# 7.

#m2_price = df[["area_m2", "price_kr"]].copy()
#m2_price["price_kr"] = m2_price["price_kr"] / 1000000

#fig, ax = plt.subplots(figsize=(8, 8))

#sns.scatterplot(data=m2_price, x="area_m2", y="price_kr", alpha=0.5, ax=ax) 

#ax.set_title("the dataset shows a positive correlation between price and apartment-size in Uppsala")
#ax.set_xlabel("Size in m2")
#ax.set_ylabel("Price in MSEK")
#ax.set_xticks([20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130])
#ax.set_yticks([0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5])

#plt.show()


# 8.


#X = df[["area_m2"]]
#y = df["price_kr"]

#m2_price_model = LinearRegression()

#m2_price_model.fit(X, y)

#print(round(m2_price_model.coef_[0]))  # 38 172
#print(round(m2_price_model.intercept_)) # 494 309

# This is eqivilent to: price_kr = 38172 × area_m2 + 494309
# So the regression model predicts that for every extra m2, the price increases by 38 172:- and the base price is 494 309 (0 m2):-


# 9.

#price_70 = m2_price_model.predict(pd.DataFrame({"area_m2": [70]}))[0]

#print(round(price_70)) # 3 166 355


# 10.

#prices = m2_price_model.predict(pd.DataFrame({"area_m2": [30, 70, 120]}))

#for price in prices:
#    print(round(price))

# 30m2 = 1 639 472
# 70m2 = 3 166 355 (30m2 + coef * 40 = 3 166 355)
# 120m2 = 5 074 959 (70m2 + coef * 50 = 5 074 959)
# coef * 40 = 1 526 883
# coef * 50 = 1 908 604

#print(round(m2_price_model.coef_[0] * 40))
#print(round(m2_price_model.coef_[0] * 50))

# The differences matches very well as the model assumes linear regression


# 11.

#X = df[["area_m2", "distance_center_km"]]
#y = df["price_kr"]

#m2_distance_price_model = LinearRegression()

#m2_distance_price_model.fit(X, y)

#print(round(m2_distance_price_model.coef_[0]))  # 38 993
#print(round(m2_distance_price_model.intercept_)) # 886 175


#price_70_1 = m2_distance_price_model.predict(pd.DataFrame({
#    "area_m2": [70],
#    "distance_center_km": 1
#    }))

#price_70_8 = m2_distance_price_model.predict(pd.DataFrame({
#    "area_m2": [70],
#    "distance_center_km": 8
#    }))

#print(round(price_70_1[0])) # 3 502 956
#print(round(price_70_8[0])) # 2 714 094
#print(round(price_70_1[0]) - round(price_70_8[0])) # 788 862

# The difference between 1 and 8 km is about 788 862:-


# Extra.
#  - Im gonna test if i can do something with the columns from question 5

#modded_data = df.copy()
#modded_data["fee_per_m2"] = modded_data["monthly_fee_kr"] / modded_data["area_m2"]

#print(modded_data.info())
#print(modded_data["fee_per_m2"].describe())

#X = modded_data[["area_m2", "distance_center_km", "fee_per_m2", "balcony", "floor"]]
#y = modded_data["price_kr"]

#multi_model = LinearRegression()

#multi_model.fit(X, y)

#print(round(multi_model.intercept_)) # 1 100 496

#print(round(multi_model.coef_[0])) # 39 418 Area
#print(round(multi_model.coef_[1])) # -116 324 Distance
#print(round(multi_model.coef_[2])) # -6 251 Fee/m2
#print(round(multi_model.coef_[3])) # 159 809 balcony
#print(round(multi_model.coef_[4])) # 10 511 floor


#per_std = (pd.Series(multi_model.coef_, index=X.columns) * X.std()).abs().round(0).astype(int).sort_values(ascending=False)

#print(per_std)

#area_m2               843 176.0
#distance_center_km    342 772.0 (Inverse)
#balcony                79 426.0
#fee_per_m2             44 823.0 (Inverse)
#floor                  26 316.0


# I was probably wrong, I predicted that fee_per_m2 would have more weight than balcony, and it seems to be the other way around, 
# at least when comparing the impact of one standard deviation.