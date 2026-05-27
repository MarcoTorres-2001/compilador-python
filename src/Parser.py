import sys

tablaSimbolos = []
listaTokens = []
tn = 0
ln = 0
Terminal = False
prec = 0

def buscaFactor(k, m):
    global listaTokens, tn, Terminal, prec
    factor = ""
    fac = ""
    if (m > k):
        token = listaTokens[k]
        if (len(token) > 1):
            token = listaTokens.pop(k)
            if (token[1] == 'NOT'):
                prec = 6
                fac = buscaFactor(k, m - 1)
                if (Terminal):
                    tn = tn + 1
                    factor = f"t{tn} = {fac} == 0\n"
                else:
                    factor = f"t{tn + 1} = t{tn} == 0\n"
                    tn = tn + 1
                    factor = fac + factor
                Terminal = False
            elif (token[0] == 'Const'):
                prec = 0
                Terminal = True
                if (token[1] == 'BOOL'):
                    if (token[2] == 'TRUE'):
                        factor = "1"
                        tn = tn + 1
                    if (token[2] == 'FALSE'):
                        factor = "0"
                        tn = tn + 1
                elif (token[1] == 'INT'):
                    factor = f"{token[2]}"
            elif (token[0] == 'ID'):
                prec = 0
                Terminal = True
                factor = f"{token[1]}"
    return factor

def buscaTerm(k, m):
    global listaTokens, tn, Terminal, prec
    n = m - 1
    code = ""
    a = True
    op = ''
    precDer = 0
    precIzq = 0
    tm = 0

    for token in listaTokens:
        if (token[0] == 'SEMICOLON' or token[0] == 'CLOSEP'):
            code = buscaFactor(k, m)
            return code
        elif(token[0] == 'OpArTerm'):
            break

    while (n >= k):
        token = listaTokens[n]
        if (token[0] == 'OpArTerm'):
            token = listaTokens.pop(n)
            if (n > k and n < (m - 1)):
                codDer = buscaFactor(n, m - 1)
                derTer = Terminal
                precDer = prec
                tm = tn
                codIzq = buscaTerm(k, n)
                izqTer = Terminal
                precIzq = prec
                a = False
                op = token[1]
                break
            else:
                print(f"Falta un operando para el operador {token[1]}")
                sys.exit(1)
        n = n - 1
    
    if a:
        code = buscaFactor(k, m)
    else:
        prec = 5
        if (op == 'MUL'):
            if (derTer and izqTer):
                code = f"t{tn + 1} = " + codIzq + " * " + codDer + "\n"
            else:
                if (precDer > precIzq):
                    if (derTer or izqTer):
                        code = codDer + f"t{tn + 1} = t{tn} * " + codIzq + "\n"
                    else:
                        code = codDer + codIzq + f"t{tn + 1} = t{tn} * " + f"t{tm}" + "\n"
                else:
                    if (derTer or izqTer):
                        code = codIzq + f"t{tn + 1} = t{tn} / " + codDer + "\n"
                    else:
                        code = codIzq + codDer + f"t{tn + 1} = t{tn} / " + f"t{tm}" + "\n"
        elif (op == 'DIV'):
            if (derTer and izqTer):
                code = f"t{tn + 1} = " + codIzq + " / " + codDer + "\n"
            else:
                if (precDer > precIzq):
                    if (derTer or izqTer):
                        code = codDer + f"t{tn + 1} = t{tn} + " + codIzq + "\n"
                    else:
                        code = codDer + codIzq + f"t{tn + 1} = t{tn} + " + f"t{tm}" + "\n"
                else:
                    if (derTer or izqTer):
                        code = codIzq + f"t{tn + 1} = t{tn} + " + codDer + "\n"
                    else:
                        code = codIzq + codDer + f"t{tn + 1} = t{tn} + " + f"t{tm}" + "\n"
        tn = tn + 1
        Terminal = False
    return code

