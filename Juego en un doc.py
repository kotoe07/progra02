# ============================================================
#   SOLARPUNK EN LUCHA  🌿⚡
#   Version simple para aprender Python
# ============================================================
#
#  Este programa tiene DOS juegos:
#    Juego 1: Hunde barcos balleneros (tipo batalla naval)
#    Juego 2: Lucha de facciones por la ciudad
#
#  Conceptos de Python que se usan aqui:
#    - Variables
#    - input() y print()
#    - if / elif / else
#    - while (ciclos)
#    - Listas  (ej: [1, 2, 3])
#    - Funciones  def nombre():
#    - import random  para numeros al azar
#
# ============================================================

import random


# ============================================================
#  PARTE 0: UTILIDADES GENERALES
#  (funciones pequeñas que usamos en todo el programa)
# ============================================================

def pausar():
    """Espera a que el usuario presione ENTER."""
    input("\n  Presiona ENTER para continuar...")


def separador():
    """Imprime una linea decorativa."""
    print("  " + "=" * 56)


def titulo(texto):
    """Imprime un titulo con bordes."""
    separador()
    print("  " + texto)
    separador()


# ============================================================
#  PARTE 1: JUEGO 1 — BARCOS BALLENEROS
# ============================================================
#
#  El tablero es una lista de listas (matriz).
#  Cada celda puede tener uno de estos valores:
#    "~"  = agua sin disparar
#    "."  = disparo fallido (no habia barco)
#    "X"  = impacto en un barco
#    "#"  = barco hundido
#    "0"  = barco 0 (invisible al jugador)
#    "1"  = barco 1 (invisible al jugador)
#    ... y asi para cada barco
#
# ============================================================

# Simbolos del tablero de barcos
AGUA          = "~"
FALLO         = "."
IMPACTO       = "X"
HUNDIDO       = "#"

# Los 5 barcos balleneros: (nombre, tamaño en celdas)
BARCOS = [
    ("Bote arpon",        1),
    ("Ballenero mediano", 3),
    ("Ballenero mediano", 3),
    ("Gran ballenero",    5),
    ("Gran ballenero",    5),
]


# ------------------------------------------------------------
# FUNCIONES DEL TABLERO DE BARCOS
# ------------------------------------------------------------

def crear_tablero_barcos(filas, columnas):
    """
    Crea un tablero vacio lleno de AGUA.
    Es una lista de listas — cada lista interna es una fila.

    Ejemplo con 3 filas y 4 columnas:
      [["~","~","~","~"],
       ["~","~","~","~"],
       ["~","~","~","~"]]
    """
    tablero = []
    fila_numero = 0
    while fila_numero < filas:
        fila = []
        col_numero = 0
        while col_numero < columnas:
            fila.append(AGUA)
            col_numero = col_numero + 1
        tablero.append(fila)
        fila_numero = fila_numero + 1
    return tablero


def imprimir_tablero_barcos(tablero, mostrar_barcos):
    """
    Imprime el tablero con letras en las filas y numeros en las columnas.

    mostrar_barcos = True  -> muestra donde estan los barcos (modo debug)
    mostrar_barcos = False -> oculta los barcos (modo jugador normal)
    """
    filas    = len(tablero)
    columnas = len(tablero[0])

    # Numeros de columnas en el encabezado
    encabezado = "        "
    col = 0
    while col < columnas:
        # Formatear el numero para que ocupe 3 espacios
        numero = str(col + 1)
        while len(numero) < 3:
            numero = " " + numero
        encabezado = encabezado + numero
        col = col + 1
    print(encabezado)
    print("        " + "---" * columnas)

    # Imprimir cada fila
    fila = 0
    while fila < filas:
        # La letra de la fila: A=0, B=1, C=2, etc.
        letra = chr(ord("A") + fila)
        linea = "   " + letra + "  |"

        col = 0
        while col < columnas:
            celda = tablero[fila][col]

            # Si la celda tiene un numero (id de barco) es un barco oculto
            if celda in ("0", "1", "2", "3", "4"):
                if mostrar_barcos:
                    celda = "B"  # mostrar como B si estamos en modo debug
                else:
                    celda = AGUA  # ocultar al jugador

            linea = linea + "  " + celda
            col = col + 1

        print(linea)
        fila = fila + 1

    print()


def cabe_el_barco(tablero, fila_inicio, col_inicio, tam, horizontal):
    """
    Pregunta: ¿puede colocarse un barco de este tamaño en esta posicion?
    Retorna True si cabe, False si no cabe.

    Revisa que:
      1. Todas las celdas esten dentro del tablero
      2. Todas las celdas esten vacias (AGUA)
    """
    filas    = len(tablero)
    columnas = len(tablero[0])

    i = 0
    while i < tam:
        if horizontal:
            f = fila_inicio
            c = col_inicio + i
        else:
            f = fila_inicio + i
            c = col_inicio

        # ¿Esta dentro del tablero?
        if f < 0 or f >= filas or c < 0 or c >= columnas:
            return False

        # ¿Esta la celda libre?
        if tablero[f][c] != AGUA:
            return False

        i = i + 1

    return True


