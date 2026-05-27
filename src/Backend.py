def traducir(linea):
    linea = linea.strip()
    if not linea:
        return ""  # Ignorar líneas vacías

    if linea.endswith(":"):  # Etiqueta
        return linea

    if linea.startswith("if"):
        partes = linea.split()
        return f"CMP {partes[1]}, 0\nJNE {partes[3]}"

    if linea.startswith("goto"):
        _, etiqueta = linea.split()
        return f"JMP {etiqueta}"

    if linea.startswith("return"):
        partes = linea.split()
        if len(partes) == 2:
            return f"MOV EAX, {partes[1]}\nRET"
        return "RET"

    if "=" in linea:
        izq, der = linea.split("=", 1)
        izq = izq.strip()
        der = der.strip()

        # operaciones binarias
        for op_simbolo, asm_op in [(" + ", "ADD"), (" - ", "SUB"),
                                   (" * ", "MUL"), (" / ", "DIV"),
                                   (" && ", "AND"), (" || ", "OR"),
                                   (" == ", "CMP_EQ")]:
            if op_simbolo in der:
                op1, op2 = der.split(op_simbolo)
                op1 = op1.strip()
                op2 = op2.strip()

                if asm_op == "CMP_EQ":
                    return f"MOV R1, {op1}\nCMP R1, {op2}\nSETE AL\nMOV {izq}, AL"
                else:
                    return f"MOV R1, {op1}\n{asm_op} R1, {op2}\nMOV {izq}, R1"

        # asignación directa
        return f"MOV {izq}, {der}"

    return f"; Línea no reconocida: {linea}"


def backend(entrada, salida):
    with open(entrada, "r") as archivo_entrada, open(salida, "w") as archivo_salida:
        for linea in archivo_entrada:
            ensamblador = traducir(linea)
            if ensamblador:
                archivo_salida.write(ensamblador + "\n")



