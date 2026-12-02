
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.neighbors import KNeighborsClassifier
DATA = Path(__file__).parent
apartments = pd.read_csv(DATA / "apartments.csv")
churn = pd.read_csv(DATA / "churn.csv")


# 1.

dummies = pd.get_dummies(apartments[["district"]], dtype=int)

apartments = pd.concat([apartments, dummies], axis=1)

X = apartments[["area_m2", "rooms", "floor", "year_built", "distance_center_km", "balcony", "monthly_fee_kr", "district_Centrum", 
                "district_Eriksberg", "district_Gottsunda", "district_Luthagen", "district_Sävja"]]

y = apartments["price_kr"]

#print(X.head())


# 2.

X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.2, random_state=42)

#print("X_train:", X_train.shape[0], "\nX_test:", X_test.shape[0], "\ny_train:", y_train.shape[0], "\ny_test:", y_test.shape[0])

# the training sets (X, y) has 320 and the test sets(X, y) has 80 rows, which is 20% of the total 400 rows.

# 3.

X = X_train
y = y_train

model = LinearRegression()

model.fit(X, y)

#print(model.score(X_test, y_test)) # Returns 0.932.......


# 4.

X_columns = pd.Series(model.coef_, index=X.columns).round().astype(int).sort_values(ascending=False)

#print(X_columns)

# A balcony adds 146 376:- and an extra km adds -108 987:- to the price


# 5.

sample1 = model.predict(pd.DataFrame({"area_m2": [65], "rooms": [3], "floor": [2], "year_built": [1995], "distance_center_km": [1.8], "balcony": [1], "monthly_fee_kr": [3500], 
                                      "district_Centrum": [0], "district_Eriksberg": [0], "district_Gottsunda": [0], "district_Luthagen": [1], "district_Sävja": [0]}))

#print(round(sample1[0])) # Returns 3 296 615:-


# 6.

#print(churn["churned"].value_counts())

#(0) 834 stayed
#(1) 166 churned


# 7.

X = churn[["months_as_customer", "orders_last_year", "avg_order_value", "days_since_last_order", "newsletter", "support_tickets"]]

y = churn["churned"]

X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.2, random_state=42, stratify=y)

model = LogisticRegression(max_iter=1000)        

model.fit(X_train, y_train)

#print(model.score(X_test, y_test)) # Returns 0.86


# 8.

#for false, true in model.predict_proba(X_test)[:5]:
#    prediction = "leaves" if true > false else "stays"
#    print(f"{false:.2f} | {true:.2f} -> {prediction}")

#    Returns:
# 0.96 | 0.04 -> stays
# 0.98 | 0.02 -> stays
# 0.70 | 0.30 -> stays
# 0.96 | 0.04 -> stays
# 0.67 | 0.33 -> stays

# For the first 5 customers in the test set, the model predicts that they will stay(churn False) with probabilities: 96%, 98%, 70%, 96% and 67%.
# The probabilities of leaving: 4%, 2%, 30%, 4% and 33%.


# 9.

X = churn[["months_as_customer", "orders_last_year", "avg_order_value", "days_since_last_order", "newsletter", "support_tickets"]]

y = churn["churned"]

X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.2, random_state=42, stratify=y)

model = DecisionTreeClassifier(max_depth=3, random_state=42)   

model.fit(X_train, y_train)

#print(model.score(X_test, y_test)) # Returns 0.855

# The models have similar accuracy score:
# Logistic Regression = 0.86
# Decision Tree Classifier = 0.855


# 10.

#print(export_text(model, feature_names=list(X.columns)))

# Returns:

# |--- days_since_last_order <= 185.50
# |   |--- orders_last_year <= 4.50
# |   |   |--- days_since_last_order <= 78.00
# |   |   |   |--- class: 0
# |   |   |--- days_since_last_order >  78.00
# |   |   |   |--- class: 1
# |   |--- orders_last_year >  4.50
# |   |   |--- days_since_last_order <= 97.50
# |   |   |   |--- class: 0
# |   |   |--- days_since_last_order >  97.50
# |   |   |   |--- class: 0
# |--- days_since_last_order >  185.50
# |   |--- days_since_last_order <= 245.00
# |   |   |--- days_since_last_order <= 204.00
# |   |   |   |--- class: 1
# |   |   |--- days_since_last_order >  204.00
# |   |   |   |--- class: 0
# |   |--- days_since_last_order >  245.00
# |   |   |--- class: 1

