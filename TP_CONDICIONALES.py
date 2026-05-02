#
#EJERCICIO 1
#
edad= int(input("Ingrese su edad:"))
if edad> 18:
    print ("Es mayor de edad.")
#
#EJERCICIO 2
#
nota= float(input("Ingrese su nota:"))
if nota>=6:
    print ("Aprobado")
else:
    print("Desaprobado")
#
#EJERCICIO 3
#
numero= int(input("Ingrese un número:"))
if numero % 2 == 0:
    print ("Ha ingresado un número par")
else:
    print ("Por favor, ingrese un número par")
#
#EJERCICIO 4
#
edad =int(input("Ingrese su edad:"))
if edad>=0 and edad<=12:
    print("Eres un niño.")
elif edad<=12 and edad<18:
    print ("Eres un adolescente.")
elif edad<=18 and edad>30:
    print("Eres un adulto/a joven.")
else:
    print ("Eres un adulto/a.")
#
#EJERCICIO 5
#
contraseña= input ("Ingrese una contraseña:")
if 8<= len(contraseña) <=14:
    print ("Ha ingresado una contraseña correcta.")
else:
    print ("Por favor ingrese una contraseña de entre 8 y 14 caracteres.")
#
#EJERCICIO 6
#
consumo= float(input("Ingrese el consumo mensual en kWh:"))
if consumo <150:
    print("Consumo bajo.")
elif 150 <= consumo <= 300:
    print("Consumo medio.")
else:
    print("Consumo alto.")
if consumo >500:
    print("Considere medidas de ahorro energético.")
#
#EJERCICIO 7
#
texto =input ("Ingrese una palabra o frase:")
if texto [-1].lower() in "aeiou":
    texto = texto + "!"
print (texto)
#
#EJERCICIO 8
#
nombre=input("Ingrese su nombre:")
print("Elija una opción:")
print("1- Nombre en MAYÚSCULAS")
print("2- Nombre en minúsculas")
print("3- Nombre con la primera letra mayúscula")
opcion=int(input("Ingrese la opción(1,2 o 3):"))
if opcion == 1:
    print(nombre.upper())
elif opcion ==2:
    print(nombre.lower())
elif opcion == 3:
    print (nombre.capitalize())
else:
    print ("Opción inválida.")
#
#EJERCICIO 9
#
magnitud=float(input("Ingrese la magnitud del terremoto:"))
if magnitud <3:
    print("Muy leve")
elif magnitud <4:
    print("Leve")
elif magnitud <5:
    print("Moderado")
elif magnitud <6:
    print("Fuerte")
elif magnitud <7:
    print("Muy fuerte")
else:
    print("Extremo")
#
#EJERCICIO 10
#
hemisferio= input("¿En qué hemisferio estás?(norte/sur):").lower()
mes=input("Ingrese el mes:").lower()
dia=int(input("Ingrese el día:"))
#Verano Norte/Invierno Sur
if (mes == "diciembre" and dia >=21) or (mes == "febrero") or (mes == "marzo" and dia <=20):
    if hemisferio == "norte":
        print ("Invierno")
    else:
        print ("Verano")
#Primavera Norte/ Otono Sur
elif (mes == "diciembre" and dia >=21) or (mes == "abril") or (mes == "mayo") or (mes == junio and dia <=20):
    if hemisferio == "norte":
        print ("Primavera")
    else:
        print ("Otoño")
#Verano Norte/ Invierno Sur
elif (mes == "junio" and dia >=21) or (mes =="julio") or (mes =="agosto") or (mes == "septiembre" and dia <=20):
    if hemisferio == "norte":
        print ("Verano")
    else:
        print ("Invierno")
# Otoño Norte / Primavera Sur
else:
    if hemisferio == "norte":
        print ("Otoño")
    else:
        print ("Primavera")