def buscaAdExp(k, m):
    global listaTokens, tn, Terminal, prec
    n = m - 1
    code = ""
    a = True
    op = ''
    precIzq = 0
    precDer = 0
    tm = 0

    for token in listaTokens:
        if (token[0] == 'SEMICOLON' or token[0] == 'CLOSEP'):
            code = buscaTerm(k, m)
            return code
        elif(token[0] == 'OpArAd'):
            break

    while (n >= k):
        token = listaTokens[n]
        if (token[0] == 'OpArAd'):
            token = listaTokens.pop(n)
            if (n > k and n < (m - 1)):
                codDer = buscaTerm(n, m - 1)
                derTer = Terminal
                precDer = prec
                tm = tn
                codIzq = buscaAdExp(k, n)
                izqTer = Terminal
                precIzq = prec
                a = False
                op = token[1]
                break
            else:
                print(f"Falta un operando para el operador {token[1]}")
                sys.exit(1)
        n = n - 1
    
    if a:
        code = buscaTerm(k, m)
    else:
        prec = 4
        if (op == 'ADD'):
            if (derTer and izqTer):
                code = f"t{tn + 1} = " + codIzq + " + " + codDer + "\n"
            else:
                if (precDer > precIzq):
                    if (derTer or izqTer):
                        code = codDer + f"t{tn + 1} = t{tn} + " + codIzq + "\n"
                    else:
                        code = codDer + codIzq + f"t{tn + 1} = t{tn} + " + f"t{tm}" + "\n"
                else:
                    if (derTer or izqTer):
                        code = codIzq + f"t{tn + 1} = t{tn} + " + codDer + "\n"
                    else:
                        code = codIzq + codDer + f"t{tn + 1} = t{tn} + " + f"t{tm}" + "\n"
        elif (op == 'SUB'):
            if (derTer and izqTer):
                code = f"t{tn + 1} = " + codIzq + " - " + codDer + "\n"
            else:
                if (precDer > precIzq):
                    if (derTer or izqTer):
                        code = codDer + f"t{tn + 1} = t{tn} - " + codIzq + "\n"
                    else:
                        code = codDer + codIzq + f"t{tn + 1} = t{tn} - " + f"t{tm}" + "\n"
                else:
                    if (derTer or izqTer):
                        code = codIzq + f"t{tn + 1} = t{tn} - " + codDer + "\n"
                    else:
                        code = codIzq + codDer + f"t{tn + 1} = t{tn} - " + f"t{tm}" + "\n"
        tn = tn + 1
        Terminal = False
    return code

def buscaEqExp(k, m):
    global listaTokens, tn, Terminal, prec
    n = m - 1
    code = ""
    a = True
    precIzq = 0
    precDer = 0
    tm = 0

    for token in listaTokens:
        if (token[0] == 'SEMICOLON' or token[0] == 'CLOSEP'):
            code = buscaAdExp(k, m)
            return code
        elif(token[0] == 'CompOp'):
            break

    while (n >= k):
        token = listaTokens[n]
        if (token[0] == 'CompOp'):
            token = listaTokens.pop(n)
            if (n > k and n < (m - 1)):
                codDer = buscaAdExp(n, m - 1)
                derTer = Terminal
                precDer = prec
                tm = tn
                codIzq = buscaEqExp(k, n)
                izqTer = Terminal
                precIzq = prec
                a = False
                break
            else:
                print(f"Falta un operando para el operador {token[1]}")
                sys.exit(1)
        n = n - 1
    
    if a:
        code = buscaAdExp(k, m)
    else:
        prec = 3
        if (derTer and izqTer):
            code = f"t{tn + 1} = " + codIzq + " == " + codDer + "\n"
        else:
            if (precDer > precIzq):
                if (derTer or izqTer):
                    code = codDer + f"t{tn + 1} = t{tn} == " + codIzq + "\n"
                else:
                    code = codDer + codIzq + f"t{tn + 1} = t{tn} == " + f"t{tm}" + "\n"
            else:
                if (derTer or izqTer):
                    code = codIzq + f"t{tn + 1} = t{tn} == " + codDer + "\n"
                else:
                    code = codIzq + codDer + f"t{tn + 1} = t{tn} == " + f"t{tm}" + "\n"
        tn = tn + 1
        Terminal = False
    
    return code
    
