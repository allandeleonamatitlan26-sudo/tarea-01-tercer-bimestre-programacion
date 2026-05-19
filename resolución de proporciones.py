#Menu principal de opciones
print("==============")
print("\n1.Ingreso de datos en tabla libros.")
print("\n2.Muestreo de datos de tabla libros.")
print("\n3.Busqueda de libros.")
print("\n5.Actualizar registros de libros.")
print("\n6.Eliminar registros de libros.")

if ID > 0:
    print("El id es valido para su registro")
    #SQL INJECTION CON LOS DATOS RECIBIDOS
    else:
        print("El id no es valido para su registro")

    prestado = True
    #Seccion busqueda * elementos
    if opcion == 2:
        #SQL INJECTION PARA TOMAR TODOS LOS REGISTROS DE LA DTB
        #SQLSEARCH = ("""SELECT * FROM DTBNAME""")

        #seleccion busqueda por nombres
        if opcion == 3:
        #SQL INJECTION PARA BUSCAR POR NOMBRE
        #titleSearch = input("\nIngresar Titulo: ")

        #sqlsearch = ("""SELECT * FROM DTBNAME WHERE NOMBRE = ?""")
        #sqlsearch([TitleSearch])