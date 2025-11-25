def eliminar_linterna_verde(lista):
    return lista.delete("Linterna Verde")


def anio_wolverine(lista):
    w = lista.search("Wolverine")
    return w.anio if w else None


def cambiar_dr_strange(lista):
    d = lista.search("Dr. Strange")
    if d:
        d.casa = "Marvel"


def heroes_con_traje_armadura(lista):
    lista_nombres = []
    for h in lista.traverse():
        bio = h.bio.lower()
        if "traje" in bio or "armadura" in bio:
            lista_nombres.append(h.nombre)
    return lista_nombres


def anteriores_a_1963(lista):
    r = []
    for h in lista.traverse():
        if h.anio < 1963:
            r.append((h.nombre, h.casa))
    return r


def casa_capitana_marvel_y_mujer_maravilla(lista):
    resultados = {}
    for nombre in ["Capitana Marvel", "Mujer Maravilla"]:
        h = lista.search(nombre)
        resultados[nombre] = h.casa if h else None
    return resultados


def info_flash_starlord(lista):
    datos = []
    for nombre in ["Flash", "Star-Lord"]:
        h = lista.search(nombre)
        if h:
            datos.append(h)
    return datos


def listar_por_letra(lista):
    r = {"B": [], "M": [], "S": []}

    for h in lista.traverse():
        inicial = h.nombre[0].upper()
        if inicial in r:
            r[inicial].append(h.nombre)

    return r


def contar_por_casa(lista):
    contador = {}
    for h in lista.traverse():
        contador[h.casa] = contador.get(h.casa, 0) + 1
    return contador
