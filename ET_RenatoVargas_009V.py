def leer_opcion():
    while True:
        try:
            varOpcion = int(input("Ingrese opción: "))
            if 1 <= varOpcion <= 6:
                return varOpcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


def unidades_categoria(dicProductos, dicStock, varCategoria):
    varTotal = 0
    varCatBuscada = varCategoria.strip().lower()
    varCatExiste = False
    
    for varCod, varDatos in dicProductos.items():
        varCatActual = varDatos[1].strip().lower()
        if varCatActual == varCatBuscada:
            varCatExiste = True
            if varCod in dicStock:
                varTotal = varTotal + dicStock[varCod][1]
                
    if varCatExiste:
        print(f"El total de unidades disponibles es: {varTotal}")
    else:
        print("Categoría no registrada")


def busqueda_precio(dicProductos, dicStock, p_min, p_max):
    varResultados = []
    for varCod, varDatos in dicProductos.items():
        if varCod in dicStock:
            varPrecio = dicStock[varCod][0]
            varUnidades = dicStock[varCod][1]
            if p_min <= varPrecio <= p_max and varUnidades > 0:
                varNombre = varDatos[0]
                varFormato = f"{varNombre}--{varCod}"
                varResultados.append(varFormato)
    
    if len(varResultados) > 0:
        varResultados.sort()
        print(f"Los productos encontrados son: {varResultados}")
    else:
        print("No hay productos en ese rango de precios.")


def buscar_codigo(dicProductos, varCodigo):
    varCodBuscar = varCodigo.strip().upper()
    if varCodBuscar in dicProductos:
        return True
    return False


def actualizar_precio(dicProductos, dicStock, varCodigo, varNuevoPrecio):
    varCodBuscar = varCodigo.strip().upper()
    if buscar_codigo(dicProductos, varCodBuscar):
        dicStock[varCodBuscar][0] = varNuevoPrecio
        return True
    return False


def validar_codigo(varCod, dicProductos):
    varTexto = varCod.strip().upper()
    if len(varTexto) == 0:
        return False
    if varTexto in dicProductos:
        return False
    return True


def validar_nombre(varTexto):
    if len(varTexto.strip()) == 0:
        return False
    return True


def validar_categoria(varTexto):
    if len(varTexto.strip()) == 0:
        return False
    return True


def validar_marca(varTexto):
    if len(varTexto.strip()) == 0:
        return False
    return True


def validar_peso(peso_kg):
    try:
        varValor = float(peso_kg)
        if varValor > 0:
            return True
        return False
    except ValueError:
        return False


def validar_es_importado(varEntrada):
    varTexto = varEntrada.strip().lower()
    if varTexto == 's' or varTexto == 'n':
        return True
    return False


def validar_es_para_cachorro(varEntrada):
    varTexto = varEntrada.strip().lower()
    if varTexto == 's' or varTexto == 'n':
        return True
    return False


def validar_precio(varPrecio):
    try:
        varValor = int(varPrecio)
        if varValor > 0:
            return True
        return False
    except ValueError:
        return False


def validar_unidades(varUni):
    try:
        varValor = int(varUni)
        if varValor >= 0:
            return True
        return False
    except ValueError:
        return False


def agregar_producto(dicProductos, dicStock, varCod, varNom, varCat, varMar, peso_kg, varImp, varCach, varPrec, varUni):
    varCodU = varCod.strip().upper()
    if varCodU in dicProductos:
        return False
    
    varNomT = varNom.strip().title()
    varCatL = varCat.strip().lower()
    varMarT = varMar.strip().title()
    varPesoF = float(peso_kg)
    
    if varImp.strip().lower() == 's':
        varImpB = True
    else:
        varImpB = False
        
    if varCach.strip().lower() == 's':
        varCachB = True
    else:
        varCachB = False
        
    varPrecI = int(varPrec)
    varUniI = int(varUni)
    
    dicProductos[varCodU] = [varNomT, varCatL, varMarT, varPesoF, varImpB, varCachB]
    dicStock[varCodU] = [varPrecI, varUniI]
    return True


