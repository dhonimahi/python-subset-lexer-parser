"""Interactive CLI entry point for the Python-subset lexer & parser (PLY)."""

import lexer
import parser


def parse_source(source: str):
    """Reset lexer/parser state and parse a complete source string."""
    lexer.indent_stack[:] = [0]
    lexer.lexer.lineno = 1
    parser.reset_error()
    return parser.parser.parse(source, lexer=lexer.lexer)


def main() -> None:
    print("Enter code (blank line to finish):")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if not line.strip():
            break
        lines.append(line)

    if not lines:
        print("No input provided.")
        return

    source = "\n".join(lines) + "\n"
    parse_source(source)

    if parser.get_error():
        print("INVALID SYNTAX")
    else:
        print("VALID SYNTAX")


if __name__ == "__main__":
    main()
