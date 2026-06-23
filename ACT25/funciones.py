vehiculos = []

def buscar(patente):
    for i in range(len(vehiculos)):
        if vehiculos[i]["patente"] == patente:
            return i
    return - 1

def agregar(patente, tipo, anio, precio):
    if len(patente) != 6:
        print("Numero de caracteres no valido")
        return
    #validar que no tenga espacios en blanco
    if " " in patente:
        print("No puede tener espacios en blanco")
        return
    #validar que la patente no se repita
    if buscar(patente) >= 0:
        print("No se puede repetir la patente")
        return
    
    if tipo not in ["Sedan", "SUV", "Camioneta"]:
        print("Tipo no valido")
        return
    
    if anio < 2015 or anio > 2026:
        print("Año fuera de rango")
        return
    
    if precio <= 5000000:
        print("Precio debe ser mayor a 5000000")
        return
    

    auto = {
        "patente": patente,
        "tipo": tipo,
        "año": anio,
        "precio": precio
    }
    vehiculos.append(auto)
    print("Vehiculo registrado con exito")

def mostrar(patente):
    posicion = buscar(patente)
    if posicion >=0:
        print(f"Patente encontrada: {vehiculos[posicion]}")
    else:
        print("Patente no encontrada")
        