
# PROBLEMA 1: CLASIFICADOR DE COMPROMISO DE SESIONES

# ---------- 1. DATOS INICIALES ----------
# Cada fila es una sesión: [ID Cliente, Duración (seg), Clics]
sesiones = [
    [101, 250, 12],
    [102,  45,  2],
    [103, 200,  5],
    [104,  90, 10],
    [105, 300, 15],
]

# ---------- 2. MÓDULO (FUNCIÓN) ----------
def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Bajo' o 'Medio' según las reglas de negocio."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# ---------- 3. SALIDA (INFORME) ----------
def mostrar_informe(matriz):
    print("=" * 50)
    print(f"{'ID CLIENTE':<12}{'DURACIÓN (s)':<15}{'CLICS':<8}{'COMPROMISO':<12}")
    print("=" * 50)
    for fila in matriz:
        id_cliente = fila[0]
        duracion   = fila[1]
        clics      = fila[2]
        nivel      = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{duracion:<15}{clics:<8}{nivel:<12}")
    print("=" * 50)

# ---------- 4. EJECUCIÓN ----------
mostrar_informe(sesiones)