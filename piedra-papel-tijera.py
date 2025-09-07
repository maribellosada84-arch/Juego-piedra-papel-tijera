
nombre1 = input ("Como se llama el jugador 1?")
nombre2 = input ("Como se llama el jugador 2?")

jugador1 = input (" Hola jugador 1, Que eliges? Piedra, papel o tijera?")
jugador2 = input (" Hola jugador 2, Que eliges? Piedra, papel o tijera?")

condicion1 = jugador1 == "piedra" and jugador2 == "tijera"
condicion2 = jugador1 == " papel" and jugador2 == "piedra"
condicion3 = jugador1 == "tijera" and jugador2 == " papel"

if jugador1 == jugador2:
    print ("empate")
elif condicion1 or condicion2 or condicion3:
    print ("gano: ", nombre1)
else:
    print ("gano: ", nombre2)