def colocar_barco(tablero, fila_inicio, col_inicio, tam, horizontal, id_barco):
    """
    Coloca un barco en el tablero.
    Marca cada celda del barco con su id (ej: "0", "1", etc.)
    Guarda y retorna las coordenadas del barco para rastrearlo despues.
    """
    celdas_del_barco = []

    i = 0
    while i < tam:
        if horizontal:
            f = fila_inicio
            c = col_inicio + i
        else:
            f = fila_inicio + i
            c = col_inicio

        tablero[f][c] = id_barco
        celdas_del_barco.append([f, c])  # guardamos cada posicion
        i = i + 1

    return celdas_del_barco


def colocar_todos_los_barcos(tablero):
    """
    Coloca los 5 barcos en posiciones aleatorias.
    Retorna una lista con informacion de cada barco:
      [nombre, tamaño, impactos_recibidos, esta_hundido, lista_de_celdas]
    """
    filas    = len(tablero)
    columnas = len(tablero[0])

    registro = []  # aqui guardaremos info de cada barco

    id_numero = 0
    while id_numero < len(BARCOS):
        nombre, tam = BARCOS[id_numero]
        id_barco    = str(id_numero)

        colocado  = False
        intentos  = 0

        while not colocado and intentos < 500:
            horizontal  = random.choice([True, False])
            fila_inicio = random.randint(0, filas - 1)
            col_inicio  = random.randint(0, columnas - 1)

            if cabe_el_barco(tablero, fila_inicio, col_inicio, tam, horizontal):
                celdas = colocar_barco(tablero, fila_inicio, col_inicio, tam, horizontal, id_barco)
                # Guardamos: [nombre, tamaño total, impactos recibidos, hundido?, celdas]
                registro.append([nombre, tam, 0, False, celdas])
                colocado = True

            intentos = intentos + 1

        id_numero = id_numero + 1

    return registro


def disparar(tablero, registro, fila, col):
    """
    Realiza un disparo en la celda (fila, col).
    Actualiza el tablero y el registro de barcos.
    Retorna un mensaje explicando que paso.
    """
    celda = tablero[fila][col]

    # Si ya se disparo ahi antes
    if celda == FALLO or celda == IMPACTO or celda == HUNDIDO:
        return "Ya disparaste ahi. Elige otra celda."

    # Si la celda tiene AGUA, es un fallo
    if celda == AGUA:
        tablero[fila][col] = FALLO
        return "Agua... no habia nada."

    # Si la celda tiene el id de un barco, es un impacto
    id_barco    = celda         # el id es el caracter en la celda, ej "2"
    id_numero   = int(id_barco) # lo convertimos a numero para indexar la lista

    tablero[fila][col] = IMPACTO

    # Actualizar impactos en el registro
    # registro[id][2] es el contador de impactos
    registro[id_numero][2] = registro[id_numero][2] + 1

    nombre = registro[id_numero][0]
    tam    = registro[id_numero][1]
    golpes = registro[id_numero][2]

    # Si ya golpeamos todas las celdas del barco, se hunde
    if golpes >= tam:
        registro[id_numero][3] = True  # marcar como hundido

        # Marcar todas sus celdas con "#"
        celdas = registro[id_numero][4]
        i = 0
        while i < len(celdas):
            f = celdas[i][0]
            c = celdas[i][1]
            tablero[f][c] = HUNDIDO
            i = i + 1

        return "HUNDIDO: " + nombre + " se va al fondo del mar!"

    return "IMPACTO en " + nombre + "! (" + str(golpes) + "/" + str(tam) + " partes golpeadas)"


def todos_hundidos(registro):
    """
    Revisa si todos los barcos estan hundidos.
    Retorna True si ya ganamos, False si no.
    """
    i = 0
    while i < len(registro):
        if registro[i][3] == False:  # [3] es el campo "esta_hundido"
            return False
        i = i + 1
    return True


def mostrar_estado_barcos(registro):
    """Muestra cuantos impactos tiene cada barco."""
    print("  Estado de los barcos balleneros:")
    separador()
    i = 0
    while i < len(registro):
        nombre = registro[i][0]
        tam    = registro[i][1]
        golpes = registro[i][2]
        hundido = registro[i][3]

        if hundido:
            estado = "HUNDIDO"
        else:
            # Barra de progreso simple
            barra = ""
            j = 0
            while j < tam:
                if j < golpes:
                    barra = barra + "X"
                else:
                    barra = barra + "_"
                j = j + 1
            estado = "[" + barra + "] " + str(golpes) + "/" + str(tam)

        print("  " + nombre + ": " + estado)
        i = i + 1
    separador()


