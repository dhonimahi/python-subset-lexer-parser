import ply.yacc as yacc
from lexer import tokens

syntax_error = False

def reset_error():
    global syntax_error
    syntax_error = False

def get_error():
    global syntax_error
    return syntax_error


def p_program(p):
    'program : statement_list'
    p[0] = ('program', p[1])
    print("✓ Program Parsed Successfully")


def p_statement_list(p):
    '''statement_list : statement
                      | statement_list statement'''
    p[0] = [p[1]] if len(p)==2 else p[1] + [p[2]]


def p_statement(p):
    '''statement : function_declaration
                 | function_definition
                 | data_declaration
                 | list_declaration
                 | if_statement'''
    p[0] = p[1]


def p_function_declaration(p):
    'function_declaration : DEF IDENTIFIER LPAREN param_list RPAREN COLON'
    print("✓ Function declaration parsed:", p[2])
    p[0] = ('func_decl', p[2], p[4])


def p_function_definition(p):
    'function_definition : DEF IDENTIFIER LPAREN param_list RPAREN COLON INDENT statement_list DEDENT'
    print("✓ Function definition parsed:", p[2])
    p[0] = ('func_def', p[2], p[4], p[8])


def p_param_list(p):
    '''param_list : IDENTIFIER
                  | param_list COMMA IDENTIFIER
                  | empty'''
    if p[1] is None: p[0] = []
    elif len(p)==2: p[0] = [p[1]]
    else: p[0] = p[1] + [p[3]]


def p_data_declaration(p):
    'data_declaration : IDENTIFIER EQUALS expression'
    print("✓ Data declaration parsed:", p[1])
    p[0] = ('data_decl', p[1], p[3])


def p_list_declaration(p):
    'list_declaration : IDENTIFIER EQUALS LBRACKET element_list RBRACKET'
    print("✓ List declaration parsed:", p[1])
    p[0] = ('list_decl', p[1], p[4])


def p_element_list(p):
    '''element_list : expression
                    | element_list COMMA expression
                    | empty'''
    if p[1] is None: p[0] = []
    elif len(p)==2: p[0] = [p[1]]
    else: p[0] = p[1] + [p[3]]


def p_if_statement(p):
    '''if_statement : IF condition COLON INDENT statement_list DEDENT
                    | IF condition COLON INDENT statement_list DEDENT ELSE COLON INDENT statement_list DEDENT'''
    if len(p)==7:
        print("✓ If statement parsed")
        p[0] = ('if', p[2], p[5])
    else:
        print("✓ If-else statement parsed")
        p[0] = ('if_else', p[2], p[5], p[10])


def p_condition(p):
    '''condition : expression LT expression
                 | expression GT expression
                 | expression LE expression
                 | expression GE expression
                 | expression EQ expression
                 | expression NE expression'''
    p[0] = ('cond', p[2], p[1], p[3])


def p_expression(p):
    '''expression : NUMBER
                  | STRING
                  | IDENTIFIER'''
    p[0] = p[1]


def p_empty(p):
    'empty :'
    p[0] = None


def p_error(p):
    global syntax_error
    syntax_error = True
    if p:
        print(f"✗ Syntax error at '{p.value}'")
    else:
        print("✗ Syntax error at EOF")


parser = yacc.yacc()
