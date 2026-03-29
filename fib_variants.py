#!/usr/bin/env python3
"""Fibonacci variants and sequences. Zero dependencies."""

def fib(n):
    if n <= 1: return n
    a, b = 0, 1
    for _ in range(2, n + 1): a, b = b, a + b
    return b

def fib_matrix(n):
    """O(log n) Fibonacci using matrix exponentiation."""
    if n <= 1: return n
    def mat_mul(A, B):
        return [[A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]],
                [A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]]]
    def mat_pow(M, p):
        if p == 1: return M
        if p % 2: return mat_mul(M, mat_pow(M, p - 1))
        half = mat_pow(M, p // 2)
        return mat_mul(half, half)
    return mat_pow([[1,1],[1,0]], n)[0][1]

def tribonacci(n):
    if n == 0: return 0
    if n <= 2: return 1
    a, b, c = 0, 1, 1
    for _ in range(3, n + 1): a, b, c = b, c, a + b + c
    return c

def lucas(n):
    if n == 0: return 2
    if n == 1: return 1
    a, b = 2, 1
    for _ in range(2, n + 1): a, b = b, a + b
    return b

def is_fibonacci(n):
    import math
    def is_perfect_square(x):
        s = int(math.isqrt(x))
        return s * s == x
    return is_perfect_square(5*n*n + 4) or is_perfect_square(5*n*n - 4)

if __name__ == "__main__":
    for i in range(15): print(f"F({i})={fib(i)}", end=" ")
    print()
