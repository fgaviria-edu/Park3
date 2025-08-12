#lista vacia
parqueadero = []
# Capacidad
capacidad_carros = 5
capacidad_motos = 3
from datetime import datetime
# menu
def mostrar_menu():
    print("\n--- Parqueadero ---")
    print("1. Ingreso vehículo")
    print("2. Salida vehículo")
    print("3. listado vehículos en el parqueadero")
    print("4. Salir"
          "")

def ingreso_vehiculo():
    if len([v for v in parqueadero if v["tipo"] == "carro"]) >= capacidad_carros:
        print("No hay cupo para carros.")
        return
    if len([v for v in parqueadero if v["tipo"] == "moto"]) >= capacidad_motos:
        print("No hay cupo para motos.")
        return
    placa = input("Ingrese la placa del vehiculo entrante: ")
    if any(v["placa"] == placa for v in parqueadero):
        print("El vehículo ya está en el parqueadero.")
        return
    tipo = input("Tipo de vehículo (carro/moto): ").lower()
    if tipo not in ("carro", "moto"):
        print("Ingrese un tipo válido.")
        return
    hora_ingreso = datetime.now()
    vehiculo = {"placa": placa, "tipo": tipo , "hora_ingreso": hora_ingreso}
    parqueadero.append(vehiculo)
    print("Vehículo ingreso correctamente.")

def retiro_vehiculo():
    placa = input("Ingrese la placa del vehículo saliente: ")
    if not any(v["placa"] == placa for v in parqueadero):
        print("Vehículo no encontrado.")
        return
    for i, vehiculo in enumerate(parqueadero):
        if vehiculo["placa"] == placa:
            hora_salida = datetime.now()
            tiempo_estacionado = hora_salida - hora_ingreso ["hora_ingreso"]
            if vehiculo["tipo"] == "carro":
                tarifa = 5000
            or vehiculo = "moto":
                tarifa = 1000
            else:
                print("Tipo de vehículo no válido.")
                return
            print(f"Tiempo estacionado: {tiempo_estacionado}, Tarifa a pagar: {tarifa} pesos.")
            parqueadero.pop(i)
            print("Vehículo salio correctamente.")
            return
    print("Vehículo no encontrado.")

def listar_vehiculos():
    if not parqueadero:
        print("No hay vehículos en el parqueadero.")
        return
    print("\nVehículos en el parqueadero:")
    for v in parqueadero:
        print(f"Placa: {v['placa']}, Tipo: {v['tipo']} , Hora Ingreso: {v['hora_ingreso']}")

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        ingreso_vehiculo()
    elif opcion == "2":
        retiro_vehiculo()
    elif opcion == "3":
        listar_vehiculos()
    elif opcion == "4":
        print("Saliendo del sistema.")
        break
    else:
        print("Opción no válida.")