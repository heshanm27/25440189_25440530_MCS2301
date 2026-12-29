# Task 3 Type Error 2: boolean argument passed to an int -> int function
# expect ast: (fun inc x (+ x 1) (call inc true))
# expect check: TYPE ERROR
let fun inc(x) = x + 1 in
inc(true)
