# Task 4 Scoping Program 2: helper function called inside a function whose parameter shadows 'base'
# expect ast: (let base 2 (fun power_base e (^ base e) (fun calc base (+ (call power_base 3) base) (call calc 4))))
# expect check: OK
# expect static: 12
# expect dynamic: 68
let base = 2 in
let fun power_base(e) = base ^ e in
let fun calc(base) = power_base(3) + base in
calc(4)
