# Python-Subset Lexer & Parser (PLY)

A **lexical analyzer and syntax parser** for a Python-like subset language, implemented with **PLY (`ply.lex` / `ply.yacc`)**. Supports strict indentation-based scoping (`INDENT` / `DEDENT` stack), variable & list declarations, function definitions, and `if`/`else` conditional blocks.

> **Course Context:** Automata, Formal Languages, and Logic (AFLL) Project — Semester 3

## Supported Grammar

- **Variable assignment:** `x = 10`, `name = "alice"`
- **List declarations:** `items = [1, 2, 3]`
- **Function declarations & definitions:**
  ```python
  def add(a, b):
      c = a
  ```
- **Conditionals (`if` / `if-else`):**
  ```python
  if x > 5:
      y = 1
  else:
      y = 0
  ```
- **Comparison operators:** `<`, `>`, `<=`, `>=`, `==`, `!=`
- **Comments:** `# ...`
- **Tokens:** `NUMBER`, `STRING`, `IDENTIFIER`, arithmetic/delimiter tokens, `INDENT`, `DEDENT`, and reserved keywords (`def`, `if`, `else`, `return`).

## Project Structure

```text
.
├── lexer.py                   # PLY lexer with indentation stack
├── parser.py                  # PLY LALR(1) grammar & AST builder
├── main.py                    # Interactive CLI runner (with parse_source helper)
├── orange_problem_report.docx # Project report
├── orange_problem_report.pdf  # Project report (PDF)
├── requirements.txt
├── LICENSE
└── README.md
```

## Getting Started

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Interactively

```bash
python main.py
```

Enter code lines and press Enter on a blank line to finish and validate syntax.

## Programmatic Usage

```python
from main import parse_source
import parser

ast = parse_source("def greet(name):\n    msg = name\n")
print("Valid:", not parser.get_error())
print("AST:", ast)
```

## License

MIT License — see [LICENSE](LICENSE).
