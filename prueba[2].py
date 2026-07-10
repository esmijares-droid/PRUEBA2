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


def agregar_tratamiento(tratamientos):
    cod_tratamiento = input("ingrese codigo del tratamiento: ")
    if validar_codigo(cod_tratamiento):
        cod_tratamiento = int(cod_tratamiento)
        nom_tratamiento = input("ingrese nombre del tratamiento")
        dato_tratamiento = {"tratamiento": nom_tratamiento}
        tratamientos[cod_tratamiento] = dato_tratamiento
        return tratamientos
    else:
        print("ERROR: codigo invalido, debe ser entero")


def registrar_costos(mascotas,tratamientos,mascota_tratamiento):
    cod_mascota = input("ingrese codigo de la mascota: ")
    if validar_codigo(cod_mascota):
        cod_mascota = int(cod_mascota)
        mascota_existe = False 
        for codigo_mascota in mascotas.keys():
            if codigo_mascota == cod_mascota:
               mascota_existe = True 
        if mascota_existe:
            cod_tratamiento = input("ingrese codigo del tratamiento: ")
            if validar_codigo(cod_tratamiento):
                cod_tratamiento = int(cod_tratamiento)
                tratamiento_existe = False
                for codigo_tratamiento in tratamientos.keys():
                    if codigo_tratamiento == cod_tratamiento:
                        tratamiento_existe = True
                if tratamiento_existe:
                    costos = []
                    continuar = "s"
                    while continuar == "s":
                        try: 
                          costo = int(input("ingrese costo tratamientos $: "))
                          if 1 <= costo <= 450000:
                              costos.append(costo)
                              continuar = input("desea continuar ? (s/n) ")
                          else:
                              print("ERROR: valor excesivo debe estar en rango 1 - 450000")
                        except:
                            print("ERROR: DEBE SER VALOR NUMERICO ")
                    clave = str(cod_mascota)+"-"+str(cod_tratamiento)
                    mascota_tratamiento[clave] = costos
                else:
                    print("TRATAMIENTO NO REGISTRADO")   
            else:
                print("CODIGO TRATAMIENTO NO EXISTENTE")
        else:
            print("MASCOTA NO RESGISTRADA")           
    else:
        print("CODIGO MASCOTA NO VALIDO")              
    return mascota_tratamiento      


def registrar_gastos(mascotas,mascota_tratamiento):
    cod_mascota = input("ingrese codigo de la mascota: ")
    if validar_codigo(cod_mascota):
        cod_mascota = int(cod_mascota)
        mascota_existe = False 
        for codigo_mascota in mascotas.keys():
            if codigo_mascota == cod_mascota:
               mascota_existe = True 
        if mascota_existe:
            suma_gasto = 0

            for clave in mascota_tratamiento.keys():
                datos = clave.split("-")
                codigo = int(datos[0])

                if codigo == cod_mascota:
                    costos = mascota_tratamiento[clave]

                    for costo in costos:
                        suma_gasto += costo
                else:
                    print("ERROR: NO HAY PRECIOS REGISTRADOS")
        else:
            print("MASCOTA NO RESGISTRADA")                   
    else:
        print("CODIGO MASCOTA NO VALIDO")
    return suma_gasto       


# programa principal

opcion = 0
while opcion != 5:
    mostrar_menu()
    opcion = elegir_opcion()
    match opcion:
        case 1:
            mascotas = agregar_mascota(mascotas)
            print(mascotas)        
        case 2:
            tratamientos = agregar_tratamiento(tratamientos)
            print(tratamientos)
        case 3:
            mascota_tratamiento = registrar_costos(mascotas,tratamientos,mascota_tratamiento)
            print(mascota_tratamiento)     
        case 4: 
            suma_gasto = registrar_gastos(mascotas,mascota_tratamiento)

            if suma_gasto != None:
                print(f"gasto total del tratamiento:", (suma_gasto))
        case 5:
            print("GRACIAS POR USAR EL PROGRAMA VUELVA PRONTO")    