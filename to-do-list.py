#Proyecto: Lista de Tareas. Lenguaje: python. Autora: Sol Paleo. Fecha de publicación: 02 de febrero del 2026. Comentarios: proyecto 
#destinado a principiantes que quieran practicar estructuras de datos (listas), bucles (while, for), condicionales (if, elif, else),
#manejo de errores (try, except) y entrada/salida de datos básica (print, input). Version:1.0

print("Lista de Tareas:")
#creamos una LISTA vacía llamada TAREAS donde se almacenarán los datos ingresados por el usuario. 
tareas = []

#creamos un menú principal con opciones para el usuario (no quiero que el menú se repita constantemente, así que lo saqué del bucle).
print("MENÚ:")
print("1. agregar tarea")
print("2. ver tareas")
print("3. marcar tareas como completadas")
print("4. eliminar tarea")
print("5. salir")

#creamos un BUCLE que repitirá las opciones que puede elegir el usuario.
while True: #Mientras se cumpla que...
    #creamos una variable llamada OPCION
    opcion = input("escribe una opción (1, 2, 3, 4 o 5): ")
    
    if opcion == "1": #CONDICIONAL. si la opción ingresada es 1...
        #creamos una variable llamada TAREA
        tarea = input("nueva tarea:")
        #usamos append para que el dato ingresado a TAREA (VARIABLE) se agregue a TAREAS (LISTA). 
        tareas.append(tarea) 
    #ante la posibilidad de que el usuario ingrese un valor de opción inválido,
    #este caso está cubierto por el último ELSE de la línea de los if y elif principales.
    elif opcion == "2": #CONDICIONAL. o si la opción ingresada es 2..
        #si la lista está vacía, indicamos al usuario que no ha agregado tareas aún. Con esto evitamos que el sistema se rompa,
        #pues no tendría nada que mostrar si el usuario aún no ha agregado una tarea.
        if not tareas: #si no hay tareas... : si la lista está vacía...
            print("no has agregado tareas a tu lista aún.")
        else: #CONDICIONAL. De lo contrario... : si la lista NO está vacía...
            print ("tus tareas:")
            #mostramos la lista de tareas enumerada: usamos "for... in..." para recorrer los DATOS de la LISTA (TAREAS), 
            # "for i" quiere decir "para cada indice i" (o sea, i representa el número de posición de cada tarea de la LISTA),
            #y "enumerate" para que las tareas se muestren con números; como queremos que comience por uno, ponemos start y el nro 1.
            for i, tarea in enumerate(tareas, start=1):
                print(f"{i}. {tarea}")
    #ante la posibilidad de que el usuario ingrese un valor de opción inválido,
    #este caso está cubierto por el último ELSE de la línea de los if y elif principales.
    elif opcion == "3": #CONDICIÓN. o si la opción ingresada es 3...
        #si la lista está vacía, indicamos al usuario que no ha agregado tareas aún. Con esto evitamos que el sistema se rompa
        if not tareas:
            print("no has agregado tareas a tu lista aún.")
          #quiero que el usuario pueda marcar como completada la tarea ya realizada.
          #vamos a hacer que se vuelvan a enumerar las tareas, pero aquellas ya marcadas como realizadas se verán con un ✅ a su costado.   
        else:
            print("Tus tareas:")
            for i, tarea in enumerate(tareas, start=1):
                print(f"{i}. {tarea}")
            #generamos una variable de nombre NUM, para que el usuario ingrese el número de la tarea que ya completó.
            try:
                num = int(input("escribe el número de la tarea ya completada: ")) 
                #validamos que el número ingresado por el usuario esté dentro del rango de la lista de tareas: 
                #num representa la opción ingresada por el usuario. 
                #la función len(lista) indica la cantidad de elementos de la LISTA.
                #estamos estableciendo que num debe ser mayor o igual a 1 y menor o igual a la cantidad de elementos de la LISTA. 
                #hemos establecido una DESIGUALDAD/CONDICIÓN LÓGICA:
                if 1 <= num <= len(tareas):
                #a pesar de que en un principio indiqué que la LISTA llamada TAREAS comienza desde el 1, 
                #python siempre comienza a contar las listas desde el 0, por eso le restamos 1 a el número que ponga el usuario. 
                #usamos el operador += para agregar ✅ a la tarea que el usuario ya completó.
                    tareas[num-1] += "✅"
                #en caso de que se intente ingresar una opción inválida: ELSE (ej: un nro que no corresponde)   
                else:
                    print("número de tarea inválido.")
            #en caso de que se intente ingresar un valor no numérico: EXCEPT (ej:letras, palabras, simbolos,etc)       
            except ValueError: 
                print("La opción ingresada no es válida. Intentalo denuevo.")  
    elif opcion == "4": #CONDICIONAL. o si la opción ingresada es 4...
        #si la lista está vacía, indicamos al usuario que no ha agregado tareas aún. Con esto evitamos que el sistema se rompa.
        if not tareas:
            print("no has agregado tareas a tu lista aún.")
        #le mostramos al usuario su lista de tareas enumeradas para que elija cuál eliminar.
        else:
            print("Tus tareas:")
            for i, tarea in enumerate(tareas,start=1):
                print(f"{i}. {tarea}")
            #generamos una variable de nombre NUMS para que usuario ingrese el número de la tarea a eliminar.
            try:
                nums=int(input("escribe el nro de la tarea que deseas eliminar: "))
                #validamos que el número ingresado por el usuario esté dentro del rango de la lista de tareas: 
                #nums representa la opción ingresada por el usuario. 
                #la función len(lista) indica la cantidad de elementos de la LISTA.
                #estamos estableciendo que nums debe ser mayor o igual a 1 y menor o igual a la cantidad de elementos de la LISTA. 
                #hemos establecido una DESIGUALDAD/ CONDICIÓN LÓGICA:
                if 1 <= nums <= len(tareas):
                    #usamos la LISTA, la funcion POP y la variable NUMS para eliminar la tarea que el usuario ya no quiere en su lista. 
                    #Restamos 1 a NUMS porque python empieza a contar las listas desde el cero, pero nuestra lista comienza desde el uno.
                    tareas.pop(nums-1)
                    #le indicamos al usuario que su tarea ha sido eliminada.
                    print("La tarea ha sido eliminada de tu lista. Puedes confirmarlo con la opción dos del menú.")
                #en caso de que se intente ingresar una opción inválida: ELSE (ej: un nro que no corresponde)    
                else:
                    print("número de tarea inválido.")
            #en caso de que se intente ingresar un valor no numérico: EXCEPT (ej:letras, palabras, simbolos,etc)
            except ValueError: 
                print("La opción ingresada no es válida. Intentalo denuevo.")
    elif opcion == "5":
        #le confirmamos al usuario que está saliendo del sistema.
        print("saliendo...")
        #rompemos el bucle para salir del sistema.
        break
    #si el usuario ingresa una opción inválida, o sea, una opción que no sea de las que está en el menú, le indicamos que intente denuevo. 
    #Con esto evitamos que el sistema se rompa, pues sólo sabe qué hacer para las opciones del menú. 
    else:
        print("Opción inválida. Intentalo denuevo.")

