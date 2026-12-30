import ply.lex as lex

tokens = (
    'NUMBER', 'STRING', 'IDENTIFIER',
    'PLUS', 'MINUS', 'TIMES', 'DIVIDE',
    'LPAREN', 'RPAREN',
    'LBRACKET', 'RBRACKET',
    'COMMA', 'COLON', 'EQUALS',
    'LT', 'GT', 'LE', 'GE', 'EQ', 'NE',
    'INDENT', 'DEDENT'
)

reserved = {
    'def': 'DEF',
    'if': 'IF',
    'else': 'ELSE',
    'return': 'RETURN'
}

tokens += tuple(reserved.values())


t_PLUS     = r'\+'
t_MINUS    = r'-'
t_TIMES    = r'\*'
t_DIVIDE   = r'/'
t_LPAREN   = r'\('
t_RPAREN   = r'\)'
t_LBRACKET = r'\['
t_RBRACKET = r'\]'
t_COMMA    = r','
t_COLON    = r':'
t_EQUALS   = r'='

t_ignore = ''   # do NOT ignore spaces globally!!

def t_LE(t): r'<='; return t
def t_GE(t): r'>='; return t
def t_EQ(t): r'=='; return t
def t_NE(t): r'!='; return t
def t_LT(t): r'<'; return t
def t_GT(t): r'>'; return t

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_STRING(t):
    r'\"([^\\\n]|(\\.))*?\"'
    t.value = t.value[1:-1]
    return t

def t_IDENTIFIER(t):
    r'[a-zA-Z_][a-zA-Z_0-9]*'
    t.type = reserved.get(t.value, 'IDENTIFIER')
    return t


# ✅ STRICT INDENTATION HANDLING
indent_stack = [0]

def t_newline(t):
    r'\n[ \t]*'
    t.lexer.lineno += 1

    spaces = len(t.value) - 1
    prev = indent_stack[-1]

    if spaces > prev:
        indent_stack.append(spaces)
        t.type = 'INDENT'
        return t
    elif spaces < prev:
        indent_stack.pop()
        t.type = 'DEDENT'
        return t
    else:
        pass  


# ✅ IGNORE SPACES INSIDE A LINE (but NOT indentation)
def t_ignore_SPACE(t):
    r'[ ]+'
    pass


def t_comment(t):
    r'\#.*'
    pass

def t_error(t):
    print(f"Illegal character '{t.value[0]}'")
    t.lexer.skip(1)

lexer = lex.lex()
