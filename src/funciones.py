def obtener_totales_ronda(ronda):
    return {nombre: sum(puntos.values()) for nombre, puntos in ronda['scores'].items()}

def generar_tabla_posiciones(diccionario_nuevo):
  return sorted(diccionario_nuevo.items(), key=lambda item: item[1], reverse=True)