"""Train/test split and overfitting, using study hours to predict pass/fail."""

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

# Sample data: more hours gives a better chance of passing, with some luck
rng = np.random.default_rng(42)
hours = rng.uniform(0, 10, 200).reshape(-1, 1)
passed = (hours[:, 0] + rng.normal(0, 2, 200) > 5).astype(int)

# 80% to learn from, 20% kept hidden for testing
X_train, X_test, y_train, y_test = train_test_split(
    hours, passed, test_size=0.2, random_state=42)

simple = DecisionTreeClassifier(max_depth=1).fit(X_train, y_train)
complex_tree = DecisionTreeClassifier().fit(X_train, y_train)  # no limit

if __name__ == "__main__":
    for name, model in [("Simple", simple), ("Overfitted", complex_tree)]:
        print(f"{name}: train {model.score(X_train, y_train):.2f}, "
              f"test {model.score(X_test, y_test):.2f}")
for name, X, y in [("train", X_train, y_train), ("test", X_test, y_test)]:
        np.savetxt(f"{name}_data.csv", np.column_stack([X, y]),
                   delimiter=",", header="hours,passed", comments="",
                   fmt=["%.2f", "%d"])
