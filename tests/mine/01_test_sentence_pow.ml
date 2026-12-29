# Task 1 Test Sentence 1: left-associative ^ (d1 = 9) and arithmetic precedence
# expect ast: (- (- (^ (^ 2 3) 2) 4) (* 1 9))
# expect check: OK
# expect static: 51
# expect dynamic: 51
2 ^ 3 ^ 2 - 4 - 1 * 9
