#
# EJERCICIO 1
#
print("hola mundo")
#
# EJERCICIO 2
#
nombre = input ("Ingrese su nombre:")
print(f"Hola {nombre}!")
#
#EJERCICIO 3
#
nombre = input ("Ingrese su nombre:")
apellido= input ("Ingrese su apellido:")
edad= input ("Ingrese su edad:")
pais= input ("Ingrese su pais:")
print (f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {pais}.")
#
# EJERCICIO 4
#
import math
radio = float(input("Ingrese el radio del círculo:"))
area = math.pi * radio **2
perimetro = 2* math.pi * radio
print(f"El área del círculo es:{area}.")
print(f"El perímetro del círculo es:{perimetro}")
#
#EJERCICIO 5
#
segundos= float(input("Ingrese la cantidad de segundos:"))
horas = segundos/ 3600
print (f"{segundos} segundos equivalen a {horas} horas.")
#
#EJERCICIO 6
#
numero= int(input("Ingrese un número:"))
for i in range (1,11):
    resultado = numero * i
    print (f"{numero} x {i}= {resultado}")
#
#EJERCICIO 7
#
num1= int(input("Ingrese el primer número (distinto de 0):"))
num2= int(input("Ingrese el segundo número (distinto de 0)"))
suma= num1 + num2
resta= num1 - num2
multiplicación= num1 * num2
division = num1 / num2
print(f"Suma: {suma}")
print(f"Resta:{resta}")
print(f"Multiplicación:{multiplicación}")
print(f"División:{division}")
#
#EJERCICIO 8
#
peso= float(input("Ingrese su peso en kg:"))
altura= float(input("Ingrese su altura en metros:"))
imc = peso / (altura **2)
print (f"Su índice de masa corporal es: {imc:.2f}")
#
#EJERCICIO 9
#
celsius = float(input("Ingrese la temperatura en grados Celsius:"))
fahrenheit = (celsius * 9/5) + 32
print (f"{celsius}°C equivalen a {fahrenheit:.2}°F")
#
#EJERCICIO 10
#
num1 = float (input("Ingrese el primer número:"))
num2 = float (input("Ingrese el segundo número:"))
num3 = float (input("Ingrese el tercer número:"))
promedio = (num1 + num2 + num3) / 3
print(f"El promedio es: {promedio:.2f}")