def leer_coordenada_barcos(tablero):
    """
    Pide al jugador que escriba una coordenada tipo 'A1', 'B3', etc.
    Sigue preguntando hasta que sea valida.
    Retorna [fila, columna] como indices de lista.
    """
    filas    = len(tablero)
    columnas = len(tablero[0])
    max_letra = chr(ord("A") + filas - 1)

    coordenada_valida = False
    fila = 0
    col  = 0

    while not coordenada_valida:
        entrada = input("  Coordenada (ej: A1, B4): ").strip().upper()

        # Debe tener al menos 2 caracteres
        if len(entrada) < 2:
            print("  Error: escribe una letra y un numero. Ejemplo: A3")
            continue

        letra      = entrada[0]
        numero_str = entrada[1:]

        # La letra debe ser valida (entre A y la ultima fila)
        if not letra.isalpha():
            print("  Error: el primer caracter debe ser una letra.")
            continue

        if ord(letra) < ord("A") or ord(letra) > ord("A") + filas - 1:
            print("  Error: fila invalida. Usa letras de A a " + max_letra + ".")
            continue

        # El numero debe ser un entero valido
        if not numero_str.isdigit():
            print("  Error: el numero de columna no es valido.")
            continue

        numero = int(numero_str)
        if numero < 1 or numero > columnas:
            print("  Error: columna invalida. Usa numeros del 1 al " + str(columnas) + ".")
            continue

        # Convertir a indices de lista (empiezan en 0)
        fila = ord(letra) - ord("A")
        col  = numero - 1
        coordenada_valida = True

    return [fila, col]


# ------------------------------------------------------------
# FUNCION PRINCIPAL DEL JUEGO 1
# ------------------------------------------------------------

def jugar_barcos():
    """
    Loop principal del Juego 1.
    Crea el tablero, coloca los barcos y deja al jugador disparar.
    """
    titulo("JUEGO 1: LUCHA CONTRA BARCOS BALLENEROS")
    print()
    print("  Los barcos balleneros estan matando ballenas y delfines.")
    print("  Tu mision: hundir todos los barcos.")
    print()
    print("  Simbolos del tablero:")
    print("    ~  = Agua sin explorar")
    print("    .  = Disparo fallido")
    print("    X  = Impacto en barco")
    print("    #  = Barco hundido")
    pausar()

    # Pedir tamaño del tablero
    print()
    print("  Tamaño del tablero:")
    print("  1) Pequeño  (5 filas x 8 columnas)")
    print("  2) Mediano  (9 filas x 12 columnas)")
    print("  3) Grande   (12 filas x 16 columnas)")

    filas    = 9
    columnas = 12
    opcion_valida = False
    while not opcion_valida:
        opcion = input("  Elige tamaño (1-3): ").strip()
        if opcion == "1":
            filas    = 5
            columnas = 8
            opcion_valida = True
        elif opcion == "2":
            filas    = 9
            columnas = 12
            opcion_valida = True
        elif opcion == "3":
            filas    = 12
            columnas = 16
            opcion_valida = True
        else:
            print("  Escribe 1, 2 o 3.")

    # Crear tablero y colocar barcos
    tablero  = crear_tablero_barcos(filas, columnas)
    registro = colocar_todos_los_barcos(tablero)

    tiros_usados  = 0
    jugando       = True

    while jugando:
        print()
        titulo("JUEGO 1 — Tablero " + str(filas) + "x" + str(columnas))
        print("  Tiros usados: " + str(tiros_usados))
        print()
        imprimir_tablero_barcos(tablero, mostrar_barcos=False)
        mostrar_estado_barcos(registro)

        # Leer coordenada del jugador
        print()
        coordenada = leer_coordenada_barcos(tablero)
        fila = coordenada[0]
        col  = coordenada[1]

        # Disparar
        mensaje = disparar(tablero, registro, fila, col)
        tiros_usados = tiros_usados + 1

        print()
        print("  " + mensaje)

        # Verificar si gano
        if todos_hundidos(registro):
            print()
            titulo("VICTORIA!")
            imprimir_tablero_barcos(tablero, mostrar_barcos=True)
            print("  Hundiste todos los barcos balleneros!")
            print("  Tiros usados: " + str(tiros_usados))
            print("  Las ballenas y delfines estan a salvo. ")
            pausar()
            jugando = False
        else:
            pausar()


# ============================================================
#  PARTE 2: JUEGO 2 — EL FUTURO SOLARPUNK SE CONSTRUYE HOY
# ============================================================
#
#  El tablero de la ciudad usa estos simbolos:
#    " " = terreno vacio
#    Urbanitas (malos):  M = Megatienda, E = Edificio, P = Parqueo
#    Guerrillas:         j = Jardin, g = Granja, c = Ciclovias
#    Sostenibles (tu):   p = Parque, a = Agrivoltaico, v = Via mixta
#
#  Cada ronda tiene 3 turnos:
#    Turno 1: Urbanitas actuan solos (computadora)
#    Turno 2: Guerrillas actuan de noche (computadora)
#    Turno 3: Tu (Sostenibles) actuas
#
# ============================================================

# Simbolos de cada faccion
VACIO = " "

# Urbanitas
U_MEGATIENDA = "M"
U_EDIFICIO   = "E"
U_PARQUEO    = "P"
URBANITAS    = [U_MEGATIENDA, U_EDIFICIO, U_PARQUEO]

# Guerrillas
G_JARDIN   = "j"
G_GRANJA   = "g"
G_CICLO    = "c"
GUERRILLAS = [G_JARDIN, G_GRANJA, G_CICLO]

# Sostenibles (el jugador)
S_PARQUE  = "p"
S_AGRI    = "a"
S_VIA     = "v"
SOSTENIBLES = [S_PARQUE, S_AGRI, S_VIA]

