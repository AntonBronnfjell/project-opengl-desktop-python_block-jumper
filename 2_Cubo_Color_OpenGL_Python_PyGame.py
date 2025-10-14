#https://pythonprogramming.net/opengl-rotating-cube-example-pyopengl-tutorial/

import pygame
from pygame.locals import *

from OpenGL.GL import *
from OpenGL.GLU import *

# Se definen los vertices del cubo en x, y y z
vertices = (
    (1, -1, -1),
    (1, 1, -1),
    (-1, 1, -1),
    (-1, -1, -1),
    (0.5, -0.5, 0.5),
    (0.5, -0.5, 0.5),
    (0.5, -0.5, 0.5),
    (0.5, -0.5, 0.5)
    )


# Se unen los Vertices con las lineas. Cada tupla contiene dos numeros y esos
# numeor corresponden a un vertice y la linea se dibujara entre esas dos
# vertices. Se inicia con 0 pues asi es como lo maneja phthon y la mayoria de
#los lenguajes de programacions. El 0 corresponde a el primer vertice y asi
# sucesivamente

Lineas = (
    (0,1),
    (0,3),
    (0,4),
    (2,1),
    (2,3),
    (2,7),
    (6,3),
    (6,4),
    (6,7),
    (5,1),
    (5,4),
    (5,7)
    )

# Se definen las superficies del cubo. Debe haber superficis para poder
# darles color

surfaces = (
    (0,1,2,3),
    (3,2,7,6),
    (6,7,5,4),
    (4,5,1,0),
    (1,5,7,2),
    (4,0,3,6)
    )

# Se definen los colores del cubo

colors = (
    (0,0,0),
    (0,1,1),
    (0,0,1),
    (0,1,1),
    (1,1,1),
    (0,0,0),
    (1,0,1),
    (0,1,0),
    (0,0,1),
    (1,0,0),
    (1,1,1),
    (0,0,0),
    )

# Se dibuja el Cubo

def Cubo():

    # esta linea le avisa a openGL que se le pedira dibujar "algo",
    # en este caso el "algo" son superficies
    glBegin(GL_QUADS)
    for surface in surfaces:
        x = 0
        for vertex in surface:
            x+=1
            glColor3fv(colors[x])
            glVertex3fv(vertices[vertex])
    glEnd()

    # esta linea le avisa a openGL que se le pedira dibujar "algo",
    # en este caso el "algo" son lineas
    glBegin(GL_LINES)

    # Aqui se le envia cada una de las lineas una por una
    for linea in Lineas:
        # Aqui se envia los vertices en los que dibujara las lineas
        for vertex in linea:
            glVertex3fv(vertices[vertex])
# Y aqui se le avisa a OpenGL que ya no recibira mas ordenes o comandos
# siempre que usemos OpenGl dentro de python debemos tener un
# glBegin que indica el inicio del codigo para OpenGL y
# glEnd para indicar el fin de los comandos a OpenGL
    glEnd()


def main():
    #Se inicializa pygame para mostrar el cubo que se dibujo en openGL
    pygame.init()
    display = (800,600)
    pygame.display.set_mode(display, DOUBLEBUF|OPENGL)

    # El primer valor son los grados usados para la perspectiva (fov, field of view)
    # el segundo valor es el aspecto (aspect ratio), que es el ancho de la ventana
    # dividido por el alto de la ventana
    # los siguientes dos valores son el znear y el zfar
    # que son los planos lejos y cerca (clipping planes)

    gluPerspective(45, (display[0]/display[1]), 0.1, 50.0)

# Mueve el cubo en el eje de las Z
# Esto lo hace Multimplicando la matriz actual por la matriz de traslacion
    glTranslatef(0.0,0.0, -5)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
# Rota el cubo, lo hace multiplicando la matriz actual por la matriz de rotac0ion
        glRotatef(1, 3, 1, 1)
# Le pide a OpenGL limpiar todos los parametros usados
        glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)

# Despues de limpiar el area de dibujo, se llama a la funcon cubo nuevamente
        Cubo()

    # Esta instruccion actualiza nuestra pantalla
        pygame.display.flip()

# Causa una espera en el programa antes de continuar
        pygame.time.wait(10)


main()