def buscaAndExp(k, m):
    global listaTokens, tn, Terminal, prec
    n = m - 1
    code = ""
    a = True
    precIzq = 0
    precDer = 0
    tm = 0

    for token in listaTokens:
        if (token[0] == 'SEMICOLON' or token[0] == 'CLOSEP'):
            code = buscaEqExp(k, m)
            return code
        elif(token[0] == 'LogOp'):
            break

    while (n >= k):
        token = listaTokens[n]
        if (token[0] == 'LogOp'):
            if (token[1] == 'AND'):
                token = listaTokens.pop(n)
                if (n > k and n < (m - 1)):
                    codDer = buscaEqExp(n, m - 1)
                    derTer = Terminal
                    precDer = prec
                    tm = tn
                    codIzq = buscaAndExp(k, n)
                    izqTer = Terminal
                    precIzq = prec
                    a = False
                    break
                else:
                    print(f"Falta un operando para el operador {token[1]}")
                    sys.exit(1)
        n = n - 1
    
    if a:
        code = buscaEqExp(k, m)
    else:
        prec = 2
        if (derTer and izqTer):
            code = f"t{tn + 1} = " + codIzq + " && " + codDer + "\n"
        else:
            if (precDer > precIzq):
                if (derTer or izqTer):
                    code = codDer + f"t{tn + 1} = t{tn} && " + codIzq + "\n"
                else:
                    code = codDer + codIzq + f"t{tn + 1} = t{tn} && " + f"t{tm}" + "\n"
            else:
                if (derTer or izqTer):
                    code = codIzq + f"t{tn + 1} = t{tn} && " + codDer + "\n"
                else:
                    code = codIzq + codDer + f"t{tn + 1} = t{tn} && " + f"t{tm}" + "\n"
        tn = tn + 1
        Terminal = False
    
    return code

def buscaExpresion(k, m):
    global listaTokens, tn, Terminal, prec
    n = m - 1
    code = ""
    a = True
    precIzq = 0
    precDer = 0
    tm = 0

    for token in listaTokens:
        if (token[0] == 'SEMICOLON' or token[0] == 'CLOSEP'):
            code = buscaAndExp(k, m)
            return code
        elif(token[0] == 'LogOp'):
            break

    while (n >= k):
        token = listaTokens[n]
        if (token[0] == 'LogOp'):
            if (token[1] == 'OR'):
                token = listaTokens.pop(n)
                if (n > k and n < (m - 1)):
                    codDer = buscaAndExp(n, m - 1)
                    derTer = Terminal
                    precDer = prec
                    tm = tn
                    codIzq = buscaExpresion(k, n)
                    izqTer = Terminal
                    precIzq = prec
                    a = False
                    break
                else:
                    print(f"Falta un operando para el operador {token[1]}")
                    sys.exit(1)
        n = n - 1
    
    if a:
        code = buscaAndExp(k, m)
    else:
        prec = 1
        if (derTer and izqTer):
            code = f"t{tn + 1} = " + codIzq + " || " + codDer + "\n"
        else:
            if (precDer > precIzq):
                if (derTer or izqTer):
                    code = codDer + f"t{tn + 1} = t{tn} || " + codIzq + "\n"
                else:
                    code = codDer + codIzq + f"t{tn + 1} = t{tn} || " + f"t{tm}" + "\n"
            else:
                if (derTer or izqTer):
                    code = codIzq + f"t{tn + 1} = t{tn} || " + codDer + "\n"
                else:
                    code = codIzq + codDer + f"t{tn + 1} = t{tn} || " + f"t{tm}" + "\n"
        tn = tn + 1
        Terminal = False
    
    return code

def asignacion(idVar):
    global listaTokens, tablaSimbolos, tn, Terminal
    asig = ""
    expresion = ""
    a = True
    for variable in tablaSimbolos:
        if ((variable[0] == 'VAR') and (variable[2] == idVar)):
            asig = f"{idVar} "
            a = False
    if a:
        print(f"Variable {idVar} no encontrada")
        sys.exit(1)

    n = len(listaTokens)
    if (n > 0):
        token = listaTokens.pop(0)
        if (token[1] == 'ASG'):
            asig = asig + "= "
            p = 0
            for token in listaTokens:
                if (token[0] == 'SEMICOLON' or token[0] == 'CLOSEP'):
                    break
                else:
                    p = p + 1
            expresion = buscaExpresion(0, p)
            if Terminal:
                asig = asig + f"{expresion}"
            else:
                asig = expresion + asig + f"t{tn}\n"
            return asig
        else:
            print("Esperando: = para asignacion de variable ")
            sys.exit(1)

