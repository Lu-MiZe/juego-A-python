


import random 

numero_secreto = random.randint(1,101)
adivinado = False
Cant_de_intentos = 0
Cant_max_de_intentos = 5


print("¡¡BIENVENIDO!!" \
"Iniciemos el juego")

while not adivinado:
    if not Cant_de_intentos < Cant_max_de_intentos:
        print("¡Game over! no pudiste adivinar dentro de las 5 oportunidades")
        break
    
    numero = int(input("¡Recuerda que solo tienes 5 oportunidades! " 
    "¡Ingresa un numero!: "))
    if numero == numero_secreto:
        print("¡Felicidades,adivinaste correctamente!")
        adivinado= True

    elif numero < numero_secreto:
        print("Tibio... ¡el numero correcto es mayor al  ingresado!")
    else :
        print ("¡Frío,frío,esto parece el artico!" \
        "El numero correcto es menor al ingresado")
    Cant_de_intentos += 1            


















