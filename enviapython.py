# CONSTANTES
TARIFA_LOCAL = 5000
TARIFA_REGIONAL = 8000
TARIFA_NACIONAL = 12000
PORCENTAJE_SEGURO = 0.05
PESO_MAXIMO = 50 
MULTIPLICADOR_EXPRESS = 1.5

ciudades_local = ["medellin", "bello", "itagui", "envigado", "sabaneta", "la estrella", "copacabana", "girardota", "barbosa", "rionegro", "caldas"]

ciudades_regional = ["santa fe de antioquia", "apartado", "turbo", "caucasia", "yarumal", "puerto berrio", "sonson", "amalfi", "jerico", "san pedro de los milagros"]

ciudades_nacionales = ["bogota", "cali", "barranquilla", "cartagena", "bucaramanga", "cucuta", "pereira", "armenia"]

# LISTA DE ENVIOS
envios = []


#FUNCIONES
def calcular_tarifa(peso,ciudad):
  if ciudad in ciudades_local:
    ciudad = ciudad.lower()
    zona = "local"
    tarifa = TARIFA_LOCAL
  elif ciudad in ciudades_regional:
    ciudad = ciudad.lower()
    zona = "regional"
    tarifa = TARIFA_REGIONAL
  elif ciudad in ciudades_nacionales:
    ciudad = ciudad.lower()
    zona = "nacionales"
    tarifa = TARIFA_NACIONAL
  else:
    print("Error: ciudad no valida.")
    return 0, "desconocida"
  
  precio_base = (peso*tarifa)
  return precio_base, zona

def aplicar_seguro(costo):
    respuesta = input("¿Desea aplicar seguro? (si/no): ")
    if respuesta == "si":
        seguro = (costo * PORCENTAJE_SEGURO)
        print(f"seguro aplicado: {seguro}")
    else:
        print("No se le ha aplicado seguro.")
        seguro = 0
    return costo, seguro

def mostrar_envios(envios):
  if len(envios) == 0:
    print("No hay envios registrados.")
    return envios
  for i, envio in enumerate (envios, 1):
    print(f"\n Envio{i}")
    print(f"Remitente: {envio['remitente']}")
    print(f"Destino: {envio['destino']}")
    print(f"Direccion de residencia: {envio['direccion_residencia']}")
    print(f"Peso: {envio['peso']} kg")
    print(f"Costo: {envio['costo']}")
    print(f"Tipo: {envio['tipo']}")
    print(f"Seguro: {envio['seguro']}")
    print(f"Total: {envio['total']}")

def mostrar_resumen(empleado):
  total_envios = len(envios)
  total_peso = 0
  total_dinero = 0
  print("\n======RESUMEN FINAL=====")
  print("empelado", {empleado} )
  


    
  for i, envio in enumerate(envios, 1):
    if envio['empleado'] == empleado:
      total_envios += 1
      total_peso += envio['peso']
      total_dinero += envio['total']
      print(f"\nenvio{i}:{envio['remitente']} = {envio['destino']}")
      print(f"peso:{envio['peso']} kg")
      print(f"zona:{envio['tipo']}")
      print(f"costo: $ {envio['costo']}")
      print(f"total: $ {envio['total']}")

  
      

  print("\n------------------")
  print(f"total envios:{total_envios}")
  print(f"peso total:{total_peso}kg")
  print(f"TOTAL RECAUDADO: ${total_dinero}")
  
def opcionUno():

  print("___registro de envio___")

  nombre_remitente = (input("nombre del remitente:"))
  ciudad_destino = (input("ciudad de destino:")).lower()
  if ciudad_destino not in ciudades_local and ciudad_destino not in ciudades_regional and ciudad_destino not in ciudades_nacionales:
    print("Error: ciudad no valida.")
    return
  direccion_residencia = (input("direccion de residencia:"))
