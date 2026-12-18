def leer_opcion():
    opcionValida = False
    opcionSeleccionada = 0

    while not opcionValida:
        try:
            opcionSeleccionada = int(input("Ingrese opción: "))
            if 1 <= opcionSeleccionada <= 6:
                opcionValida = True
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")
    return opcionSeleccionada
def buscar_codigo(diccionario, codigo):
    codigoBuscado = codigo.strip().upper()
    for clave in diccionario:
        if clave.upper() == codigoBuscado:
            return True
    return False
def validarTextoNoVacio(texto):
    return texto.strip() != ""
def validarCodigo(codigo):
    return validarTextoNoVacio(codigo)
def validarNombre(nombre):
    return validarTextoNoVacio(nombre)
def validarCategoria(categoria):
    return validarTextoNoVacio(categoria)
def validarSubcategoria(subcategoria):
    return validarTextoNoVacio(subcategoria)
def validarMarca(marca):
    return validarTextoNoVacio(marca)
def validarPaisOrigen(paisOrigen):
    return validarTextoNoVacio(paisOrigen)
def validarEsElectrica(respuesta):
    return respuesta.strip().lower() in ("s", "n")
def validarPrecio(precio):
    return isinstance(precio, int) and precio > 0
def validarUnidades(unidades):
    return isinstance(unidades, int) and unidades >= 0
def unidades_categoria(herramientas, bodega, categoria):
    totalUnidades = 0
    categoriaBuscada = categoria.strip().lower()
    for codigoHerramienta, datosHerramienta in herramientas.items():
        if datosHerramienta[1].lower() == categoriaBuscada:
            if codigoHerramienta in bodega:
                totalUnidades += bodega[codigoHerramienta][1]
    print(f"El total de unidades disponibles es: {totalUnidades}")
def busqueda_precio(herramientas, bodega, pMin, pMax):
    listaEncontradas = []
    for codigoHerramienta, datosBodega in bodega.items():
        precioActual = datosBodega[0]
        unidadesDisponibles = datosBodega[1]

        if pMin <= precioActual <= pMax and unidadesDisponibles != 0:
            if codigoHerramienta in herramientas:
                nombreHerramienta = herramientas[codigoHerramienta][0]
                listaEncontradas.append(f"{nombreHerramienta}--{codigoHerramienta}")
    if len(listaEncontradas) == 0:
        print("No hay herramientas en ese rango de precios.")
    else:
        listaEncontradas.sort()
        print(f"Las herramientas encontradas son: {listaEncontradas}")
def actualizar_precio(bodega, codigo, nuevoPrecio):
    codigoUpper = codigo.strip().upper()
    if buscar_codigo(bodega, codigoUpper):
        bodega[codigoUpper][0] = nuevoPrecio
        return True
    return False
def agregar_herramienta(
    herramientas,
    bodega,
    codigo,
    nombre,
    categoria,
    subcategoria,
    marca,
    paisOrigen,
    esElectrica,
    precio,
    unidades,
):
    codigoUpper = codigo.strip().upper()
    if buscar_codigo(herramientas, codigoUpper):
        return False

    herramientas[codigoUpper] = [
        nombre.strip(),
        categoria.strip().lower(),
        subcategoria.strip().lower(),
        marca.strip(),
        paisOrigen.strip(),
        esElectrica,
    ]
    bodega[codigoUpper] = [precio, unidades]
    return True
def eliminar_herramienta(herramientas, bodega, codigo):
    codigoUpper = codigo.strip().upper()
    if buscar_codigo(herramientas, codigoUpper) and buscar_codigo(bodega, codigoUpper):
        del herramientas[codigoUpper]
        del bodega[codigoUpper]
        return True
    return False
