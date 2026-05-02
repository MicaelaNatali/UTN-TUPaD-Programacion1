#
#EJERCICIO 1
#
nombre= input("Ingrese su nombre:")
while nombre == "" or any(char.isdigit() for char in nombre):
    if nombre == "":
        print("Error: El nombre no puede quedar vacío.")
    else:
        print ("Error: El nombre no puede contener números.")
    nombre= input("Por favor, ingrese un nombre válido:")
print(f"Cliente registrado:{nombre}")
#
#
#
cantidad =input("Ingrese la cantidad de productos a comprar:")
while not cantidad.isdigit() or int(cantidad) <=0:
    print ("Error: Debe ingresar un número entero positivo.")
    cantidad= input ("Por favor, ingrese una cantidad válida:")
cantidad=int (cantidad)
print (f"Cantidad aceptada: {cantidad}")
#
#
#
total_sin_descuentos =0
total_con_descuentos =0
for i in range(1, cantidad +1):
    print (f"\n---Producto {i}---")
    precio_str=input(f"Ingrese el precio del producto {i}:")
    while not precio_str.isdigit() or int(precio_str) <=0:
        print ("Error: El precio debe ser un número entero positivo")
        precio_str = input(f"Ingrese el precio del producto {i}:")
    precio = int (precio_str)
    total_sin_descuentos += precio
    descuento_opcion= input("¿Tiene descuento? (S/N):").lower()
    while descuento_opcion not in ['s', 'n']:
        print ("Error: Ingrese solo 'S' para Sí o 'N' para No.")
        descuento_opcion= input("¿Tiene descuento? (S/N):").lower()
    if descuento_opcion == 's':
        precio_final =precio * 0.90
        print (f"Descuento aplicado. Precio final del producto: ${precio_final}")
    else:
        precio_final= precio
        print(f"Sin descuento. Precio: ${precio_final}")
    total_con_descuentos += precio_final
#
#
#
ahorro_total =total_sin_descuentos - total_con_descuentos
promedio_producto = total_con_descuentos / cantidad
print("\n" + "="*40)
print(f"Total sin descuentos:${total_sin_descuentos}")
print(f"Total con descuentos:${total_con_descuentos}")
print(f"Ahorro total: ${ahorro_total}")
print(f"Promedio de producto: ${promedio_producto:.2f}")
print("="*40)
#
#EJERCICIO 2
#
usuario_db = "alumno"
clave_db = "python123"
intentos = 0
login_exitoso = False
#
#
#
while intentos<3:
    print(f"\nIntento{intentos + 1}/3")
    user_ingresado =input("Usuario:")
    pass_ingresado =input("Clave:")
    if user_ingresado == usuario_db and pass_ingresado == clave_db:
        login_exitoso = True
        break 
    else:
        print("Credenciales incorrectas.")
        intentos += 1
if not login_exitoso:
    print("\nCuenta bloqueada.")
else:
    print("\nBienvenido al Campus!")
    opcion = ""
    while opcion !="4":
        print("\n---MENÚ DE ACCIONES---")
        print("1. Ver estado de inscripción")
        print("2. Cambiar clave")
        print("3. Mostrar mensaje motivacional")
        print("4. Salir")
        opcion = input("Elija una opción (1-4):")
        if not opcion.isdigit() or not (1<= int(opcion) <=4):
            print(">>>Error:Debe ingresar un número entre 1 y 4.")
            continue
        if opcion == "1":
            print("\nEstado:Inscripto")
            input("Presione Enter para volver al Menú")
        elif opcion == "2":
            nueva_clave =input("Ingrese nueva clave(min. 6 caracteres):")
            confirmacion = input ("Confirme su nueva clave:")
            if len(nueva_clave)<6:
                print ("Rechazado: La clave debe tener al menos 6 caracteres.")
            elif nueva_clave != confirmacion:
                print("Rechazado: Las claves no coinciden.")
            else:
                clave_db= nueva_clave
                print ("Clave cambiada con éxito.")
                input("Presione Enter para volver al Menú")
        elif opcion =="3":
            print("Mensaje: 'La persistencia es la clave del éxito.'")
        else:
            print("\nHas salido del sistema. ¡Hasta luego!")
