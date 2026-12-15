# Exponentiation is right-associative
# expect ast: (^ 2 (^ 3 2))
# expect check: OK
# expect static: 512
# expect dynamic: 512

2 ^ 3 ^ 2