# Nombres para mostrar bonito
NOMBRE_CELDA = {
    VACIO:        "Vacio",
    U_MEGATIENDA: "Mega-tienda",
    U_EDIFICIO:   "Edificio brutalista",
    U_PARQUEO:    "Parqueo",
    G_JARDIN:     "Jardin clandestino",
    G_GRANJA:     "Granja urbana",
    G_CICLO:      "Ciclovias",
    S_PARQUE:     "Parque publico",
    S_AGRI:       "Area agrivoltaica",
    S_VIA:        "Via mixta",
}


# ------------------------------------------------------------
# FUNCIONES DEL TABLERO DE LA CIUDAD
# ------------------------------------------------------------

def crear_tablero_ciudad(filas, columnas):
    """Crea un tablero de ciudad vacio."""
    tablero = []
    f = 0
    while f < filas:
        fila = []
        c = 0
        while c < columnas:
            fila.append(VACIO)
            c = c + 1
        tablero.append(fila)
        f = f + 1
    return tablero


def imprimir_tablero_ciudad(tablero):
    """Imprime el tablero de la ciudad con coordenadas."""
    filas    = len(tablero)
    columnas = len(tablero[0])

    # Encabezado de columnas
    encabezado = "        "
    c = 0
    while c < columnas:
        numero = str(c + 1)
        while len(numero) < 3:
            numero = " " + numero
        encabezado = encabezado + numero
        c = c + 1
    print(encabezado)
    print("        " + "---" * columnas)

    # Filas
    f = 0
    while f < filas:
        letra = chr(ord("A") + f)
        linea = "   " + letra + "  |"
        c = 0
        while c < columnas:
            linea = linea + "  " + tablero[f][c]
            c = c + 1
        print(linea)
        f = f + 1

    print()
    # Leyenda breve
    print("  Urbanitas (mal): M=Megatienda  E=Edificio  P=Parqueo")
    print("  Guerrillas:      j=Jardin      g=Granja    c=Ciclovias")
    print("  Sostenibles (ti):p=Parque      a=Agrivolt. v=Via mixta")
    print("  Espacio vacio: ' '")
    print()


def contar_celdas(tablero, lista_simbolos):
    """
    Cuenta cuantas celdas del tablero tienen un simbolo de la lista.
    Util para saber cuanto territorio tiene cada faccion.
    """
    total = 0
    f = 0
    while f < len(tablero):
        c = 0
        while c < len(tablero[f]):
            if tablero[f][c] in lista_simbolos:
                total = total + 1
            c = c + 1
        f = f + 1
    return total


def mostrar_marcador(tablero):
    """Muestra cuantas celdas tiene cada faccion."""
    filas    = len(tablero)
    columnas = len(tablero[0])
    total    = filas * columnas

    u = contar_celdas(tablero, URBANITAS)
    g = contar_celdas(tablero, GUERRILLAS)
    s = contar_celdas(tablero, SOSTENIBLES)
    v = total - u - g - s

    separador()
    print("  MARCADOR DE TERRITORIOS")
    separador()
    print("  Urbanitas:   " + str(u) + " celdas")
    print("  Guerrillas:  " + str(g) + " celdas")
    print("  Sostenibles: " + str(s) + " celdas")
    print("  Vacio:       " + str(v) + " celdas")
    print("  Total:       " + str(total) + " celdas")
    separador()


def buscar_celdas_vacias(tablero):
    """
    Retorna una lista con las coordenadas [fila, col] de todas las celdas vacias.
    """
    vacias = []
    f = 0
    while f < len(tablero):
        c = 0
        while c < len(tablero[f]):
            if tablero[f][c] == VACIO:
                vacias.append([f, c])
            c = c + 1
        f = f + 1
    return vacias


def buscar_celdas_de_faccion(tablero, lista_simbolos):
    """
    Retorna lista de coordenadas [fila, col] que pertenecen a la faccion dada.
    """
    celdas = []
    f = 0
    while f < len(tablero):
        c = 0
        while c < len(tablero[f]):
            if tablero[f][c] in lista_simbolos:
                celdas.append([f, c])
            c = c + 1
        f = f + 1
    return celdas


def buscar_adyacentes_vacias(tablero, lista_simbolos):
    """
    Busca celdas vacias que esten al lado de una celda de la faccion.
    Sirve para saber donde puede expandirse una faccion.
    """
    filas    = len(tablero)
    columnas = len(tablero[0])
    resultado = []

    f = 0
    while f < filas:
        c = 0
        while c < columnas:
            if tablero[f][c] in lista_simbolos:
                # Revisar las 4 celdas adyacentes: arriba, abajo, izquierda, derecha
                for df, dc in [[-1, 0], [1, 0], [0, -1], [0, 1]]:
                    nf = f + df
                    nc = c + dc
                    if 0 <= nf < filas and 0 <= nc < columnas:
                        if tablero[nf][nc] == VACIO and [nf, nc] not in resultado:
                            resultado.append([nf, nc])
            c = c + 1
        f = f + 1
    return resultado


# ------------------------------------------------------------
# TURNOS DE CADA FACCION
# ------------------------------------------------------------

