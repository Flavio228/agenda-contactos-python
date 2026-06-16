
contactos = []
opcion = 0

while opcion != 6:

    print ("1. Añadir contacto.")
    print ("2. Buscar contacto.")
    print ("3. Mostrar lista de contactos.")
    print ("4. Eliminar contacto.")
    print ("5. Modificar contacto.")
    print ("6. Salir.")


    try:   
        opcion = int(input("Marca una opción: "))
    except ValueError:
        print("Debes introducir un número. ")        

    if opcion == 1:
        nombre = input ("Introduce el nombre del contacto: ")
        telefono = input("número de contacto: ")
        direccion = input("Guarda su dirección: ")
        nuevo_contacto = {
            "nombre": nombre,
            "telefono": telefono,
            "direccion": direccion
        }
    

        contactos.append(nuevo_contacto)
        print("Contacto añadido correctamente.")
        
    elif opcion == 2:
        localizado = False
        busqueda = input("Buscar: ")
        for contacto in contactos:
            if contacto ["nombre"].lower() == busqueda.lower():
                localizado = True
                print(f"Nombre: {contacto['nombre']}")
                print(f"Teléfono: {contacto['telefono']}")
                print(f"Dirección: {contacto['direccion']}")
                break
        if localizado == False:
            print("El contacto no existe.")

    elif opcion == 3:
        if len(contactos) == 0:
            print("La lista está vacía.")
        else:    
            for contacto in contactos:
                print(f"Nombre: {contacto['nombre']}")
                print(f"Teléfono: {contacto['telefono']}")
                print(f"Dirección: {contacto['direccion']}")
                print("-------------------------")
                    
 
    elif opcion == 4:
        localizado = False
        borrar = input("¿Qué contacto quieres eliminar? ")
        for contacto in contactos:
            if contacto ["nombre"].lower() == borrar.lower():
                contactos.remove(contacto)
                localizado = True
                print("Contacto eliminado.")
                break
        if localizado == False:
            print("No existe este contacto") 

    elif opcion == 5:
        localizado = False
        busqueda = input("Buscar contacto: ")
        for contacto in contactos:
            if contacto ["nombre"].lower() == busqueda.lower():
                localizado = True
                
                modificar = input("Qué dato quieres modificar: nombre, teléfono o dirección. ").lower()
                if modificar == "nombre":
                    nuevo_nombre = input("Introduce el nuevo nombre del contacto: ")
                    contacto ["nombre"] = nuevo_nombre
                    print ("Nombre modificado")
                    
                elif modificar == "telefono":
                    nuevo_telefono = input("Introduce el nuevo número del contacto: ")
                    contacto ["Telefono"] = nuevo_telefono
                    print ("telefono modificado")
                    
                elif modificar == "direccion":
                    nueva_direccion = input("Introduce la nueva dirección del contacto: ")
                    contacto ["Direccion"] = nueva_direccion
                    print ("dirección modificada") 
                
                else:
                    print("Campo no válido. ")

                break    

        if localizado == False:
            print("El contacto no existe")

    else:
        print("Opción no válida.")
                
print("Saliendo de la agenda...")                          