# VALIDADOR DE PESO
  peso = -1
  while peso <= 0 or peso > PESO_MAXIMO:
    peso = float(input("Peso (kg): "))
    if peso <= 0 or peso > PESO_MAXIMO:
      print("Peso inválido (0-50 kg).")

  costo, zona = calcular_tarifa(peso,ciudad_destino)
  
  print(" precio base", costo)
  print("zona decectata:", zona)
  costo = envio_express(costo) 
  print("costo con express:", costo)
  costo, seguro = aplicar_seguro(costo)
  total_envio = costo + seguro
    
  envios.append({
     "remitente": nombre_remitente,
      "destino": ciudad_destino,
      "direccion_residencia": direccion_residencia,
      "tipo": zona,
      "peso": peso,
      "costo": costo,
      "seguro": seguro,
      "total": total_envio,
      "empleado": empleado
    })
  print(f"total a pagar: {total_envio}")
  print("Envio registrado exitosamente.")
def opciondos():
  mostrar_envios(envios)

def opciontres ():
  mostrar_resumen(empleado)
# BONUS--- BUSCAR ENVIO
def buscar_envio(remitente):
  for envio in envios:
    if envio['remitente'] == remitente:
      return envio
    else: 
      print("Envio no encontrado.")
def opcioncuatro():
  remitente = input("Ingrese el nombre del remitente: ")
  envio = buscar_envio(remitente)
  if envio:
    print("Envio encontrado:")
    mostrar_envios([envio])
  else:
    print("Envio no encontrado.")
# BONUS--- ENVIO EXPRESS
def envio_express(costo):
  respuesta = input("desea aplicar envio express (si/no): ").lower()
  if respuesta == "si":
    costo*= MULTIPLICADOR_EXPRESS
    print("Envio express aplicado.")
  else:
    print("Envio regular.")
  return costo
# BONUS---- ESTADISTICAS
def mostrar_estadisticas():
  if len(envios) == 0:
    print("No hay envios registrados.")
    return
  zona_local = 0
  zona_regional = 0
  zona_nacional = 0
  total_envios = len(envios)
  total_peso = 0
  total_dinero = 0
  envio_mas_caro = envios[0]
  for envio in envios:
     total_peso += envio['peso']
     total_dinero += envio['total']
     zona = envio['tipo']
     if zona == "local":
      zona_local += 1
     elif zona == "regional":
      zona_regional += 1
     elif zona == "nacionales":
      zona_nacional += 1
     if envio['total'] > envio_mas_caro['total']:
      envio_mas_caro = envio
  promedio_peso = total_peso / len(envios)
  promedio_dinero = total_dinero / len(envios)
  
  print("\n======ESTADISTICAS=====")
  print(f"total envios:{total_envios}")
  print(f"peso total:{total_peso}kg")
  print(f"TOTAL RECAUDADO: ${total_dinero}")
  print(f"promedio peso por envio: {promedio_peso:.2f}kg")
  print(f"promedio dinero por envio: ${promedio_dinero:.2f}")
  print(f"envio mas caro: {envio_mas_caro['remitente']} = {envio_mas_caro['destino']} por ${envio_mas_caro['total']}")
  print(f"total envios local: {zona_local}")
  print(f"total envios regional: {zona_regional}")
  print(f"total envios nacionales: {zona_nacional}")

#PROGRAMA PRINCIPAL
print("------📦ENVIA PYTHON📦-------")
print("Sistema de Gestion de Envios📦")  
#------BASE DDE DATOS EMPELADOS----------
empelados = {
  "E001": "Valentina Solis",
  "E002": "Wilson Ortiz",
  "E003": "Cesar Cardozo",
  "E004": "Daniel Zapata",
  "E005": "Mateo Castaño"
}
while True:
  codigo = input("Ingrese su codigo de empleado:")
  if codigo in empelados:
    empleado = empelados[codigo]
    print("Atendido por:", empleado)
    break
  else:
    print("codigo de empleado no valido, intente nuevamente")  

opcion = 0

while opcion != 6:
  print("MENU PRINCIPAL")
  print("1. Registrar envio.")
  print("2. Ver envios registrados.")
  print("3. Resumen y cierre.")
  print("4. Buscar envio por remitente.")
  print("5. Mostrar estadisticas.")
  print("6. Salir.")
  opcion = int (input("elige una opcion:"))
    

  if opcion == 1:
    opcionUno()
  elif opcion == 2:
    opciondos()
  elif opcion == 3:
    opciontres()
  elif opcion == 4:
    opcioncuatro()
  elif opcion == 5:
    mostrar_estadisticas()
  elif opcion == 6:
    print("Saliendo del programa.")
  else:
    print("Opcion no valida.")  
print("Gracias por usar el sistema.")