# The first fork is whether the customer has ordered in the last 185.5 days. This could make sense depending on the type of product that is on offer.
# One does wonder about the signifacance of the .5 days though :)
# It is slightly wierd that 204-245 days since last order is a 0. That seems like a coincidence, unless there is a specific reason for that (seasonal effects for example).


# 11.


X = churn[["orders_last_year", "avg_order_value"]]

X_scaled = StandardScaler().fit_transform(X)

model = KMeans(n_clusters=3, n_init=10, random_state=42)
model.fit(X_scaled)

churn["group"] = model.predict(X_scaled)

#print(churn.groupby("group")[["churned", "orders_last_year", "avg_order_value"]]
#      .agg(["count", "mean"])
#      .round(2)
#      .sort_values(by=("churned", "mean"), ascending=False))


# Returns:

#      churned       orders_last_year        avg_order_value        
#        count  mean            count   mean           count    mean
#group                                                              
#0         527  0.21              527   5.63             527  456.33
#2         182  0.15              182   7.76             182  960.22
#1         291  0.10              291  11.08             291  460.46


# Group 0 (527): Highest churn rate (21%) and marginally the lowest order value (456.33 avg.), and also fewest orders (5.63 avg.).
# Group 2 (182): Mid churn rate (15%) but by some margin the highest order value (960.22 avg.), and a moderate number of orders (7.76 avg.).
# Group 1 (291): Lowest churn rate (10%) and a comparatively low order value (460.46 avg.), but many orders (11.08 avg.).

# A low number of orders is most important factor for churn-rate as this model goes.


# 12.

#X = churn[["months_as_customer", "orders_last_year", "avg_order_value", "days_since_last_order", "newsletter", "support_tickets"]]

#corr = X.corr()

#fig, ax = plt.subplots(figsize=(8, 6))

#sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin= -1, vmax= 1, ax=ax)

#ax.set_title("Correlation Matrix of Features", fontsize=16)

#plt.tight_layout()
#plt.show()


X = churn[["orders_last_year", "avg_order_value"]]

y = churn["churned"]


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("   ---2 features---")
print("X_train_scaled shape:", X_train_scaled.shape)
print("X_test_scaled shape:", X_test_scaled.shape, "\n")

model1 = KNeighborsClassifier(n_neighbors=1)
model1.fit(X_train_scaled, y_train)
print("n_neighbors = 1:",  model1.score(X_test_scaled, y_test))

model5 = KNeighborsClassifier(n_neighbors=5)
model5.fit(X_train_scaled, y_train)
print("n_neighbors = 5:",  model5.score(X_test_scaled, y_test))

model15 = KNeighborsClassifier(n_neighbors=15)
model15.fit(X_train_scaled, y_train)
print("n_neighbors = 15:",  model15.score(X_test_scaled, y_test))


X = churn[["orders_last_year", "avg_order_value", "days_since_last_order", "months_as_customer", "newsletter", "support_tickets"]]

y = churn["churned"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("\n   ---6 features---\n")
print("X_train_scaled shape:", X_train_scaled.shape)
print("X_test_scaled shape:", X_test_scaled.shape, "\n")

model1 = KNeighborsClassifier(n_neighbors=1)
model1.fit(X_train_scaled, y_train)
print("n_neighbors = 1:",  model1.score(X_test_scaled, y_test))

model5 = KNeighborsClassifier(n_neighbors=5)
model5.fit(X_train_scaled, y_train)
print("n_neighbors = 5:",  model5.score(X_test_scaled, y_test))

model15 = KNeighborsClassifier(n_neighbors=15)
model15.fit(X_train_scaled, y_train)
print("n_neighbors = 15:",  model15.score(X_test_scaled, y_test))


# With X = "orders_last_year" and "avg_order_value":

# n_neighbors=1 returns 0.75
# n_neighbors=5 returns 0.83
# n_neighbors=15 returns 0.83


# With all 6 features:

# n_neighbors = 1: 0.81
# n_neighbors = 5: 0.865
# n_neighbors = 15: 0.86


# With 2 features, the model performs equally well with 5 or 15 neighbors (0.83)
# With all 6 features, the model gets a slightly better score with 5 neighbors (0.865).

# So what do I choose? 5 gives a slightly better score with 6 features, but more neighbors could reduce the noise.
# I am not sure...
