

from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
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

#print(X_train.shape, X_test.shape, y_train.shape, y_test.shape)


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

