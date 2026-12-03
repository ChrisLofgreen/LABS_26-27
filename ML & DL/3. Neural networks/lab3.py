from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay, recall_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
DATA = Path(__file__).parent
digits = load_digits()
churn = pd.read_csv(DATA / "churn.csv")


# 1.

#print(digits.data.shape) # (1797, 64)
#print(digits.target[:10]) # [0 1 2 3 4 5 6 7 8 9]

#plt.imshow(digits.images[0], cmap="Greys")
#plt.show()


# 2.

#X = digits.data

#y = digits.target

#X_train, X_test, y_train, y_test = train_test_split(
#X, y, test_size=0.2, random_state=42, stratify=y)

#model = LogisticRegression(max_iter=5000)        

#model.fit(X_train, y_train)

#print(model.score(X_test, y_test)) # Returns 0.9583....


# 3.

#X = X / 16

#y = digits.target

#X_train, X_test, y_train, y_test = train_test_split(
#X, y, test_size=0.2, random_state=42, stratify=y)

#model = MLPClassifier(hidden_layer_sizes=(50,), max_iter=1000, random_state=42)

#model.fit(X_train, y_train)

#print(model.score(X_test, y_test)) # Returns 0.983....


# 4.

#y_pred = model.predict(X_test)

#cm = confusion_matrix(y_pred=y_pred, y_true=y_test)
#print(cm)

#[35  0  0  0  1  0  0  0  0  0]
#[ 0 34  0  0  0  0  0  0  2  0]
#[ 0  0 35  0  0  0  0  0  0  0]
#[ 0  0  0 37  0  0  0  0  0  0]
#[ 0  0  0  0 36  0  0  0  0  0]
#[ 0  0  0  0  0 37  0  0  0  0]
#[ 0  0  0  0  0  0 35  0  1  0]
#[ 0  0  0  0  0  0  0 36  0  0]
#[ 0  2  0  0  0  0  0  0 33  0]
#[ 0  0  0  0  0  0  0  0  0 36]

#ConfusionMatrixDisplay(confusion_matrix=cm).plot()

#plt.show()


# prediction errors:
# True 8, pred 1
# True 6, pred 8
# True 1, pred 8
# True 0, pred 4


# 5.

#model5 = MLPClassifier(hidden_layer_sizes=(5,), max_iter=1000, random_state=42)
#model5.fit(X_train, y_train)

#model20 = MLPClassifier(hidden_layer_sizes=(20,), max_iter=1000, random_state=42)
#model20.fit(X_train, y_train)

#model100 = MLPClassifier(hidden_layer_sizes=(100,), max_iter=1000, random_state=42)
#model100.fit(X_train, y_train)

#model100_50 = MLPClassifier(hidden_layer_sizes=(100, 50), max_iter=1000, random_state=42)
#model100_50.fit(X_train, y_train)


#print("(5, ):", round(model5.score(X_test, y_test), 3))
#print("(20, ):", round(model20.score(X_test, y_test), 3))
#print("(100, ):", round(model100.score(X_test, y_test), 3))
#print("(100, 50):", round(model100_50.score(X_test, y_test), 3))

# (5, ): 0.928
# (20, ): 0.981
# (100, ): 0.981
# (100, 50): 0.981

# Appearantly more isn't always better as 20, 100, and two layers show the same result.


# 6.

#fig, ax = plt.subplots(figsize=(8, 8))
#ax.plot(model.loss_curve_)
#ax.set_xlabel("epoch")
#ax.set_ylabel("loss")
#ax.set_title("training loss")
#ax.set_xticks([50, 100, 150, 200, 250, 300, 350, 400])

#plt.show()

#print(model.n_iter_)

# Big dropoff from the start, around epoch 40-50 loss starts to decrease very slowly.
# The plot seems to show decreasing marginal gains with almost no gain between 300 and 350.
# It trained 353 epochs.


# 7.

#for index, (pred, test) in enumerate(zip(y_pred, y_test)):
#    if pred != test:
#        print (index, "|", "Prediction:", pred, ",", "Real:", test)

#36 | Prediction: 8 , Real: 6
#51 | Prediction: 1 , Real: 8
#89 | Prediction: 8 , Real: 1
#127 | Prediction: 1 , Real: 8
#140 | Prediction: 4 , Real: 0
#228 | Prediction: 8 , Real: 1


#plt.imshow(X_test[36].reshape(8, 8), cmap="Greys")

#plt.show()

# It made 6 errors, the first error was at index 36 where the prediciton was an 8 but the real number was a 6.
# I think I would have seen the 6 acctually. But it is easier when one knows the answer...


# 8.

X = churn[["months_as_customer", "orders_last_year", "avg_order_value", "days_since_last_order", "newsletter", "support_tickets"]]

y = churn["churned"]

X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.2, random_state=42, stratify=y)

model_noscale = MLPClassifier(hidden_layer_sizes=(20,), max_iter=1000, random_state=42)

model_noscale.fit(X_train, y_train)

y_pred = model_noscale.predict(X_test)

print(round(model_noscale.score(X_test, y_test), 3))
print(round(recall_score(y_test, y_pred), 3))

#-----------------------------------------------------------------------

model = make_pipeline(StandardScaler(), 
                      MLPClassifier(hidden_layer_sizes=(20,), max_iter=1000, random_state=42)
                      )

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print(round(model.score(X_test, y_test), 3))
print(round(recall_score(y_test, y_pred), 3))



# The accuracy score is the same at 0.85, but recall score doubles from 0.121 to 0.242 (with StandardScaler)


# 9.

X = churn[["months_as_customer", "orders_last_year", "avg_order_value", "days_since_last_order", "newsletter", "support_tickets"]]

y = churn["churned"]

X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.2, random_state=42, stratify=y)


model = make_pipeline(StandardScaler(), 
                      LogisticRegression(max_iter=1000)
                      )        

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print(round(model.score(X_test, y_test), 3)) # 0.86
print(round(recall_score(y_test, y_pred), 3)) # 0.273


# The logistic regression model produces a slightly better accuracy score (0.86) and a higher recall score (0.273) which in this case would mean that it would likley be
# better at finding churners (True positives).
# Then there is the fact that the neural network might be overkill for this task, it adds complexity but with no obvoius performance benifits.
# For these reasons i would suggest using the logistic regression model.