def turno_urbanitas(tablero):
    """
    Turno de los Urbanitas (computadora).
    Acciones:
      1. Colocar estructura nueva en celda vacia
      2. Expandir hacia celdas vacias adyacentes
      3. Con 30% de probabilidad, destruir algo solarpunk
    """
    print()
    titulo("TURNO: URBANITAS (computadora)")
    print("  Los Urbanitas construyen su concreto...")
    print()

    vacias = buscar_celdas_vacias(tablero)

    # Accion 1: Colocar 2 estructuras nuevas en celdas vacias
    colocadas = 0
    while colocadas < 2 and len(vacias) > 0:
        indice  = random.randint(0, len(vacias) - 1)
        coord   = vacias[indice]
        f       = coord[0]
        c       = coord[1]
        tipo    = random.choice(URBANITAS)
        tablero[f][c] = tipo
        letra   = chr(ord("A") + f)
        print("  Urbanitas construyeron " + NOMBRE_CELDA[tipo] + " en " + letra + str(c + 1))
        vacias.remove(coord)
        colocadas = colocadas + 1

    # Accion 2: Expandir hacia adyacentes
    adyacentes = buscar_adyacentes_vacias(tablero, URBANITAS)
    if len(adyacentes) > 0:
        indice = random.randint(0, len(adyacentes) - 1)
        coord  = adyacentes[indice]
        f      = coord[0]
        c      = coord[1]
        tipo   = random.choice(URBANITAS)
        tablero[f][c] = tipo
        letra  = chr(ord("A") + f)
        print("  Urbanitas expandieron " + NOMBRE_CELDA[tipo] + " a " + letra + str(c + 1))

    # Accion 3: 30% de probabilidad de destruir algo solarpunk
    if random.random() < 0.30:
        solarpunk = buscar_celdas_de_faccion(tablero, GUERRILLAS + SOSTENIBLES)
        if len(solarpunk) > 0:
            indice = random.randint(0, len(solarpunk) - 1)
            coord  = solarpunk[indice]
            f      = coord[0]
            c      = coord[1]
            nombre_viejo = NOMBRE_CELDA[tablero[f][c]]
            tablero[f][c] = VACIO
            letra  = chr(ord("A") + f)
            print("  Los Urbanitas demolieron " + nombre_viejo + " en " + letra + str(c + 1))

    print()
    imprimir_tablero_ciudad(tablero)
    mostrar_marcador(tablero)
    pausar()


def turno_guerrillas(tablero):
    """
    Turno de las Guerrillas (computadora). Actuan de noche.
    Acciones:
      1. Colocar 2 estructuras nuevas
      2. Expandir hacia celdas vacias adyacentes
      3. Con 35% de probabilidad, demoler algo de Urbanitas (accion directa!)
      4. Luego, la municipalidad puede borrar 1 cosa de guerrillas (50%)
    """
    print()
    titulo("TURNO: GUERRILLAS (computadora) — cae la noche...")
    print("  Las guerrillas salen a resignificar espacios...")
    print()

    vacias = buscar_celdas_vacias(tablero)

    # Accion 1: Colocar 2 estructuras
    colocadas = 0
    while colocadas < 2 and len(vacias) > 0:
        indice  = random.randint(0, len(vacias) - 1)
        coord   = vacias[indice]
        f       = coord[0]
        c       = coord[1]
        tipo    = random.choice(GUERRILLAS)
        tablero[f][c] = tipo
        letra   = chr(ord("A") + f)
        print("  Guerrillas plantaron " + NOMBRE_CELDA[tipo] + " en " + letra + str(c + 1))
        vacias.remove(coord)
        colocadas = colocadas + 1

    # Accion 2: Expandir
    adyacentes = buscar_adyacentes_vacias(tablero, GUERRILLAS + SOSTENIBLES)
    if len(adyacentes) > 0:
        indice = random.randint(0, len(adyacentes) - 1)
        coord  = adyacentes[indice]
        f      = coord[0]
        c      = coord[1]
        tipo   = random.choice(GUERRILLAS)
        tablero[f][c] = tipo
        letra  = chr(ord("A") + f)
        print("  Guerrillas expandieron a " + letra + str(c + 1))

    # Accion 3: Accion directa contra Urbanitas (35%)
    if random.random() < 0.35:
        urbanitas = buscar_celdas_de_faccion(tablero, URBANITAS)
        if len(urbanitas) > 0:
            indice = random.randint(0, len(urbanitas) - 1)
            coord  = urbanitas[indice]
            f      = coord[0]
            c      = coord[1]
            nombre_viejo = NOMBRE_CELDA[tablero[f][c]]
            tablero[f][c] = G_JARDIN  # lo convierten en jardin clandestino
            letra  = chr(ord("A") + f)
            print("  ACCION DIRECTA! Las guerrillas convirtieron " + nombre_viejo + " -> Jardin en " + letra + str(c + 1))

    # Accion 4: La municipalidad borra algo de guerrillas (50%)
    if random.random() < 0.50:
        celdas_g = buscar_celdas_de_faccion(tablero, GUERRILLAS)
        if len(celdas_g) > 0:
            indice = random.randint(0, len(celdas_g) - 1)
            coord  = celdas_g[indice]
            f      = coord[0]
            c      = coord[1]
            nombre_viejo = NOMBRE_CELDA[tablero[f][c]]
            tablero[f][c] = VACIO
            letra  = chr(ord("A") + f)
            print("  La municipalidad demolicó " + nombre_viejo + " en " + letra + str(c + 1) + " (sin permisos!)")

    print()
    imprimir_tablero_ciudad(tablero)
    mostrar_marcador(tablero)
    pausar()


