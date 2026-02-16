import requests

from utils import getPokemonInfo



URL_BASE = "https://pokeapi.co/api/v2/"

run = True
while run:
    print("Bienvenido a la Pokedex")
    print("1 - Busqueda Pokemon" + "\n" + "0 - Salir del programa")
    input1 = int(input("Ingrese una opcion: "))
    if input1 == 1:
        print("Para obtener informacion de un pokemon, ingrese su nombre o ID")
        inputQueryPokemon = input("¿En que pokemon estas pensando? ")
        infoPokemon = getPokemonInfo(inputQueryPokemon)
        print(infoPokemon)
    elif input1 == 0:
        run = False


