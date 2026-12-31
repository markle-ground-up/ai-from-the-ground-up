// SPDX-License-Identifier: MIT
/**
 * @file matrix_kernel.h
 * @brief AI from the Ground Up - Chapter 3.
 * @author Brian A. Markle
 * @date 30 December 2026
 * @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
 * @note Original and author-adapted companion project code.
 * @note Developed and adapted for the book with AI assistance.
 * @note Project attribution; preserve third-party credits and licenses.
 * @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.
 */

#ifndef MATRIX_KERNEL_H
#define MATRIX_KERNEL_H
#include <stdint.h>

// Dense n-by-n matrices, stored in row-major order.
/**
 * @brief Multiply rows first to last-1 of a by b, writing those rows of c.
 * @tparam T Element type (int32_t or float).
 * @param a First matrix, n by n.
 * @param b Second matrix, n by n.
 * @param c Result matrix, n by n.
 * @param n Matrix size.
 * @param first First row to calculate.
 * @param last One past the last row to calculate.
 */
template<typename T>
void multiplyRows(const T *a, const T *b, T *c,
                  unsigned n, unsigned first, unsigned last) {
  for (unsigned i = first; i < last; ++i) {
    for (unsigned j = 0; j < n; ++j) {
      T sum = 0;
      for (unsigned k = 0; k < n; ++k)
        sum += a[i*n+k] * b[k*n+j];
      c[i*n+j] = sum;
    }
  }
}

// Small integer-valued inputs also give exactly representable float results.
/**
 * @brief Test value for element (i, j) of matrix A, from -3 to 3.
 * @param i Row.
 * @param j Column.
 * @return Integer test value.
 */
inline int32_t valueA(unsigned i, unsigned j) {
  return int32_t((i + 2*j) % 7) - 3;
}
/**
 * @brief Test value for element (i, j) of matrix B, from -3 to 3.
 * @param i Row.
 * @param j Column.
 * @return Integer test value.
 */
inline int32_t valueB(unsigned i, unsigned j) {
  return int32_t((3*i + j) % 7) - 3;
}
/**
 * @brief Fill both input matrices with the test values.
 * @tparam T Element type.
 * @param a Matrix A to fill.
 * @param b Matrix B to fill.
 * @param n Matrix size.
 */
template<typename T>
void fillInputs(T *a, T *b, unsigned n) {
  for (unsigned i=0; i<n; ++i)
    for (unsigned j=0; j<n; ++j) {
      a[i*n+j] = T(valueA(i,j));
      b[i*n+j] = T(valueB(i,j));
    }
}
/**
 * @brief Check every element of the product against exact 64-bit integer arithmetic.
 * @tparam T Element type.
 * @param c Calculated product.
 * @param n Matrix size.
 * @return true if every element matches.
 */
template<typename T>
bool verifyResult(const T *c, unsigned n) {
  for (unsigned i=0; i<n; ++i)
    for (unsigned j=0; j<n; ++j) {
      int64_t expected = 0;
      for (unsigned k=0; k<n; ++k)
        expected += int64_t(valueA(i,k)) * valueB(k,j);
      if (c[i*n+j] != T(expected)) return false;
    }
  return true;
}
#endif