#
#EJERCICIO 3
#
lunes =["","","",""]
martes =["","",""]
operador =input("Ingrese su nombre:")
while True:
    print ("\n--Menú de Turnos--")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print ("3. Ver agenda")
    print("4. Ver resumen")
    print ("5. Salir")
    opcion = input("Elija una opción:")
    if opcion == "1":
        dia=input("Elegir día(1=Lunes, 2=Martes):")
        nombre= input("Nombre del paciente:")
        if dia == "1":
            if nombre in lunes:
                 print("Ese nombre ya tiene turno.")
            else:
                 for i in range(len(lunes)):
                      if lunes [i] == "":
                          lunes [i] = nombre
                          print ("Turno asignado en Lunes.")
                          break
                 else:
                      print ("No hay más turnos disponibles.")
        elif dia == "2":
            if nombre in martes:
                print ("Ese nombre ya tiene turno.")
            else:
                for i in range(len(martes)):
                    if martes [i] == "":
                        martes [i] =nombre
                        print ("Turno asignado en Martes.")
                        break
                else:
                    print ("No hay más turnos disponibles.")
        else:
            print ("Dia inválido.")
    elif opcion == "2":
        dia = input ("Elegir día (1=Lunes, 2=Martes):")
        nombre = input ("Nombre del paciente:")
        if dia == "1":
            if nombre in lunes:
                i = lunes.index(nombre)
                lunes[i]=""
                print ("Turno cancelado.")
            else:
                print("No se encontró el turno.")
        elif dia == "2":
            if nombre in martes:
                i = martes.index(nombre)
                martes[i] =""
                print ("Turno cancelado.")
            else:
                print ("No se encontró el turno.")
        else: print ("Dia inválido.")
    elif opcion == "3":
        dia= input("Elegir día (1=Lunes, 2=Martes):")
        if dia == "1":
            print ("\nAgenda Lunes:")
            for i in range (len(lunes)):
                if lunes [i] =="":
                    print (f"Espacio {i+1}: Libre")
            else:
                print (f"Espacio {i+1}:{lunes[i]}")
        else:
            print("Día inválido.")
    elif opcion == "4":
        print ("\nResumen General")
        print ("Lunes:")
        for i in range (len(lunes)):
            estado = lunes [i] if lunes [i] != "" else "Libre"
            print (f"Espacio {i+1}:{estado}")
        print ("\nMartes:")
        for i in range (len(martes)):
            estado =martes[i] if martes [i] != "" else "Libre"
            print (f"Espacio {i +1}: {estado}")
    elif opcion == "5":
        print("Sistema cerrado.¡Hasta luego!")
        break
    else:
        print("Opción inválida.")
#
#EJERCICIO 4
#
energia = 100
tiempo = 12
cerraduras = 0
alarma = False
codigo = ""

racha_forzar = 0  # para la regla anti-spam

# Validar nombre
nombre = input("Ingrese nombre del agente: ")
while not nombre.isalpha():
    nombre = input("Error. Ingrese solo letras: ")

print(f"\nBienvenido agente {nombre}\n")

