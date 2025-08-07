from collections import defaultdict
from arboles2 import *
from regex import *
from AFD import *
from graficadora import visualize_afd
from typing import List, Union
import os

def leerArchivo(file: str) -> Union[List[str], str]:
    try:
        script_dir = os.path.dirname(__file__)  # Directorio del script actual
        file_path = os.path.join(script_dir, file)

        with open(file_path, "r", encoding="utf-8") as f:
            expresiones = f.read().split("\n")

        print(expresiones, type(expresiones))
        return expresiones
    except FileNotFoundError:
        return "El archivo no fue encontrado"
    except IOError:
        return "Error al leer el archivo"
    

def construirAFD(postfix):
    # construir el arbol sintactico para la cadena
    print('procesando la expresion postfix: ' + postfix)
    postfixTokenizado = tokenize_postfix(postfix)

    ArbolSintactico = construirArbolSintactico(postfixTokenizado)

    if ArbolSintactico:
        print("arbol construido correctamente")
        imprimirArbolSintactico(ArbolSintactico, "", True)

    else:
        print("Error al construir el arbol sintactico")
        return None

    # # el followpos es la tablita para saber las posiciones que se tienen que seguir
    followpos = defaultdict(set)
    calcular_followPos(ArbolSintactico, followpos)

    # # construir el AFD
    afd = construir_AFD(ArbolSintactico, followpos)
    
    return afd

#esto era para comparar
# expresion = "bb|*a.b.b*.ab|*.#."
# expresion = "01|2|3|4|5|6|7|8|9|+01|2|3|4|5|6|7|8|9|+?.E\+-|?.01|2|3|4|5|6|7|8|9|+.?.#."
# expresion = "01|2|3|4|5|6|7|8|9|+\\.01|2|3|4|5|6|7|8|9|+?.e\\+-|?.01|2|3|4|5|6|7|8|9|+.?.#."

ex = "(((0|1|2|3|4|5|6|7|8|9))+)(\\.(((0|1|2|3|4|5|6|7|8|9))+))?(E(\\+|-)?(((0|1|2|3|4|5|6|7|8|9))+))?"
# ex = "(a|b)*abb(a|b)*"


# ex = "\\+"
expresion = ShuntingYard(ex)
afd , estados_dict , estado_id_a_conjunto =construirAFD(expresion)

visualize_afd(afd, output_dir="Visual_AFD", file_name=f"AFD.png")


afd.mostrar()
