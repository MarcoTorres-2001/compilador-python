from Sanitizer import sanitizer
from Lexer import lexer
from Parser import parser
from Backend import backend
import sys

# Verificar que se haya pasado el nombre del archivo como argumento
if len(sys.argv) != 2:
    print("Uso: python3 Compiler.py ARCHIVO.txt")
    sys.exit(1)
# Obtener el nombre del archivo desde los argumentos
nombreArchivo = sys.argv[1]
#try:
codigoSanitizado = sanitizer(nombreArchivo)
print("Salida del Sanitizer:")
print(codigoSanitizado)

if (len(codigoSanitizado) == 0):
    print("El documento está vacio")
    exit(1)
listaTokens = lexer(codigoSanitizado)
print("Salida del Lexer:")
print(listaTokens)

tablaSimbolos = parser(listaTokens)

backend("codigoIntermedio.txt", "ensamblador.asm")

#except Exception as e:
#    print(f"Se produjo un error en el Compiler: {e}")
#    exit(1)