def eliminar_producto(dicProductos, dicStock, varCodigo):
    varCodU = varCodigo.strip().upper()
    if buscar_codigo(dicProductos, varCodU):
        del dicProductos[varCodU]
        if varCodU in dicStock:
            del dicStock[varCodU]
        return True
    return False


productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10.0, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8.0, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1.0, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2.0, False, False]
}

stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 51],
    'M005': [11990, 7],
    'M006': [24990, 3]
}

while True:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("====================================")
    
    opcion = leer_opcion()
    
    if opcion == 1:
        varCatInput = input("Ingrese categoría a consultar: ")
        unidades_categoria(productos, stock, varCatInput)
        
    elif opcion == 2:
        while True:
            try:
                varMinStr = input("Ingrese precio mínimo: ")
                varMaxStr = input("Ingrese precio máximo: ")
                p_min = int(varMinStr)
                p_max = int(varMaxStr)
                if p_min >= 0 and p_max >= p_min:
                    break
                else:
                    print("Debe ingresar valores enteros")
            except ValueError:
                print("Debe ingresar valores enteros")
                
        busqueda_precio(productos, stock, p_min, p_max)
        
    elif opcion == 3:
        while True:
            varCodInput = input("Ingrese código del producto: ").upper()
            while True:
                try:
                    varPrecioStr = input("Ingrese nuevo precio: ")
                    varNuevoPrecio = int(varPrecioStr)
                    if varNuevoPrecio > 0:
                        break
                    else:
                        print("El nuevo precio debe ser un valor entero positivo")
                except ValueError:
                    print("El nuevo precio debe ser un valor entero positivo")
            
            varResultado = actualizar_precio(productos, stock, varCodInput, varNuevoPrecio)
            if varResultado:
                print("Precio actualizado")
            else:
                print("El código no existe")
                
            varOtro = ""
            while varOtro != 's' and varOtro != 'n':
                varOtro = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
            if varOtro == 'n':
                break
                
    elif opcion == 4:
        varCod = input("Ingrese código del producto: ")
        varNom = input("Ingrese nombre: ")
        varCat = input("Ingrese categoría: ")
        varMar = input("Ingrese marca: ")
        peso_kg = input("Ingrese peso (kg): ")
        varImp = input("¿Es importado? (s/n): ")
        varCach = input("¿Es para cachorro? (s/n): ")
        varPrec = input("Ingrese precio: ")
        varUni = input("Ingrese unidades: ")
        
        varValido = True
        
        if not validar_codigo(varCod, productos):
            print("Error: Código no vacío ni solo espacios en blanco, y que no exista ya")
            varValido = False
        elif not validar_nombre(varNom):
            print("Error: Nombre no vacío ni solo espacios en blanco")
            varValido = False
        elif not validar_categoria(varCat):
            print("Error: Categoría no vacía ni solo espacios en blanco")
            varValido = False
        elif not validar_marca(varMar):
            print("Error: Marca no vacía ni solo espacios en blanco")
            varValido = False
        elif not validar_peso(peso_kg):
            print("Error: Peso debe ser un número mayor que cero")
            varValido = False
        elif not validar_es_importado(varImp):
            print("Error: Debe responder con 's' o 'n'")
            varValido = False
        elif not validar_es_para_cachorro(varCach):
            print("Error: Debe responder con 's' o 'n'")
            varValido = False
        elif not validar_precio(varPrec):
            print("Error: Precio debe ser un número entero mayor que cero")
            varValido = False
        elif not validar_unidades(varUni):
            print("Error: Unidades debe ser un número entero mayor o igual a cero")
            varValido = False
            
        if varValido:
            agregar_producto(productos, stock, varCod, varNom, varCat, varMar, peso_kg, varImp, varCach, varPrec, varUni)
            print("Producto agregado")
            
    elif opcion == 5:
        varCodEliminar = input("Ingrese el código del producto que se desea eliminar: ").strip().upper()
        varEliminado = eliminar_producto(productos, stock, varCodEliminar)
        if varEliminado:
            print("Producto eliminado")
        else:
            print("El código no existe")
            
    elif opcion == 6:
        print("Programa finalizado.")
        break
