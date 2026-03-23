#Cadena --> Secuencia de caracteres

nombre = input("Ingresa tu nombre: ")
apellidos = input("Ingresa tus apellidos: ")

print(f"Hola {nombre} {apellidos}, mucho gusto!")

lugar = input("Ingresa el lugar de origen: ")
tiempo = int(input("Cuantos anios haz vivido ahi"))

#concatenacion
descripcion = "No conozco" + lugar + " seria bonito visitarlo por que haz vivido: " + str(tiempo) + " anios "
texto2 = f"No conozco {lugar} seria bonito visitarlo por que haz vivido {tiempo} anios "

print("Nombre: ", nombre)
print("Apellido: ", apellidos)
print(descripcion)

print(nombre[0])
print(nombre[1])
print(nombre[2])

tamanio =  len(nombre)
print("Tamanio del nombre: ", tamanio)
print(nombre[tamanio-1]) #nombre[len(nombre)-1]
print(nombre[0:3]) # primeros 3 caracteres
# nombre[:3]
print(nombre[3:len(nombre)]) # a partir de 4to caracter
# nombre [3:]
print(nombre[2:5])

#for (int i = 0; i < lugar.lenght(); i++)
for i in range(0, len(nombre)):
    print(nombre[i], end="")

    for i in nombre:
        print(i, end="-")

print()

for i in range(len(nombre)-1, -1, -1):
    print (nombre[i], end=",")
