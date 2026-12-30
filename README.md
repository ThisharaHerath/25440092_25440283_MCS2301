# 25440092_25440283_MCS2301
MCS2301 Group Assignment: Design and Implement MiniLang (Principles of Programing Languages)

## MCS2301 Group Assignment: Design and Implement MiniLang

### Group Members

| Index Number | Name |
|---|---|
| 25440092 | [W.A.V.Tharushika] |
| 25440283 | [H.M.D.T.Herath] |

### Project Description

MiniLang is a small programming language developed as part of the MCS2301 Principles of Programming Languages group assignment.

The implementation is developed using Python and includes a lexer, parser, type checker and interpreter.

The implementation supports arithmetic expressions, Boolean expressions, let expressions, conditional expressions, functions, static scoping, dynamic scoping and the group's selected language constructs.

### Group Variants

- d1 = 2
- d2 = 3
- Construct 1: Built-in max(e1, e2)
- Construct 2: Exclusive OR (xor)
- Exponentiation is right-associative.

### Requirements

- Python 3.10 or later
- No external Python dependencies are required.

### How to Run the Program

Open a terminal in the project root directory.

**1. Run with static scoping**

```bash
python minilang.py run tests/public/01_arithmetic.ml --scope=static
```

**2. Run with dynamic scoping**

```bash
python minilang.py run tests/public/01_arithmetic.ml --scope=dynamic
```

**3. Display the Abstract Syntax Tree (AST)**

```bash
python minilang.py ast tests/public/01_arithmetic.ml
```

**4. Perform type checking**

```bash
python minilang.py check tests/public/01_arithmetic.ml
```


### Example Commands

```bash
python minilang.py ast tests/public/01_arithmetic.ml

python minilang.py check tests/public/01_arithmetic.ml

python minilang.py run tests/public/01_arithmetic.ml --scope=static

python minilang.py run tests/public/01_arithmetic.ml --scope=dynamic
```

### How to Execute the Tests

The project includes public test programs and additional test programs developed by the group.

To execute all test cases:

```bash
python run_tests.py
```

Alternatively, to execute the public and group test directories separately:

```bash
python run_tests.py tests/public tests/mine --out results.txt
```
# To conduct our own test cases. These are the following commands
 python minilang.py run tests/mine/test_complex_parse_error.ml
 python minilang.py run tests/mine/test_max.ml
 python minilang.py run tests/mine/test_nonrecursive_function_error.ml
 python minilang.py run tests/mine/test_parse_error_missing_paren.ml
 python minilang.py run tests/mine/test_parse_error2.ml
 python minilang.py run tests/mine/test_power_right_assoc.ml
 python minilang.py run tests/mine/test_runtime_div_zero.ml
 python minilang.py run tests/mine/test_static_1.ml
 python minilang.py run tests/mine/test_static_2.ml
 python minilang.py run tests/mine/test_type_error_argument.ml
 python minilang.py run tests/mine/test_xor_precedence.ml
 python minilang.py run tests/mine/test_xor.ml

The test runner checks the actual program outputs against the expected outputs specified in the `# expect` comments of each test program.

The test results are automatically saved in `results.txt`.

### Test Results

The test suite includes:

- Successful program execution tests.
- Type-checking error tests.
- Parsing error tests.
- Arithmetic and Boolean expression tests.
- Exponentiation associativity tests.
- Static and dynamic scoping tests.
- Additional language construct tests.

### YouTube Demonstration Video

https://youtu.be/R0pTqW_Pb2s