def declaracion(tipoVar):
    print("Buscando declaracion de variables")################################
    variable = ['VAR']
    global listaTokens, tablaSimbolos
    n = len(listaTokens)
    if (n > 0):
        token = listaTokens.pop(0)
        if (token[0] == 'ID'):
            variable = variable + [tipoVar, token[1], 0]
            tablaSimbolos = tablaSimbolos + [variable]
        else:
            print("Esperando ID en la declaracion de la variable")
            sys.exit(1)
    else:
        print("Esperando ID en la declaracion de la variable")
        sys.exit(1)

def buscaSentencia(idFunc):
    print("Buscando Sentencias") ###############################################
    global listaTokens, tn, ln, tablaSimbolos
    expresion = ""
    sentencia = ""
    asig = ""
    n = len(listaTokens)
    if(n > 0):
        token = listaTokens.pop(0)
        if ((token[0] == 'RETURN') or (token[0] == 'Type') or (token[0] =='ID')):
            if (token[0] == 'RETURN'):
                print("Return encontrado") ##################################################################
                m = 0
                for funcion in tablaSimbolos:
                    if ((funcion[0] == 'FUNCT') and (funcion[2] == idFunc) and (len(funcion) <= 3)):
                        tablaSimbolos[m][3] = True
                        break
                    else:
                        m = m + 1
                sentencia = "return "
                p = 0
                for token in listaTokens:
                    if (token[0] == 'SEMICOLON' or token[0] == 'CLOSEP'):
                        break
                    else:
                        p = p + 1
                expresion = buscaExpresion(0, p)
                if (Terminal):
                    sentencia = sentencia + expresion
                else:
                    sentencia = expresion + sentencia + f"t{tn}\n"

            elif (token[0] == 'Type'):
                declaracion(token[1])
            elif (token[0] == 'ID'):
                asig = asignacion(token[1])
                sentencia = asig + sentencia + "\n"
            
            token = listaTokens.pop(0)
            if (token[0] != 'SEMICOLON'):
                sys.exit(1)
        elif (token[0] == 'IF'):
            expresionIF = ""
            sentenciaIF = ""
            sentenciaELSE = ""
            i = True
            expTerm = True
            esperando = 'OPENP'
            tm = 0
            n = len(listaTokens)
            while (n > 0):
                token = listaTokens.pop(0)
                n = len(listaTokens)
                if token[0] == esperando:
                    if (token[0] == 'OPENP'):
                        expresionIF = buscaExpresion(0, len(listaTokens))
                        tm = tn
                        expTerm = Terminal
                        esperando = 'CLOSEP'
                    elif (token[0] == 'CLOSEP'):
                        esperando = 'OPENB'
                    elif (token[0] == 'OPENB'):
                        esperando = 'CLOSEB'
                        a = True
                        while(a and i):
                            sentenciaIF = sentenciaIF + buscaSentencia(idFunc)
                            if(listaTokens[0][0] == 'CLOSEB'):
                                a = False
                                i = False
                        while(a and (not i)):
                            sentenciaELSE = sentenciaELSE + buscaSentencia(idFunc)
                            if(listaTokens[0][0] == 'CLOSEB'):
                                a = False
                                i = True
                    elif (token[0] == 'CLOSEB'):
                        if (not i):
                            esperando = 'ELSE'
                        else:
                            if (expTerm):
                                sentencia = f"if {expresionIF} goto l{ln}\n{sentenciaELSE}\ngoto l{ln + 1}\nl{ln}:\n{sentenciaIF}\nl{ln + 1}:\n"
                            else:
                                sentencia = expresionIF + f"if t{tm} goto l{ln}\n{sentenciaELSE}\ngoto l{ln + 1}\nl{ln}:\n{sentenciaIF}\nl{ln + 1}:\n"
                            ln = ln + 2
                            break
                    elif (token[0] == 'ELSE'):
                        esperando = 'OPENB'
        elif (token[0] == 'WHILE'):
            expWHILE = ""
            sentWHILE = ""
            expTerm = True
            esperando = 'OPENP'
            tm = 0
            n = len(listaTokens)
            while (n > 0):
                token = listaTokens.pop(0)
                n = len(listaTokens)
                if token[0] == esperando:
                    if (token[0] == 'OPENP'):
                        expWHILE = buscaExpresion(0, len(listaTokens))
                        tm = tn
                        expTerm = Terminal
                        esperando = 'CLOSEP'
                    elif (token[0] == 'CLOSEP'):
                        esperando = 'OPENB'
                    elif (token[0] == 'OPENB'):
                        esperando = 'CLOSEB'
                        a = True
                        while(a):
                            sentWHILE = sentWHILE + buscaSentencia(idFunc)
                            if(listaTokens[0][0] == 'CLOSEB'):
                                a = False
                    elif (token[0] == 'CLOSEB'):
                        if (expTerm):
                            sentencia = f"l{ln}:\nif {expWHILE} goto l{ln + 1}\ngoto l{ln + 2}\nl{ln + 1}:\n{sentWHILE}\ngoto l{ln}\nl{ln + 2}:\n"
                        else:
                            sentencia = expWHILE + f"l{ln}:\nif t{tm} goto l{ln + 1}\ngoto l{ln + 2}\nl{ln + 1}:\n{sentWHILE}\ngoto l{ln}\nl{ln + 2}:\n"
                        ln = ln + 3
                        break
    return sentencia

