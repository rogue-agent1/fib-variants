from fib_variants import fib, fib_matrix, tribonacci, lucas, is_fibonacci
assert fib(0) == 0 and fib(1) == 1 and fib(10) == 55
assert fib_matrix(10) == 55
assert fib_matrix(20) == 6765
assert fib(20) == fib_matrix(20)
assert tribonacci(0) == 0
assert tribonacci(4) == 4  # 0,1,1,2,4
assert lucas(0) == 2 and lucas(1) == 1 and lucas(5) == 11
assert is_fibonacci(8) and is_fibonacci(13) and not is_fibonacci(4)
print("fib_variants tests passed")
