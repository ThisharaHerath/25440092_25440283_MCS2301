# expect ast: (let factor 4 (fun calc n (* n factor) (let factor 9 (call calc 2))))
# expect check: OK
# expect static: 8
# expect dynamic: 18

let factor = 4 in
let fun calc(n) = n * factor in
let factor = 9 in
calc(2)