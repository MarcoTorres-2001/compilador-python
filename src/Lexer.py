import sys
import re

def tokenizer(preToken):
    token = []
    n = 0
    caracter = preToken[0]
    if (caracter == '+'):
        token = token + [['OpArAd', 'ADD']]
        n = 1
    elif (caracter == '-'):
        token = token + [['OpArAd', 'SUB']]
        n = 1
    elif (caracter == '*'):
        token = token + [['OpArTerm', 'MUL']]
        n = 1
    elif (caracter == '/'):
        token = token + [['OpArTerm', 'DIV']]
        n = 1
    elif (caracter == '!'):
        token = token + [['OpUn', 'NOT']]
        n = 1
    elif (caracter == ';'):
        token = token + [['SEMICOLON']]
        n = 1
    elif (ord(caracter) == 40):
        token = token + [['OPENP']]
        n = 1
    elif (ord(caracter) == 41):
        token = token + [['CLOSEP']]
        n = 1
    elif (ord(caracter) == 123):
        token = token + [['OPENB']]
        n = 1
    elif (ord(caracter) == 125):
        token = token + [['CLOSEB']]
        n = 1
    elif (caracter == '&'):
        if (len(preToken) > 1):
            caracter == preToken[1]
            if (caracter == '&'):
                token = token + [['LogOp', 'AND']]
                n = 2
            else:
                print("Secuencia invalida:", preToken)
                sys.exit(1)
        else:
            print("Ingreso: &    Se espera: &&")
            sys.exit(1)
    elif (caracter == '|'):
        if (len(preToken) > 1):
            caracter == preToken[1]
            if (caracter == '|'):
                token = token + [['LogOp', 'OR']]
                n = 2
            else:
                print("Secuencia invalida:", preToken)
                sys.exit(1)
        else:
            print("Ingreso: |    Se espera: ||")
            sys.exit(1)
    elif (caracter == '='):
        if (len(preToken) > 1):
            caracter == preToken[1]
            if (caracter == '='):
                token = token + [['CompOp', 'EQ']]
                n = 2
            else:
                token = token + [['AsignOp', 'ASG']]
                n = 1
        else:
            token = token + [['AsignOp', 'ASG']]
            n = 1
    elif (preToken.startswith("int")):
        token = [['Type', 'INT']]
        n = 3
    elif (preToken.startswith("bool")):
        token = [['Type', 'BOOL']]
        n = 4
    elif (preToken.startswith("if")):
        token = [['IF']]
        n = 2
    elif (preToken.startswith("else")):
        token = [['ELSE']]
        n = 4
    elif (preToken.startswith("while")):
        token = [['WHILE']]
        n = 5
    elif (preToken.startswith("true")):
        token = [['Const', 'BOOL', 'TRUE']]
        n = 4
    elif (preToken.startswith("false")):
        token = [['Const', 'BOOL', 'FALSE']]
        n = 5
    elif (preToken.startswith("return")):
        token = [['RETURN']]
        n = 6
    else:
        patron = r"[A-Za-z][A-Za-z0-9_]*"
        match = re.match(patron, preToken)
        if match:
            identificador = match.group()
            token = token + [['ID', identificador]]
            n = len(identificador)
        else:
            patron = r"\d+"
            match = re.match(patron, preToken)
            if match:
                num = match.group()
                token = [['Const', 'INT', num]]
                n = len(num)
            else:
                print("Caracter:", caracter,"no valido")
                sys.exit(1)
    
    if (len(preToken) > n):
        return token + tokenizer(preToken[n:])
    return token
    


def lexer(codigoSanitizado):
    n = len(codigoSanitizado)
    listaTokens = []
    while n > 0:
        preToken = codigoSanitizado.pop(0)
        listaTokens = listaTokens + tokenizer(preToken)
        n = len(codigoSanitizado)
    return listaTokens