def buscaFuncion():
    print("Buscando Funciones") #####################################################
    global listaTokens, tablaSimbolos
    esperando = 'Type'
    funcion = ['FUNCT']
    sentencia = ""
    n = len(listaTokens)
    while (n > 0):
        token = listaTokens.pop(0)
        n = len(listaTokens)
        if token[0] == esperando:
            if (token[0] == 'Type'):
                esperando = 'ID'
                funcion = funcion + [token[1]]
            elif (token[0] == 'ID'):
                esperando  = 'OPENP'
                funcion = funcion + [token[1], False]
            elif (token[0] == 'OPENP'):
                esperando = 'CLOSEP'
            elif (token[0] == 'CLOSEP'):
                etiqueta = funcion[2]
                tablaSimbolos = [funcion] + tablaSimbolos
                esperando = 'OPENB'
            elif (token[0] == 'OPENB'):
                esperando = 'CLOSEB'
                a = True
                while(a):
                    sentencia = sentencia + buscaSentencia(funcion[2])
                    if (len(listaTokens) == 0):
                        print("Esperando } para finalizar la funcion")
                        sys.exit(1)
                    if (listaTokens[0][0] == 'CLOSEB'):
                        a = False
                if (sentencia == ""):
                    print("La sentencia de la funcion esta vacia")
                    sys.exit(1)
            elif (token[0] == 'CLOSEB'):
                return  f"{etiqueta}:\n{sentencia}"
            else:
                print(f"Error: El token {token[0]} coincidio con lo esperado pero no con las opciones")
                sys.exit(1)
        else:
            print(f"Error: Esperando {esperando} en declaracion de funcion. Se recibió {token[0]}")
            print(listaTokens)###########################################################################
            sys.exit(1)
    print("Fin de funcion\n", listaTokens)

def parser(tokens):
    global listaTokens, tablaSimbolos
    listaTokens = tokens
    n = len(listaTokens)
    codigoIntermedio = ""
    while (n > 0):
        codigoIntermedio = codigoIntermedio + buscaFuncion()
        n = len(listaTokens)
    print("Generando Archivo")
    print(codigoIntermedio)
    print(tablaSimbolos)
    with open("codigoIntermedio.txt", "w", encoding="utf-8") as archivo:
        archivo.write(codigoIntermedio)
    return tablaSimbolos