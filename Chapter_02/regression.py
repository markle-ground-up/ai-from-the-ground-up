# SPDX-License-Identifier: MIT
## @file regression.py
# @brief AI from the Ground Up - Chapter 2.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 2: a portable, synthetic regression experiment."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import sklearn
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# 1. Record the execution environment.
print("Python:", sys.version.split()[0])
print("Interpreter:", sys.executable)
print("Packages:", np.__version__, pd.__version__,
      matplotlib.__version__, sklearn.__version__)

# 2. Load data from the current working directory.
df = pd.read_csv(Path("sat_gpa.csv"))
X = df[["sat"]]
y = df["gpa"]

# 3. Reserve unseen examples for final evaluation.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# 4. Learn a straight-line model from the training examples.
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# 5. Report parameters, test results and a new prediction.
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)
new = pd.DataFrame({"sat": [1300]})
print(f"Train/test rows: {len(X_train)}/{len(X_test)}")
print(f"Slope: {model.coef_[0]:.6f}")
print(f"Intercept: {model.intercept_:.4f}")
print(f"Test RMSE: {rmse:.4f}")
print(f"Test R2: {r2:.4f}")
print(f"Prediction at SAT 1300: {model.predict(new)[0]:.4f}")
print(pd.DataFrame({"sat": X_test["sat"], "actual": y_test,
                    "predicted": y_pred}).to_string(index=False))

# 6. Plot the fitted line and show which points were held out.
grid = pd.DataFrame({"sat": np.linspace(900, 1600, 100)})
fig, ax = plt.subplots(figsize=(7, 4.2))
ax.scatter(X_train["sat"], y_train, label="Training data", color="#167D82")
ax.scatter(X_test["sat"], y_test, label="Held-out test data",
           facecolors="none", edgecolors="#C56C30", s=75)
ax.plot(grid["sat"], model.predict(grid), color="#203B56",
        label="Fitted line")
ax.set(xlabel="SAT score (synthetic)", ylabel="GPA (synthetic)",
       title="Same data, same model")
ax.legend()
fig.tight_layout()
fig.savefig("regression_result.png", dpi=160)
plt.show()
