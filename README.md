# Compilador Académico para Lenguaje Imperativo Simplificado

Proyecto académico que implementa un compilador para un lenguaje imperativo minimalista inspirado en la sintaxis de C. El compilador realiza análisis léxico, análisis sintáctico, manejo de tabla de símbolos y generación de código intermedio y pseudoensamblador.

El objetivo del proyecto es servir como una implementación educativa para comprender las etapas fundamentales del diseño de compiladores.

---

## Características

- Análisis léxico mediante tokenización.
- Parser descendente recursivo basado en gramática BNF.
- Manejo de:
  - Declaraciones de variables.
  - Asignaciones.
  - Funciones sin parámetros.
  - Estructuras `if / else`.
  - Ciclos `while`.
  - Expresiones aritméticas y lógicas.
- Tabla de símbolos.
- Generación de código intermedio.
- Generación de pseudoensamblador.

---

## Estructura del proyecto

```text
.
├── Compiler.py
├── Lexer.py
├── Parser.py
├── Ejemplo1.txt
├── Ejemplo2.txt
├── Ejemplo3.txt
└── README.md
```

> La estructura puede variar dependiendo de la organización final del repositorio.

---

## Requisitos

- Python 3.x

Verificar instalación:

```bash
python3 --version
```

---

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/usuario/repositorio.git
cd repositorio
```

No se requieren dependencias externas.

---

## Uso

Ejecutar el compilador indicando el archivo fuente:

```bash
python3 Compiler.py EjemploX.txt
```

Ejemplo:

```bash
python3 Compiler.py Ejemplo1.txt
```

Si el archivo no se encuentra en el directorio actual:

```bash
python3 Compiler.py ./ejemplos/Ejemplo1.txt
```

---

## Lenguaje soportado

### Funciones

Todas las funciones:

- Retornan `int`
- No reciben parámetros

Ejemplo:

```c
int main(){
    return 1;
}
```

---

### Declaración de variables

Variables enteras:

```c
int x;
```

Variables booleanas:

```c
bool flag;
```

---

### Asignaciones

```c
x = 10;
flag = true;
```

---

### Condicionales

```c
if(x){
    return 1;
}else{
    return 0;
}
```

---

### Ciclos

```c
while(true){
    x = x + 1;
}
```

---

## Operadores soportados

### Operadores aritméticos

| Operador | Descripción |
|----------|-------------|
| + | Suma |
| - | Resta |
| * | Multiplicación |
| / | División |

### Operadores lógicos

| Operador | Descripción |
|----------|-------------|
| && | AND |
| \|\| | OR |
| ! | Negación |

### Operadores de comparación

| Operador | Descripción |
|----------|-------------|
| == | Igualdad |

---

## Gramática formal (BNF)

```bnf
<program> ::= <function> { <function> }

<function> ::= "int" <id> "(" ")" "{"
               { <statement> }
               "}"

<statement> ::=
      "return" <exp> ";"
    | <assign> ";"
    | <decl> ";"
    | "if" "(" <exp> ")" "{"
          <statement>
      "}" "else" "{"
          <statement>
      "}"
    | "while" "(" <exp> ")" "{"
          <statement>
      "}"

<decl> ::= "int" <id>

<assign> ::= <id> "=" <exp>

<exp> ::= <logical-and-exp>
          { "||" <logical-and-exp> }

<logical-and-exp> ::= <equality-exp>
                      { "&&" <equality-exp> }

<equality-exp> ::= <additive-exp>
                   { "==" <additive-exp> }

<additive-exp> ::= <term>
                   { ("+" | "-") <term> }

<term> ::= <factor>
           { ("*" | "/") <factor> }

<factor> ::=
      <unary_op> <factor>
    | <int>
    | <id>
    | <bool>

<unary_op> ::= "!"
```

---

## Tokens soportados

| Token | Tipo |
|--------|------|
| + | OpArAd |
| - | OpArAd |
| * | OpArTerm |
| / | OpArTerm |
| ! | OpUn |
| ; | SEMICOLON |
| ( | OPENP |
| ) | CLOSEP |
| { | OPENB |
| } | CLOSEB |
| && | LogOp |
| \|\| | LogOp |
| == | CompOp |
| = | AssignOp |
| int | Type |
| bool | Type |
| if | IF |
| else | ELSE |
| while | WHILE |
| return | RETURN |
| true | BOOL |
| false | BOOL |

---

## Expresiones soportadas

Ejemplos válidos:

```c
x = 3 + 2 * 5;

flag = true || false;

x = !false && true;

y = (a == b);
```

Precedencia implementada:

1. `!`
2. `* /`
3. `+ -`
4. `==`
5. `&&`
6. `||`

---

## Ejemplo de entrada

Código fuente:

```c
int main(){

    bool x;
    int y;

    x = true;
    y = 2;

    if(x == 3){

        x = !false && true;
        y = 3 - 6 * 2;

    }else{

        x = false || true;
        y = 5 + 1 / 4;

    }

    if(y){

        return 1;

    }else{

        return 0;

    }

}
```

Código intermedio generado:

```text
main:

x = 1
y = 2

t2 = x == 3

if t2 goto l0

t11 = 0 || 1
x = t11

t12 = 1 / 4
t13 = t12 + 5

y = t13

goto l1

l0:

t5 = 0 == 0
t6 = t5 && 1

x = t6

t7 = 6 * 2
t8 = t7 - 3

y = t8

l1:

if y goto l2

return 0

goto l3

l2:

return 1

l3:
```

Pseudoensamblador:

```asm
main:

MOV x, 1
MOV y, 2

MOV R1, x
CMP R1, 3

SETE AL

MOV t2, AL

CMP t2, 0
JNE l0

...
```

---

## Arquitectura

### Lexer

Responsable de:

- Reconocimiento de tokens.
- Identificadores.
- Constantes.
- Operadores.

Patrones principales:

Identificadores:

```regex
[A-Za-z][A-Za-z0-9_]*
```

Constantes enteras:

```regex
\d+
```

---

### Parser

Implementado mediante descenso recursivo.

Jerarquía principal:

```text
buscaExpresion()

└── buscaAndExp()

    └── buscaEqExp()

        └── buscaAdExp()

            └── buscaTerm()

                └── buscaFactor()
```

Cada función corresponde directamente a una producción de la gramática.

---

### Tabla de símbolos

Permite:

- Registrar variables.
- Validar declaraciones.
- Controlar asignaciones.
- Gestionar tipos.

---

### Código intermedio

El compilador genera:

Variables temporales:

```text
t0
t1
t2
```

Etiquetas:

```text
l0
l1
l2
```

Usadas para:

- Saltos.
- Condicionales.
- Ciclos.

---

## Limitaciones

Este lenguaje fue diseñado con fines académicos y actualmente no implementa:

- Funciones con parámetros.
- Llamadas entre funciones.
- Arreglos.
- Estructuras complejas.
- Scope avanzado.
- Optimización.
- Generación de código máquina real.

---

## Objetivos académicos

El proyecto busca demostrar:

- Análisis léxico.
- Parsing.
- Gramáticas BNF.
- Precedencia de operadores.
- Tablas de símbolos.
- Código intermedio.
- Traducción a bajo nivel.

Sirviendo como base para futuras extensiones como:

- Análisis semántico.
- Optimización.
- Generación de código objeto.
- Backend real.

---

## Autores

Marco Antonio Torres Martínez

## Licencia

Proyecto desarrollado con fines académicos para el estudio de compiladores y lenguajes imperativos simplificados.