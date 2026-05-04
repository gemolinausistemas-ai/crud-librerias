datos = []
def crear(nombre):
    datos.append(nombre)
    return f"'{nombre}' ha sido agregado."
def leer():  
    return datos
def actualizar(indice, nuevo_nombre):
    if 0 <= indice < len(datos):
        viejo = datos[indice]
        datos[indice] = nuevo_nombre
        return f"'{viejo}' actualizado a '{nuevo_nombre}'."
    else:
        raise IndexError("Índice fuera de rango.")
def eliminar(indice):
    if 0 <= indice < len(datos):
        eliminado = datos.pop(indice)
        return f"'{eliminado}' ha sido eliminado."
    else:
        raise IndexError("Índice fuera de rango.")