def leer_coordenada_ciudad(tablero):
    """
    Pide al jugador una coordenada tipo A1, B3, etc.
    Solo acepta coordenadas validas dentro del tablero.
    """
    filas    = len(tablero)
    columnas = len(tablero[0])
    max_letra = chr(ord("A") + filas - 1)

    valida = False
    fila   = 0
    col    = 0

    while not valida:
        entrada = input("  Coordenada (ej: A1): ").strip().upper()

        if len(entrada) < 2:
            print("  Error: escribe una letra y un numero. Ejemplo: A3")
            continue

        letra      = entrada[0]
        numero_str = entrada[1:]

        if not letra.isalpha():
            print("  Error: el primer caracter debe ser una letra.")
            continue

        if ord(letra) < ord("A") or ord(letra) > ord("A") + filas - 1:
            print("  Error: fila invalida. Letras validas: A a " + max_letra)
            continue

        if not numero_str.isdigit():
            print("  Error: el numero de columna no es valido.")
            continue

        numero = int(numero_str)
        if numero < 1 or numero > columnas:
            print("  Error: columna invalida. Numeros validos: 1 a " + str(columnas))
            continue

        fila  = ord(letra) - ord("A")
        col   = numero - 1
        valida = True

    return [fila, col]


def turno_sostenibles(tablero, acciones_disponibles):
    """
    Turno del jugador (Sostenibles). Amanece.
    El jugador tiene 'acciones_disponibles' movimientos.
    Puede: colocar, expandir o demoler estructuras Urbanitas.
    """
    print()
    titulo("TU TURNO: SOSTENIBLES — amanece!")
    print("  Es tu turno de construir el futuro.")
    print("  Tienes " + str(acciones_disponibles) + " acciones.")
    print()
    imprimir_tablero_ciudad(tablero)
    mostrar_marcador(tablero)

    acciones_hechas = 0

    while acciones_hechas < acciones_disponibles:
        restantes = acciones_disponibles - acciones_hechas
        print()
        print("  Acciones restantes: " + str(restantes))
        print("  Que quieres hacer?")
        print("  1) Colocar estructura en celda vacia")
        print("  2) Expandir estructura existente")
        print("  3) Demoler estructura Urbanita")
        print("  4) Pasar (terminar tu turno)")

        opcion = input("  Elige (1-4): ").strip()

        # OPCION 1: Colocar estructura nueva
        if opcion == "1":
            print()
            print("  Que tipo de estructura quieres colocar?")
            print("  1) Parque publico     (p)")
            print("  2) Area agrivoltaica  (a)")
            print("  3) Via mixta          (v)")
            tipo_opcion = input("  Elige (1-3): ").strip()

            if tipo_opcion == "1":
                tipo = S_PARQUE
            elif tipo_opcion == "2":
                tipo = S_AGRI
            elif tipo_opcion == "3":
                tipo = S_VIA
            else:
                print("  Opcion invalida.")
                continue

            print("  En que coordenada? (debe estar vacia)")
            coord = leer_coordenada_ciudad(tablero)
            f     = coord[0]
            c     = coord[1]

            if tablero[f][c] != VACIO:
                print("  Esa celda no esta vacia. Elige otra.")
                continue

            tablero[f][c] = tipo
            letra = chr(ord("A") + f)
            print("  Colocaste " + NOMBRE_CELDA[tipo] + " en " + letra + str(c + 1) + "!")
            acciones_hechas = acciones_hechas + 1

        # OPCION 2: Expandir
        elif opcion == "2":
            adyacentes = buscar_adyacentes_vacias(tablero, SOSTENIBLES + GUERRILLAS)
            if len(adyacentes) == 0:
                print("  No hay celdas vacias al lado de tus estructuras o las guerrillas.")
                continue

            print("  Celdas vacias adyacentes a estructuras aliadas:")
            i = 0
            while i < len(adyacentes) and i < 8:
                coord = adyacentes[i]
                letra = chr(ord("A") + coord[0])
                print("    " + str(i + 1) + ") " + letra + str(coord[1] + 1))
                i = i + 1

            print()
            print("  Que tipo de estructura para expandir?")
            print("  1) Parque publico  2) Agrivoltaico  3) Via mixta")
            tipo_opcion = input("  Elige (1-3): ").strip()

            if tipo_opcion == "1":
                tipo = S_PARQUE
            elif tipo_opcion == "2":
                tipo = S_AGRI
            elif tipo_opcion == "3":
                tipo = S_VIA
            else:
                print("  Opcion invalida.")
                continue

            print("  En que coordenada quieres expandir?")
            coord = leer_coordenada_ciudad(tablero)
            f     = coord[0]
            c     = coord[1]

            if tablero[f][c] != VACIO:
                print("  Esa celda no esta vacia.")
                continue

            if coord not in adyacentes:
                print("  Esa celda no esta al lado de estructuras aliadas.")
                continue

            tablero[f][c] = tipo
            letra = chr(ord("A") + f)
            print("  Expandiste " + NOMBRE_CELDA[tipo] + " a " + letra + str(c + 1) + "!")
            acciones_hechas = acciones_hechas + 1

        # OPCION 3: Demoler Urbanitas
        elif opcion == "3":
            urbanitas = buscar_celdas_de_faccion(tablero, URBANITAS)
            if len(urbanitas) == 0:
                print("  No hay estructuras Urbanitas para demoler.")
                continue

            print("  Estructuras Urbanitas en el tablero:")
            i = 0
            while i < len(urbanitas) and i < 8:
                coord = urbanitas[i]
                letra = chr(ord("A") + coord[0])
                nombre = NOMBRE_CELDA[tablero[coord[0]][coord[1]]]
                print("    " + str(i + 1) + ") " + letra + str(coord[1] + 1) + " — " + nombre)
                i = i + 1

            print()
            print("  Coordenada a demoler?")
            coord = leer_coordenada_ciudad(tablero)
            f     = coord[0]
            c     = coord[1]

            if tablero[f][c] not in URBANITAS:
                print("  Esa celda no tiene una estructura Urbanita.")
                continue

            nombre_viejo = NOMBRE_CELDA[tablero[f][c]]
            tablero[f][c] = VACIO
            letra = chr(ord("A") + f)
            print("  Demoliste " + nombre_viejo + " en " + letra + str(c + 1) + "! Espacio libre.")
            acciones_hechas = acciones_hechas + 1

        # OPCION 4: Pasar
        elif opcion == "4":
            print("  Pasaste tu turno.")
            acciones_hechas = acciones_disponibles  # salir del while

        else:
            print("  Opcion invalida. Escribe 1, 2, 3 o 4.")
            continue

        # Mostrar el tablero actualizado despues de cada accion
        if opcion in ("1", "2", "3"):
            print()
            imprimir_tablero_ciudad(tablero)
            mostrar_marcador(tablero)


