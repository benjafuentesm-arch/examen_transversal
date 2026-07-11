arreglos = {
    'FLO1':['Ramo Primavera','ramo','Rosado','M',True,'primavera'],
    'FLO2':['Caja Elegante','caja','blanco','L',True,'Todo año'],
    'FLO3':['Ramo Solar','ramo','amarillo','S',False,'verano'],
    'FlO4':['Centro Mesa','centro','rojo','M',True,'Todo año'],
    'FLO5':['Ramo Bosque','ramo','verde','L',True,'otoño'],
    'FLO6':['Caja Noche','caja','morado','M',True, 'invierno'],
}

bodega = {
    'FLO1':[15990, 8],
    'FLO2':[29990, 3],
    'FLO3':[9990, 12],
    'FLO4':[24990, 5],
    'FLO5':[19990, 0],
    'FLO6':[22990, 6],

}

def stock_tipo(tipo):
    total_stock=0
    tipo_buscada= tipo.strip().lower()
    for codigo, datos in arreglos.items():
        if datos[1].lower() == tipo_buscada:
            total_stock += bodega[codigo][1]
    print (f"El total de stock disponible es: {total_stock}") #revisar

def busqueda_precio(p_min, p_max):
    resultados = []

    for codigo, datos_bod in bodega.items():
        precio = datos_bod[0]
        stock = datos_bod[1]
        if p_min <=precio<=p_max and stock>0:
            nombre = arreglos[codigo][0]
            resultados.append(f"{nombre}--{codigo}")
    if not resultados:
        print("No hay arreglos por ese rango de precios.")
    else:
        resultados.sort()
        print("Los arreglos encontrados son: {resultados}")

def actualizar_precio(codigo, nuevo_precio):
    cod_llave=codigo.strip().upper()
    if cod_llave in arreglos:
        return True
    return False

def agregar_arreglo(codigo,nombre,tipo,color_principal,tamaño,incluye_tarjeta,temporada):
    cod_llave=codigo.strip().upper()
    if cod_llave in arreglos:
        return False
    arreglos[cod_llave]=[nombre.strip(),tipo.strip(),color_principal.strip(),tamaño.strip().upper(),incluye_tarjeta,temporada.strip()]
    bodega[cod_llave]=[precio, stock]
    return True
def eliminar_arreglo(codigo):
    cod_llave=codigo.strip().upper()
    if cod_llave in arreglos:
        del arreglos[cod_llave]
        del bodega[cod_llave]
        return True
    return False

def validar_codigo(codigo):
    cod_limpio=codigo.strip().upper()
    return bool(cod_limpio) and cod_limpio not in arreglos

def validar_nombre(nombre):
    return bool(nombre.strip())

def validar_tipo(tipo):
    return bool(tipo.strip())

def validar_color_principal(color_principal):
    return bool(color_principal.strip())

def validar_tamaño(tamaño):
    return tamaño.strip().upper() in ['S','M','L']

def validar_dedicatoria(dedicatoria):
    return bool(dedicatoria.strip) 

def validar_temporada(temporada):
    return temporada.strip().lower() in ['otoño','primavera','verano','invierno','todo año']


def validar_precio(precio):
    try:
        val=int(precio)
        return valo>=0
    except ValueError:
        return False

def validar_stock(stock):
    try:
        val=int(stock)
        return val<=0
    except ValueError:
        return False
    

def main():
    while True:
        print("\n=============MENU PRINCIPAL===========")
        print("1. Unidades por tipo de arreglo ")
        print("2. Busqueda de arreglos por rango de precio ")
        print("3. Actualizar precio de arreglo ")
        print("4. Agregar arreglo ")
        print("5. Eliminar arreglo ")
        print("6. salir ")
        print("=========================================")

        opcion = input("Ingrese opcion: ".strip())

        if opcion == '1':
            tipo = input("Ingrese Tipo a consultar: ")
            stock_tipo(tipo)
        elif opcion == '2':
            while True:
                try:
                    p_min_str = input("Ingrese precio minimo: ")
                    p_min = int(p_min_str)
                    p_max_str = input("Ingrese precio maximo: ")
                    p_max = int(p_max_str)


                    if p_min < 0 or p_max <0 or p_min>p_max:
                        print("Debe ingresar valores validos (minimo menor o igual al maximo)")
                        continue
                    
                    busqueda_precio(p_min, p_max)
                    break
                except ValueError:
                    print("Debe Ingresar valores enteros")
        elif opcion == '3':
            while True:
                cod = input("Ingresar codigo del arreglo: ")
                nuevo_p_str = input("Ingrese Nuevo Precio: ")
                try:
                    nuevo_p=int(nuevo_p_str)
                    if nuevo_p>0:
                        exito=actualizar_precio(cod, nuevo_p)
                        if exito:
                            print("Precio actualizado")
                        else:
                            print("El codigo no existe")
                    else:
                        print("El precio debe ser mayor a cero")
                except ValueError:
                    print("debe ingresar el valor entero")
                resp = input("¿Desea actualizar otro precio s/n?: ").strip().lower()
                if resp !='s':
                    break
        elif opcion == '4':
            c_cod=input("Ingresar codigo del arreglo: ")
            c_nom=input("Ingrese nombre: ")
            c_tipo=input("Ingrese tipo: ")
            c_col=input("Ingrese color principal")
            c_tam=input("Ingrese tamaño (S,M o L): ")
            c_ded=input("Ingrese si lleva dedicatorioa (s/n)")
            c_tem=input("Ingrese temporada (otoño, invierno, verano, primavera o todo año: )")
            c_prec=input("Ingrese precio: ")
            c_stk=input("Ingrese stock: ")
            if not validar_codigo(c_cod):
                print("Error en el codigo (vacio o ya existe)")
            elif not validar_nombre(c_nom):
                print("Error en el nombre (no puede estar vacio)")
            elif not validar_tipo(c_tipo):
                print("Error en el tipo (no puede estar vacia)")
            elif not validar_color_principal(c_col):
                print("Error no puede estar vacio")
            elif not validar_tamaño(c_tam):
                print("Error debe ser (S,M o L)")
            elif not validar_dedicatoria(c_ded):
                print ("Error no puede estar vacio ")
            elif not validar_temporada(c_tem):
                print("Error debe ser (otoño, invierno, verano, primavera o todo año)")
            elif validar_precio(c_prec):
                print("Error en el precio (debe ser entero mayor que cero)")
            elif not validar_stock(c_stk):
                print("Error  en el stock (debe ser entero mayor o igual a cero)")
            else:
                mp_bool=True if c_ded.strip().lower() == 's' else False
                guardado= agregar_arreglo(c_cod,c_nom,c_tipo,c_col,c_tam,mp_bool,c_ded,c_tem, int(c_prec), int(c_stk))
                if guardado:
                    print("Arreglo agregado")
                else:
                    print("El codigo ya existe")
        elif opcion == '5':
            cod_eliminar= input("Ingrese el codigo del arreglo que desea eliminar: ")
            eliminado= eliminar_arreglo(cod_eliminar)
            if eliminado:
                print("arreglo eliminado")
            else:
                print("el codigo no existe")
        elif opcion=='6':
            print("Programa finalizado.")
            break
        else:
            print("Debe seleccionar una opcion valida") 

if __name__ == "__main__":
    main()