# Bucle principal
while energia > 0 and tiempo > 0 and cerraduras < 3 and not alarma:

    print("\n--- ESTADO ---")
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras}")
    print(f"Alarma: {alarma}")

    print("\n1. Forzar cerradura")
    print("2. Hacker panel")
    print("3. Descansar")
    print("4. Salir")

    opcion = input("Seleccione opción: ")

    while not opcion.isdigit():
        opcion = input("Error. Ingrese número válido: ")

    opcion = int(opcion)

    # -----------------------
    # OPCIÓN 1: FORZAR
    # -----------------------
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        # regla anti-spam
        if racha_forzar == 3:
            alarma = True
            print("¡Alarma activada por forzar demasiadas veces!")
            continue

        numero = input("Elija número (1 a 3): ")
        while not numero.isdigit():
            numero = input("Ingrese número válido: ")

        numero = int(numero)

        if numero == 3:
            alarma = True
            print("¡Fallaste! Se activó la alarma")
        else:
            if energia < 40:
                print("Energía baja, riesgo de alarma...")
            if not alarma:
                cerraduras += 1
                print("Cerradura abierta")

    # -----------------------
    # OPCIÓN 2: HACKER
    # -----------------------
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0  # corta racha

        print("Hackeando...")
        for i in range(4):
            codigo += "A"
            print(f"Progreso: {codigo}")

        if len(codigo) > 8 and cerraduras < 3:
            cerraduras += 1
            print("¡Hackeo exitoso! Se abrió una cerradura")

    # -----------------------
    # OPCIÓN 3: DESCANSAR
    # -----------------------
    elif opcion == 3:
        energia += 15
        tiempo -= 1
        racha_forzar = 0  # corta racha
        print("Descansando...")

    # -----------------------
    # OPCIÓN 4: SALIR
    # -----------------------
    elif opcion == 4:
        print("¡Hasta luego!")
        break

    else:
        print("Opción inválida")

    # -----------------------
    # BLOQUEO POR ALARMA
    # -----------------------
    if alarma and tiempo <= 3 and cerraduras < 3:
        print("Sistema bloqueado por alarma")
        break

# -----------------------
# RESULTADO FINAL
# -----------------------
if cerraduras == 3:
    print("¡Victoria! Abriste la bóveda")
elif energia <= 0 or tiempo <= 0:
    print("Derrota: te quedaste sin recursos")
elif alarma:
    print("Derrota: alarma activada")

#
#EJERCICIO 5
#
nombre = input("Ingrese el nombre del gladiador: ").strip()

while not nombre.isalpha():
    print("Error: solo letras")
    nombre = input("Ingrese el nombre del gladiador: ").strip()

print(f"\nBienvenido, {nombre}\n")

# -----------------------
# VARIABLES INICIALES
# -----------------------
vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_pesado = 15
danio_enemigo = 12
turno_jugador = True

# -----------------------
# BUCLE PRINCIPAL
# -----------------------
while vida_jugador > 0 and vida_enemigo > 0:

    # -----------------------
    # TURNO JUGADOR
    # -----------------------
    if turno_jugador:

        print("\n--- ESTADO ---")
        print(f"Tu vida: {vida_jugador}")
        print(f"Vida enemigo: {vida_enemigo}")
        print(f"Pociones: {pociones}")

        print("\n1. Ataque pesado")
        print("2. Ráfaga veloz")
        print("3. Curar")

        opcion = input("Elegí opción: ")

        # Validación
        while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
            print("Error. Ingrese 1, 2 o 3")
            opcion = input("Elegí opción: ")

        opcion = int(opcion)

        # -----------------------
        # OPCIÓN 1: ATAQUE PESADO
        # -----------------------
        if opcion == 1:
            if vida_enemigo < 20:
                danio = danio_pesado * 1.5  # float
            else:
                danio = danio_pesado

            vida_enemigo -= danio
            print(f"Atacaste al enemigo por {danio} de daño")

        # -----------------------
        # OPCIÓN 2: RÁFAGA
        # -----------------------
        elif opcion == 2:
            for i in range(3):
                vida_enemigo -= 5
                print("Golpe conectado por 5 de daño")

        # -----------------------
        # OPCIÓN 3: CURAR
        # -----------------------
        elif opcion == 3:
            if pociones > 0:
                vida_jugador += 30
                pociones -= 1
                print("Te curaste 30 de vida")
            else:
                print("No quedan pociones")

        turno_jugador = False  # pasa turno

    # -----------------------
    # TURNO ENEMIGO
    # -----------------------
    else:
        vida_jugador -= danio_enemigo
        print(f"\nEl enemigo te atacó por {danio_enemigo} de daño")

        turno_jugador = True  # vuelve turno

# -----------------------
# RESULTADO FINAL
# -----------------------
print("\n--- FIN DEL COMBATE ---")

if vida_jugador > 0:
    print("Victoria, ganaste el combate")
else:
    print("Derrota, has caído en combate")