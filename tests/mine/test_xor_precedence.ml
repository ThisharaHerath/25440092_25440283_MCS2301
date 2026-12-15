# XOR precedence
# expect ast: (or true (xor false (and true false)))
# expect check: OK
# expect static: true
# expect dynamic: true

true or false xor true and false