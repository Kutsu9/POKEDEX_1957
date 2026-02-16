
import requests


URL_BASE = "https://pokeapi.co/api/v2/"


def _explore(obj, level=0):
    """
    Función para explorar un JSON u objeto anidado.
    Imprime la clave/índice, tipo y valor si es simple.
    Explora recursivamente dicts y listas.
    """
    indent = " " * (level * 2)
    
    if isinstance(obj, dict):
        for key, value in obj.items():
            if isinstance(value, (dict, list)):
                print(f"{indent}Clave: {key}, Tipo: {type(value).__name__}")
                _explore(value, level + 1)  # explorar recursivamente
            else:
                print(f"{indent}Clave: {key}, Tipo: {type(value).__name__}, Valor: {value}")
                
    elif isinstance(obj, list):
        for i, value in enumerate(obj):
            if isinstance(value, (dict, list)):
                print(f"{indent}Índice: {i}, Tipo: {type(value).__name__}")
                _explore(value, level + 1)
            else:
                print(f"{indent}Índice: {i}, Tipo: {type(value).__name__}, Valor: {value}")
                
    else:
        # Por si llamás _explore sobre un valor simple directamente
        print(f"{indent}Valor: {obj}, Tipo: {type(obj).__name__}")



def getPokemonInfo(pokemon,body=None,header=None):
    
    body = body or {}
    header = header or {"Content-Type": "application/json"}

    request = requests.get(URL_BASE + "pokemon/" + pokemon,
                      headers = header
                      )
    data = {}
    if request.status_code == 200:
        #print(request.json())
        data = request.json()
        nombre = data['name']
        return nombre
        #print(request.json())
    
    else: 
        error = str(request.status_code)
        print("Error: " + error)
    if error == "404":
        print("Pokemon no encontrado")



