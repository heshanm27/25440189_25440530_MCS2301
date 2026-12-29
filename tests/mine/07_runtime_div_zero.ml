# Task 4 Runtime Error 1: division by zero
# expect ast: (let d (- 5 5) (/ 10 d))
# expect check: OK
# expect static: RUNTIME ERROR
# expect dynamic: RUNTIME ERROR
let d = 5 - 5 in
10 / d
