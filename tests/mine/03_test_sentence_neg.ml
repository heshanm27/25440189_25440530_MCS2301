# Task 1 Test Sentence 3 (Construct B, d2 = 0): unary minus looser than ^, tighter than *
# expect ast: (* (neg (^ 2 2)) 3)
# expect check: OK
# expect static: -12
# expect dynamic: -12
- 2 ^ 2 * 3
