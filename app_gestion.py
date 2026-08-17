import time

ROJO = '\033[31m'
VERDE = '\033[32m'
AMARILLO = '\033[33m'
AZUL = '\033[34m'
MORADO = '\033[35m'
 
def Saludar_usuario(nombre):
     print(f"{AMARILLO}...Bienvenido, ¡¡{nombre}!! al programa de gestión de Finanzas...") 
     time.sleep(2)

def calcular_precio_final(precio_original, porcentaje_descuento):
    precio_con_descuento = precio_original * (1 - porcentaje_descuento / 100)
    return precio_con_descuento

def convertir_a_dolares(pesos, tipo_cambio): 
     resultado = pesos / tipo_cambio
     return round(resultado, 2)


def menu_principal():
    nombre = input(f"{MORADO}Ingrese su nombre: {AMARILLO}")
    Saludar_usuario(nombre)  


    while True:
          print(f"{VERDE} ...MENÚ PRINCIPAL...")
          time.sleep(1.5)
          print(f"{AZUL}1. Calcular precio final con descuento.")
          time.sleep(2)
          print(f"{MORADO}2. Convertir pesos a dólares.")
          time.sleep(2)
          print(f"{ROJO}3. Salir del programa.")
          time.sleep(2)
          opcion = input(f"{AMARILLO}Selecciona una opción (1-3): {AZUL}")

          if opcion == "1":
             precio_original = float(input(f"{MORADO} INGRESA EL PRECIO ORIGINAL: {AMARILLO}"))
             porcentaje_descuento = float(input(f"{AZUL} INGRESA EL PORCENTAJE DE DESCUENTO: {AMARILLO}"))
             precio_final = calcular_precio_final(precio_original, porcentaje_descuento)
             print(f"{MORADO}El precio final con descuento es: {VERDE}{precio_final:.2f}")

          elif opcion == "2":
             pesos = float(input(f"{AZUL} INGRESA LA CANTIDAD DE PESOS QUE DESEAS CONVERTIR A DÓLARES: {VERDE}"))
             tipo_cambio = float(input(f"{MORADO} INGRESA EL TIPO DE CAMBIO ACTUAL (PESOS POR DÓLAR): {AMARILLO}"))
             dolares = convertir_a_dolares(pesos, tipo_cambio)
             print(f"{AZUL}La cantidad en dólares es: {VERDE}{dolares:.2f}")

          elif opcion == "3":
             print(f"{VERDE}Saliendo del programa...{AMARILLO}..¡¡NOS VEMOS PRONTO!!..¡¡TEN LINDO DIA!!.")
             break
          else:
           print(f"{ROJO}OPCIÓN INCORRECTA. Por favor, selecciona una opción correcta (1-3). ")
           time.sleep(2)

menu_principal()           