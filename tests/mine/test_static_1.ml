# expect ast: (let x 5 (fun f y (+ x y) (let x 20 (call f 1))))
# expect check: OK
# expect static: 6
# expect dynamic: 21

let x = 5 in
let fun f(y) = x + y in
let x = 20 in
f(1)