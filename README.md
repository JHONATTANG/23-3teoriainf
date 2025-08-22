

# TALLER CODIFICACIÓN HUFFMAN


Michael Coy - 20232373015
Jhonattan González - 20232373034
Leider Cordero - 20232373013

Facultad tecnológica - Ingeniería en Telecomunicaciones

Bogotá D.C., Colombia


Este es el codigo automatizado de python para realizar la codificación de Huffman, se encuentra disponible el archivo 
requirements.txt para poder instalar las librerias necesarias para ejecutar Pagina.py


Los siguientes son los resultados de matrices arregladas:

mensaje
    
    teletecno


### Matriz de arreglo de las probabilidades asignadas a cada simbolo

[
    [[0, 'e', '', 0.33333, 0], [1, 't', '', 0.22222, 0], [2, 'l', '', 0.11111, 0], [3, 'c', '', 0.11111, 0], [4, 'n', '', 0.11111, 0], [5, 'o', '', 0.11111, 0]], 
    [[0, 'e', '', 0.33333, 0], [6, '', '', 0.22222, 4], [1, 't', '', 0.22222, 0], [2, 'l', '', 0.11111, 0], [3, 'c', '', 0.11111, 0]], 
    [[0, 'e', '', 0.33333, 0], [7, '', '', 0.22222, 2], [6, '', '', 0.22222, 4], [1, 't', '', 0.22222, 0]], 
    [[8, '', '', 0.44444, 6], [0, 'e', '', 0.33333, 0], [7, '', '', 0.22222, 2]], 
    [[9, '', '', 0.55555, 0], [8, '', '', 0.44444, 6]]]


## Matriz de arreglo de los codigos asignados a cada simbolo

[
    [[0, 'e', '00', 0.33333, 0], [1, 't', '11', 0.22222, 0], [2, 'l', '010', 0.11111, 0], [3, 'c', '011', 0.11111, 0], [4, 'n', '100', 0.11111, 0], [5, 'o', '101', 0.11111, 0]], 
    [[0, 'e', '00', 0.33333, 0], [6, '', '10', 0.22222, 4], [1, 't', '11', 0.22222, 0], [2, 'l', '010', 0.11111, 0], [3, 'c', '011', 0.11111, 0]], 
    [[0, 'e', '00', 0.33333, 0], [7, '', '01', 0.22222, 2], [6, '', '10', 0.22222, 4], [1, 't', '11', 0.22222, 0]], 
    [[8, '', '1', 0.44444, 6], [0, 'e', '00', 0.33333, 0], [7, '', '01', 0.22222, 2]], 
    [[9, '', '0', 0.55555, 0], [8, '', '1', 0.44444, 6]]]

## Matriz de datos organizados con mensaje, probabilidad, codigo, longitud y entropia

[
    ['e', 0.33333, '00', 0.66666, 0.52832], 
    ['t', 0.22222, '11', 0.44444, 0.4822], 
    ['l', 0.11111, '010', 0.33333, 0.35221], 
    ['c', 0.11111, '011', 0.33333, 0.35221], 
    ['n', 0.11111, '100', 0.33333, 0.35221], 
    ['o', 0.11111, '101', 0.33333, 0.35221]]