# Task 1 Test Sentence 2 (Construct A, d1 = 9): <= and != comparisons
# expect ast: (and (<= (+ 1 2) 3) (!= 4 5))
# expect check: OK
# expect static: true
# expect dynamic: true
1 + 2 <= 3 and 4 != 5
