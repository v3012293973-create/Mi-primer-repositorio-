#ESTO ES UN COMENTARIO DE UNA SOLA LINEA 
"""Esto es un comentario de
varias lineas"""

#inicializando variables
Nombres="nombres del estudiante"
edad=58
estado=True
nota=5.0

#Mostrar el contenido de las variables print()
print(Nombres)
print(edad)
print(estado)
print(nota)

#Que tipo de dato contiene cada variable 
print(type(Nombres))
print(type(edad))
print(type(estado))
print(type(nota))

#vamos a utilizar la funcion input para recoger datos por medio del teclado 
Nombres=input("¿como te llamas?")
edad=input("¿Que edad tienes ?")
estado=input("en que estado te encuentras ")
nota=input("¿cual es tu nota? ")

#para visualizar que guardamos en las variables anteriores
print("hola,",Nombres,"un gusto conocerte ")
print("tu edad es:",edad)
print("tu estado es:",estado)
print("tu nota es:",nota)

