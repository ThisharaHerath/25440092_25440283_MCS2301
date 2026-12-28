# Test: Complex nested expression with a missing closing parenthesis
# Expected: PARSE ERROR
# expect ast: PARSE ERROR

if (true xor false) then
    if (10 ^ (2 ^ 3)) < 100 then
        (max(20, 30) + (5 * (8 - 3)))
    else
        (40 / (2 + 3)
else
    if false xor true then
        100
    else
        200


# This can be used for the task 5 about the limitation        