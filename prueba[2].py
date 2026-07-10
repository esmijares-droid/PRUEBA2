mascotas = {}
tratamientos = {}
mascota_tratamiento = {}

def mostrar_menu():
    print("==MENU==")
    print("1 agregar mascota")
    print("2 agregar tratamiento ")
    print("3 registrar costos ")
    print("4 registrar gasto total de la mascota")
    print("5 salir")
    print("=" * 40)


def elegir_opcion():
    seguir = True
    while seguir:
        try:
            opcion = int(input("ingrese opcion: "))
            seguir = False
        except:
            print("Error, DEBE SER VALOR NUMERICO")
    return opcion

def validar_codigo(cod_mascota):
    try:
        cod_mascota = int(cod_mascota)
        return True
    except:
        return False

def agregar_mascota(mascotas):
    cod_mascota = input("ingrese codigo de la mascota: ")
    if validar_codigo(cod_mascota):
        cod_mascota = int(cod_mascota)
        especie = input("ingrese especie de mascota: ")
        nom_mascota = input("ingrese nombre mascota: ")
        edad_mascota = input("ingrese edad mascota: ")
        datos_mascota = {"especie": especie,"nombre": nom_mascota , "edad": edad_mascota}
        mascotas[cod_mascota] = datos_mascota
        return mascotas
    else:
        print("ERROR : debe ser valor numerico ")

# programa principal

opcion = 0
while opcion != 5:
    mostrar_menu()
    opcion = elegir_opcion()
    match opcion:
        case 1:
            mascotas = agregar_mascota(mascotas)
            print(mascotas)        