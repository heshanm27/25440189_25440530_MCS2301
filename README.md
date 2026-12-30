# MiniLang — MCS2301 Principles of Programming Languages

## Group Members

| Role | Name | Index Number | Variant Digit |
|---|---|---|---|
| Member 1 (Smaller index) | B.D.H Madhuranga | 25440189 | $d_1 = 9$ |
| Member 2 (Larger index) | T. Y Hettikankanama | 25440530 | $d_2 = 0$ |

## Group Variant ($d_1 = 9$, $d_2 = 0$)

- **Rule 1 (`^` associativity):** $d_1 = 9$ (odd) → `^` is **left-associative** (`2 ^ 3 ^ 2 = (2 ^ 3) ^ 2 = 64`).
- **Construct A ($d_1 = 9$):** Comparisons `<=` (`int × int → bool`) and `!=` (`int × int → bool` or `bool × bool → bool`), same precedence as `<` and `==`, **non-associative**.
- **Construct B ($d_2 = 0$):** Unary minus `-e` (`int → int`), binds tighter than `* /` and looser than `^` (`-2 ^ 2 = -4`).

## Links

- **GitHub Repository:** `https://github.com/<your-username>/25440189_25440530_MCS2301` *(replace before final submission)*
- **Unlisted YouTube Video:** `https://youtu.be/<YOUR_VIDEO_ID>` *(replace before final submission)*

## Requirements

- Python 3.10 or later (standard library only; no external dependencies or parser generators).

## Repository Layout

```text
25440189_25440530_MCS2301/
├── minilang.py              # CLI entry point (ast, check, run)
├── minilang_kit/
│   ├── __init__.py
│   ├── lexer.py             # Tokeniser with line:column tracking
│   ├── ast_nodes.py         # AST node classes and S-expression formatter
│   ├── errors.py            # ParseError, TypeCheckError, RuntimeErrorML
│   ├── parser.py            # Hand-written recursive-descent parser (Task 2)
│   ├── typechecker.py       # Attribute-grammar type checker (Task 3)
│   └── interpreter.py       # Static & dynamic scoping interpreter (Task 4)
├── variant.txt              # d1 (9) and d2 (0), one per line
├── grammar.ebnf             # Task 1 EBNF grammar
├── parse_tree.txt           # Task 1 bracketed parse trees (3 test sentences)
├── run_tests.py             # Automated test runner
├── results.txt              # Actual output of all 18 tests (55/55 passed)
├── tests/
│   ├── public/              # 5 public tests from LMS
│   └── mine/                # 13 group tests (test sentences, scoping, errors)
└── README.md
```

## Running the Implementation

```bash
python minilang.py ast FILE
python minilang.py check FILE
python minilang.py run FILE --scope=static
python minilang.py run FILE --scope=dynamic
```

### Run All Tests (Regenerates `results.txt`)

```bash
python run_tests.py --cmd "python minilang.py"
```

### Exact Commands for Each Test

#### Public Tests
```bash
python minilang.py ast tests/public/01_arithmetic.ml
python minilang.py check tests/public/01_arithmetic.ml
python minilang.py run tests/public/01_arithmetic.ml --scope=static
python minilang.py run tests/public/01_arithmetic.ml --scope=dynamic

python minilang.py ast tests/public/02_let_if.ml
python minilang.py check tests/public/02_let_if.ml
python minilang.py run tests/public/02_let_if.ml --scope=static
python minilang.py run tests/public/02_let_if.ml --scope=dynamic

python minilang.py ast tests/public/03_scoping.ml
python minilang.py check tests/public/03_scoping.ml
python minilang.py run tests/public/03_scoping.ml --scope=static
python minilang.py run tests/public/03_scoping.ml --scope=dynamic

python minilang.py ast tests/public/04_type_error.ml
python minilang.py check tests/public/04_type_error.ml

python minilang.py ast tests/public/05_parse_error.ml
```

#### Group Tests (`tests/mine/`)
```bash
# Task 1 Test Sentences (1–3) and Combined Variant Test (4)
python minilang.py ast tests/mine/01_test_sentence_pow.ml
python minilang.py check tests/mine/01_test_sentence_pow.ml
python minilang.py run tests/mine/01_test_sentence_pow.ml --scope=static
python minilang.py run tests/mine/01_test_sentence_pow.ml --scope=dynamic

python minilang.py ast tests/mine/02_test_sentence_cmp.ml
python minilang.py check tests/mine/02_test_sentence_cmp.ml
python minilang.py run tests/mine/02_test_sentence_cmp.ml --scope=static
python minilang.py run tests/mine/02_test_sentence_cmp.ml --scope=dynamic

python minilang.py ast tests/mine/03_test_sentence_neg.ml
python minilang.py check tests/mine/03_test_sentence_neg.ml
python minilang.py run tests/mine/03_test_sentence_neg.ml --scope=static
python minilang.py run tests/mine/03_test_sentence_neg.ml --scope=dynamic

python minilang.py ast tests/mine/04_variant_combined.ml
python minilang.py check tests/mine/04_variant_combined.ml
python minilang.py run tests/mine/04_variant_combined.ml --scope=static
python minilang.py run tests/mine/04_variant_combined.ml --scope=dynamic

# Task 4 Static vs Dynamic Scoping Programs (5–6)
python minilang.py ast tests/mine/05_scoping_offset.ml
python minilang.py check tests/mine/05_scoping_offset.ml
python minilang.py run tests/mine/05_scoping_offset.ml --scope=static
python minilang.py run tests/mine/05_scoping_offset.ml --scope=dynamic

python minilang.py ast tests/mine/06_scoping_nested.ml
python minilang.py check tests/mine/06_scoping_nested.ml
python minilang.py run tests/mine/06_scoping_nested.ml --scope=static
python minilang.py run tests/mine/06_scoping_nested.ml --scope=dynamic

# Task 4 Runtime Error Tests (7–8)
python minilang.py ast tests/mine/07_runtime_div_zero.ml
python minilang.py check tests/mine/07_runtime_div_zero.ml
python minilang.py run tests/mine/07_runtime_div_zero.ml --scope=static
python minilang.py run tests/mine/07_runtime_div_zero.ml --scope=dynamic

python minilang.py ast tests/mine/08_runtime_neg_exp.ml
python minilang.py check tests/mine/08_runtime_neg_exp.ml
python minilang.py run tests/mine/08_runtime_neg_exp.ml --scope=static
python minilang.py run tests/mine/08_runtime_neg_exp.ml --scope=dynamic

# Task 3 Type Error Tests (9–11)
python minilang.py ast tests/mine/09_type_error_neq_mismatch.ml
python minilang.py check tests/mine/09_type_error_neq_mismatch.ml

python minilang.py ast tests/mine/10_type_error_fun_arg.ml
python minilang.py check tests/mine/10_type_error_fun_arg.ml

python minilang.py ast tests/mine/11_type_error_neg_bool.ml
python minilang.py check tests/mine/11_type_error_neg_bool.ml

# Task 2 Parse Error Tests (12–13)
python minilang.py ast tests/mine/12_parse_error_nonassoc.ml
python minilang.py ast tests/mine/13_parse_error_missing_else.ml
```