def verificar_ganador(tablero):
    """
    Verifica si alguien gano por dominio total (mas del 80% del tablero).
    Retorna "urbanitas", "solarpunk", o "" si nadie gano aun.

    Metodo 1 de victoria: dominio total
    """
    filas    = len(tablero)
    columnas = len(tablero[0])
    total    = filas * columnas
    umbral   = int(total * 0.80)  # 80% del tablero

    u = contar_celdas(tablero, URBANITAS)
    g = contar_celdas(tablero, GUERRILLAS)
    s = contar_celdas(tablero, SOSTENIBLES)

    if u >= umbral:
        return "urbanitas"
    if g + s >= umbral:
        return "solarpunk"
    return ""  # nadie llega al 80% todavia


def ganador_por_territorio(tablero):
    """
    Compara territorios y retorna quien tiene mas celdas.
    Metodo 2 de victoria: mayor territorio al final de las rondas.
    Metodo 3 de victoria: se acabo el tiempo, mismo calculo.
    """
    u = contar_celdas(tablero, URBANITAS)
    g = contar_celdas(tablero, GUERRILLAS)
    s = contar_celdas(tablero, SOSTENIBLES)

    solarpunk = g + s

    if u > solarpunk:
        return "urbanitas"
    elif solarpunk > u:
        return "solarpunk"
    else:
        return "empate"


def mostrar_resultado(tablero, razon, metodo):
    """Muestra la pantalla final con el ganador."""
    print()
    titulo("RESULTADO FINAL")
    imprimir_tablero_ciudad(tablero)
    mostrar_marcador(tablero)

    print("  Metodo de victoria: " + metodo)
    print("  Razon: " + razon)
    print()

    ganador = ganador_por_territorio(tablero)

    if ganador == "solarpunk":
        separador()
        print("  VICTORIA SOLARPUNK!")
        print("  Entre guerrillas y disenadores construyeron")
        print("  una ciudad mejor para todas las personas.")
        print("  El futuro se construye hoy.")
        separador()
    elif ganador == "urbanitas":
        separador()
        print("  LOS URBANITAS GANARON...")
        print("  La ciudad se lleno de concreto y parqueos.")
        print("  Pero la lucha no termina. La proxima vez, mas fuerte!")
        separador()
    else:
        separador()
        print("  EMPATE — La ciudad quedo dividida.")
        print("  Ninguna faccion domino. La lucha continua...")
        separador()

    pausar()


# ------------------------------------------------------------
# FUNCION PRINCIPAL DEL JUEGO 2
# ------------------------------------------------------------

