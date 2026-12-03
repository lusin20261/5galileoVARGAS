print("=========================")
print("   MI CALCULADORA PRO   ")
print("=========================")

while true:
    print("")
    print("¿Que operacion deseas realizar papu?")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Radicacion")
    print("-----------------------------------------")

    opcion = input("elige una opción: ")

    if opcion == "1":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la suma:", num1 + num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2)
        print("el resultado de la resta:", num1-num2)
    elif opcion == "3":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2)
        