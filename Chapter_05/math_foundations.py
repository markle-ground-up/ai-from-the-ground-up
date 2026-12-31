# SPDX-License-Identifier: MIT
## @file math_foundations.py
# @brief AI from the Ground Up - Chapter 5.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 5: mathematical foundations, standard library only."""
from math import sqrt, isclose
from statistics import mean, pvariance

## @brief Calculate the dot product of two vectors.
#  @param a  First vector.
#  @param b  Second vector, same length.
#  @return Sum of elementwise products.
#  @throws ValueError if the lengths differ.
def dot(a, b):
    if len(a) != len(b):
        raise ValueError("Vectors must have the same length.")
    return sum(x*y for x, y in zip(a, b))

## @brief Multiply a matrix by a vector.
#  @param A  Matrix as a list of rows.
#  @param w  Weight vector.
#  @return List of row-by-vector dot products.
def matvec(A, w):
    return [dot(row, w) for row in A]

## @brief Calculate the Euclidean distance between two vectors.
#  @param a  First vector.
#  @param b  Second vector, same length.
#  @return Euclidean distance.
#  @throws ValueError if the lengths differ.
def distance(a, b):
    if len(a) != len(b):
        raise ValueError("Vectors must have the same length.")
    return sqrt(sum((x-y)**2 for x, y in zip(a, b)))

## @brief Calculate the population covariance of paired observations.
#  @param x  First variable.
#  @param y  Second variable, same length.
#  @return Covariance.
#  @throws ValueError if the data are empty or unpaired.
def covariance(x, y):
    if not x or len(x) != len(y):
        raise ValueError("Paired nonempty observations required.")
    mx, my = mean(x), mean(y)
    return mean((a-mx)*(b-my) for a,b in zip(x,y))

## @brief Standardize a value as a z-score.
#  @param x      Value to standardize.
#  @param mu     Mean.
#  @param sigma  Standard deviation (must be positive).
#  @return (x - mu) / sigma.
#  @throws ValueError if sigma is not positive.
def zscore(x, mu, sigma):
    if sigma <= 0:
        raise ValueError("Standard deviation must be positive.")
    return (x-mu)/sigma

## @brief Calculate the mean squared error.
#  @param predicted  Predicted values.
#  @param observed   Observed values, same length.
#  @return Mean squared error.
#  @throws ValueError if the data are empty or unpaired.
def mse(predicted, observed):
    if not predicted or len(predicted) != len(observed):
        raise ValueError("Paired nonempty observations required.")
    return mean((p-y)**2 for p,y in zip(predicted,observed))

## @brief Calculate the squared-error loss of a line and its gradient.
#  @param rows  List of (x, y) pairs.
#  @param b     Intercept.
#  @param w     Slope.
#  @return Tuple (loss, dL/db, dL/dw).
def loss_and_gradient(rows, b, w):
    # x is load as a fraction, y is temperature in degrees Celsius.
    residuals = [b+w*x-y for x,y in rows]
    return (mean(r*r for r in residuals),
            2*mean(residuals),
            2*mean(r*x for r,(x,y) in zip(residuals,rows)))

## @brief Run the Chapter 5 worked examples and print the results.
def main():
    loads = [25, 50, 75]
    actual = [31, 39, 51]
    A = [[1, x] for x in loads]
    predicted = matvec(A, [20, 0.4])
    print("Predictions:", predicted)
    print("Mean:", mean(actual))
    print("Population variance:", round(pvariance(actual), 4))
    print("Population SD:", round(sqrt(pvariance(actual)), 4))
    print("Covariance:", round(covariance(loads, actual), 4))
    print("MSE:", round(mse(predicted, actual), 4))
    print("RMSE:", round(sqrt(mse(predicted, actual)), 4))
    print("Distance:", distance([1,2], [4,6]))
    print("z-score:", zscore(50, 40, 5))
    rows = [(0.25,31), (0.5,39), (0.75,51)]
    b, w, eta = 20.0, 36.0, 0.1
    old, db, dw = loss_and_gradient(rows, b, w)
    b, w = b-eta*db, w-eta*dw
    new, _, _ = loss_and_gradient(rows, b, w)
    print(f"Gradient: ({db:.6f}, {dw:.6f})")
    print(f"After one step: b={b:.6f}, w={w:.6f}")
    print(f"Loss: {old:.6f} -> {new:.6f}")

if __name__ == "__main__":
    main()
