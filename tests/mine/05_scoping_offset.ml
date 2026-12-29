# Task 4 Scoping Program 1: shadowed free variable 'offset' with unary minus and <=
# expect ast: (let offset 5 (fun adjust x (- x offset) (let offset 20 (if (<= (call adjust 10) 0) (neg (call adjust 10)) (call adjust 10)))))
# expect check: OK
# expect static: 5
# expect dynamic: 10
let offset = 5 in
let fun adjust(x) = x - offset in
let offset = 20 in
if adjust(10) <= 0 then -adjust(10) else adjust(10)
