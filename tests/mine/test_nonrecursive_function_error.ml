
# Recursive functions are not supported by MiniLang.
# The function fact cannot call itself because it is not in scope
# while its own function body is being type-checked.
# expect ast: (fun fact n (if (== n 0) 1 (* n (call fact (- n 1)))) (call fact 3))
# expect check: TYPE ERROR

let fun fact(n) =
    if n == 0 then 1
    else n * fact(n - 1)
in
fact(3)