def mostrarMenu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")
def main():
    herramientas = {
        "H001": ["Taladro Percutor", "electrica", "taladro", "Bosch", "Alemania", True],
        "H002": ["Martillo Carpintero", "manual", "martillo", "Stanley", "USA", False],
        "H003": ["Sierra Circular", "electrica", "sierra", "DeWalt", "USA", True],
        "H004": ["Nivel Laser", "medicion", "nivel", "Leica", "Suiza", True],
        "H005": ["Juego Llaves", "manual", "llave", "Tramontina", "Brasil", False],
        "H006": ["Lijadora Orbital", "electrica", "lijadora", "Makita", "Japon", True],
    }
    bodega = {
        "H001": [89990, 8],
        "H002": [12990, 15],
        "H003": [149990, 3],
        "H004": [199990, 0],
        "H005": [34990, 6],
        "H006": [79990, 4],
    }
    ejecutando = True
    while ejecutando:
        mostrarMenu()
        opcionMenu = leer_opcion()
        if opcionMenu == 1:
            categoriaIngresada = input("Ingrese categoría a consultar: ")
            unidades_categoria(herramientas, bodega, categoriaIngresada)
        elif opcionMenu == 2:
            rangoValido = False
            precioMinimo = 0
            precioMaximo = 0
            while not rangoValido:
                try:
                    precioMinimo = int(input("Ingrese precio mínimo: "))
                    precioMaximo = int(input("Ingrese precio máximo: "))
                    if precioMinimo < 0 or precioMaximo < 0 or precioMinimo > precioMaximo:
                        print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                    else:
                        rangoValido = True
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(herramientas, bodega, precioMinimo, precioMaximo)
        elif opcionMenu == 3:
            continuarActualizando = "s"
            while continuarActualizando == "s":
                codigoIngresado = input("Ingrese código de la herramienta: ").strip().upper()
                precioValido = False
                nuevoPrecio = 0
                while not precioValido:
                    try:
                        nuevoPrecio = int(input("Ingrese nuevo precio: "))
                        if nuevoPrecio > 0:
                            precioValido = True
                        else:
                            print("El precio debe ser un número entero mayor que cero")
                    except ValueError:
                        print("Debe ingresar valores enteros")
                if actualizar_precio(bodega, codigoIngresado, nuevoPrecio):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                respuestaValida = False
                while not respuestaValida:
                    respuestaUsuario = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                    if respuestaUsuario in ("s", "n"):
                        continuarActualizando = respuestaUsuario
                        respuestaValida = True
                    else:
                        print("Debe seleccionar una opción válida")
        elif opcionMenu == 4:
            datosValidos = True
            codigoIngresado = input("Ingrese código de la herramienta: ")
            if not validarCodigo(codigoIngresado):
                print("El código no debe contener solo espacios en blanco ni estar vacío")
                datosValidos = False
            if datosValidos:
                nombreIngresado = input("Ingrese nombre: ")
                if not validarNombre(nombreIngresado):
                    print("El nombre no debe contener solo espacios en blanco ni estar vacío")
                    datosValidos = False
            if datosValidos:
                categoriaIngresada = input("Ingrese categoría: ")
                if not validarCategoria(categoriaIngresada):
                    print("La categoría no debe contener solo espacios en blanco ni estar vacío")
                    datosValidos = False
            if datosValidos:
                subcategoriaIngresada = input("Ingrese subcategoría: ")
                if not validarSubcategoria(subcategoriaIngresada):
                    print("La subcategoría no debe contener solo espacios en blanco ni estar vacío")
                    datosValidos = False
            if datosValidos:
                marcaIngresada = input("Ingrese marca: ")
                if not validarMarca(marcaIngresada):
                    print("La marca no debe contener solo espacios en blanco ni estar vacío")
                    datosValidos = False
            if datosValidos:
                paisOrigenIngresado = input("Ingrese país de origen: ")
                if not validarPaisOrigen(paisOrigenIngresado):
                    print("El país de origen no debe contener solo espacios en blanco ni estar vacío")
                    datosValidos = False
            esElectricaBool = False
            if datosValidos:
                respuestaElectrica = input("¿Es eléctrica? (s/n): ")
                if not validarEsElectrica(respuestaElectrica):
                    print("Debe ingresar 's' o 'n'")
                    datosValidos = False
                else:
                    esElectricaBool = respuestaElectrica.strip().lower() == "s"
            precioIngresado = 0
            if datosValidos:
                try:
                    precioIngresado = int(input("Ingrese precio: "))
                    if not validarPrecio(precioIngresado):
                        print("El precio debe ser un número entero mayor que cero")
                        datosValidos = False
                except ValueError:
                    print("Debe ingresar valores enteros")
                    datosValidos = False
            unidadesIngresadas = 0
            if datosValidos:
                try:
                    unidadesIngresadas = int(input("Ingrese unidades: "))
                    if not validarUnidades(unidadesIngresadas):
                        print("Las unidades deben ser un número entero mayor o igual a cero")
                        datosValidos = False
                except ValueError:
                    print("Debe ingresar valores enteros")
                    datosValidos = False
            if datosValidos:
                if agregar_herramienta(
                    herramientas,
                    bodega,
                    codigoIngresado,
                    nombreIngresado,
                    categoriaIngresada,
                    subcategoriaIngresada,
                    marcaIngresada,
                    paisOrigenIngresado,
                    esElectricaBool,
                    precioIngresado,
                    unidadesIngresadas,
                ):
                    print("Herramienta agregada")
                else:
                    print("El código ya existe")
        elif opcionMenu == 5:
            codigoIngresado = input("Ingrese código de la herramienta: ").strip().upper()
            if eliminar_herramienta(herramientas, bodega, codigoIngresado):
                print("Herramienta eliminada")
            else:
                print("El código no existe")
        elif opcionMenu == 6:
            print("Programa finalizado.")
            ejecutando = False
if __name__ == "__main__":
    main()