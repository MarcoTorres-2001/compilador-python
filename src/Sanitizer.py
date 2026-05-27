import sys

def sanitizer(nombreArchivo):
    try:
        with open(nombreArchivo, 'r') as archivo:
            codigoFuente = archivo.read()
            codigoSanitizado = codigoFuente.split()
            return codigoSanitizado
    except FileNotFoundError:
        raise FileNotFoundError(f"El archivo '{nombreArchivo}' no se encontró.")
    except Exception as e:
        raise RuntimeError(f"Ocurrió un error en el Sanitizer: {e}")