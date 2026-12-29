# Both variant constructs combined: unary minus, div toward zero, boolean !=, and <=
# expect ast: (let a (/ (neg 7) 2) (let b (neg (neg 4)) (if (and (<= a (neg 3)) (!= true false)) (+ a b) 0)))
# expect check: OK
# expect static: 1
# expect dynamic: 1
let a = -7 / 2 in
let b = --4 in
if a <= -3 and true != false then a + b else 0
