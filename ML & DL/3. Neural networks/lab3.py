from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
DATA = Path(__file__).parent
digits = load_digits()
churn = pd.read_csv(DATA / "churn.csv")


# 1.

#print(digits.data.shape) # (1797, 64)
#print(digits.target[:10]) # [0 1 2 3 4 5 6 7 8 9]

#plt.imshow(digits.images[0], cmap="Greys")
#plt.show()


# 2.

X = digits.data

y = digits.target

X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.2, random_state=42, stratify=y)

model = LogisticRegression(max_iter=5000)        

model.fit(X_train, y_train)

#print(model.score(X_test, y_test)) # Returns 0.9583....


# 3.

X = X / 16

X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.2, random_state=42, stratify=y)

model = MLPClassifier(hidden_layer_sizes=(50,), max_iter=1000, random_state=42)

model.fit(X_train, y_train)

#print(model.score(X_test, y_test)) # Returns 0.983....


# 4.