def jugar_solarpunk():
    """
    Loop principal del Juego 2.
    Rondas de 3 turnos: Urbanitas -> Guerrillas -> Tu (Sostenibles).
    """
    titulo("JUEGO 2: EL FUTURO SOLARPUNK SE CONSTRUYE HOY")
    print()
    print("  Tres facciones luchan por la ciudad:")
    print("  M/E/P = URBANITAS   — construyen concreto y parqueos")
    print("  j/g/c = GUERRILLAS  — jardines clandestinos de noche")
    print("  p/a/v = SOSTENIBLES — eres tu! parques y vias mixtas")
    print()
    print("  Cada ronda: Urbanitas van primero, luego Guerrillas,")
    print("  y finalmente eres tu.")
    pausar()

    # Pedir tamaño del tablero
    print()
    print("  Tamaño del tablero:")
    print("  1) Pequeno  (5 filas x 8 columnas)")
    print("  2) Mediano  (9 filas x 12 columnas)")
    print("  3) Grande   (12 filas x 16 columnas)")

    filas    = 9
    columnas = 12
    opcion_valida = False
    while not opcion_valida:
        opcion = input("  Elige tamaño (1-3): ").strip()
        if opcion == "1":
            filas    = 5
            columnas = 8
            opcion_valida = True
        elif opcion == "2":
            filas    = 9
            columnas = 12
            opcion_valida = True
        elif opcion == "3":
            filas    = 12
            columnas = 16
            opcion_valida = True
        else:
            print("  Escribe 1, 2 o 3.")

    # Pedir cuantas rondas
    print()
    print("  Cuantas rondas quieres jugar?")
    print("  1) 3 rondas  (rapido)")
    print("  2) 5 rondas  (estandar)")
    print("  3) 8 rondas  (largo)")

    total_rondas  = 5
    opcion_valida = False
    while not opcion_valida:
        opcion = input("  Elige (1-3): ").strip()
        if opcion == "1":
            total_rondas  = 3
            opcion_valida = True
        elif opcion == "2":
            total_rondas  = 5
            opcion_valida = True
        elif opcion == "3":
            total_rondas  = 8
            opcion_valida = True
        else:
            print("  Escribe 1, 2 o 3.")

    # Crear tablero de la ciudad
    tablero = crear_tablero_ciudad(filas, columnas)
    ronda   = 1

    while ronda <= total_rondas:
        print()
        separador()
        print("  RONDA " + str(ronda) + " de " + str(total_rondas))
        separador()
        pausar("  Presiona ENTER para iniciar la ronda " + str(ronda) + "...")

        # Turno 1: Urbanitas
        turno_urbanitas(tablero)

        # Revisar victoria por dominio (Metodo 1)
        ganador = verificar_ganador(tablero)
        if ganador == "urbanitas":
            mostrar_resultado(tablero, "Urbanitas dominaron mas del 80%", "Metodo 1: Dominio total")
            return

        # Turno 2: Guerrillas
        turno_guerrillas(tablero)

        # Turno 3: Tu (Sostenibles)
        turno_sostenibles(tablero, acciones_disponibles=3)

        # Revisar victoria por dominio (Metodo 1)
        ganador = verificar_ganador(tablero)
        if ganador == "solarpunk":
            mostrar_resultado(tablero, "Solarpunk domino mas del 80%!", "Metodo 1: Dominio total")
            return

        ronda = ronda + 1

    # Si se acabaron las rondas -> Metodo 2: mayor territorio
    # Nota: si el tiempo se acabo sin jugar todas las rondas seria Metodo 3,
    # pero como el jugador llego hasta el final, usamos Metodo 2.
    mostrar_resultado(
        tablero,
        "Se completaron las " + str(total_rondas) + " rondas. Gano quien mas construyo.",
        "Metodo 2: Mayor territorio al final"
    )


# ============================================================
#  PARTE 3: MENU PRINCIPAL
# ============================================================

def mostrar_menu():
    """Imprime el menu principal."""
    print()
    titulo("SOLARPUNK EN LUCHA")
    print()
    print("  El Solarpunk nacio en Brasil (2008) como un movimiento")
    print("  que imagina utopias sostenibles y las usa de brujula.")
    print("  En estos juegos, eres parte de esa lucha.")
    print()
    separador()
    print("  1) Juego 1: Lucha contra barcos balleneros")
    print("  2) Juego 2: El futuro solarpunk se construye hoy")
    print("  3) Que es el Solarpunk?")
    print("  4) Salir")
    separador()
    print()


def mostrar_que_es_solarpunk():
    """Muestra informacion sobre el movimiento Solarpunk."""
    titulo("QUE ES EL SOLARPUNK?")
    print()
    print("  El Solarpunk es un movimiento estetico y cultural")
    print("  nacido en Brasil alrededor del 2008.")
    print()
    print("  Su idea central: en lugar de imaginar futuros")
    print("  distopicos, imaginar una utopia donde los problemas")
    print("  de la humanidad han sido resueltos.")
    print()
    print("  Esa utopia sirve de BRUJULA: nos dice hacia donde")
    print("  debemos trabajar.")
    print()
    print("  Temas clave del movimiento:")
    print("    - Energia renovable y tecnologia accesible")
    print("    - Ciudades verdes, comunidades de 15 minutos")
    print("    - Respeto por los ecosistemas")
    print("    - Movilidad sostenible e inclusiva")
    print("    - Agricultura urbana, guerrilla gardening")
    print("    - Colectivismo y acceso universal a espacios")
    print()
    pausar()


# ============================================================
#  INICIO DEL PROGRAMA
# ============================================================

print()
titulo("BIENVENIDO A SOLARPUNK EN LUCHA!")
print()
print("  Un futuro mejor no se espera, se construye.")
pausar()

ejecutando = True

while ejecutando:
    mostrar_menu()
    opcion = input("  Elige una opcion (1-4): ").strip()

    if opcion == "1":
        jugar_barcos()
    elif opcion == "2":
        jugar_solarpunk()
    elif opcion == "3":
        mostrar_que_es_solarpunk()
    elif opcion == "4":
        print()
        print("  El futuro se construye hoy. Hasta pronto!")
        print()
        ejecutando = False
    else:
        print("  Opcion invalida. Escribe 1, 2, 3 o 4.")
        pausar()