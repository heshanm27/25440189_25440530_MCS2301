# Task 4 Runtime Error 2: negative exponent in '^' (uses Construct B unary minus)
# expect ast: (^ 2 (neg 3))
# expect check: OK
# expect static: RUNTIME ERROR
# expect dynamic: RUNTIME ERROR
2 ^ (-3)
