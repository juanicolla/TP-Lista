def listado_ordenado(lista):
    jedi_list = list(lista.traverse())
    return sorted(jedi_list, key=lambda j: (j.nombre, j.especie))


def info_ahsoka_y_kit(lista):
    nombres = ["Ahsoka Tano", "Kit Fisto"]
    resultados = []

    for n in nombres:
        jedi = lista.search(n)
        if jedi:
            resultados.append(jedi)

    return resultados


def padawans_de(lista, maestros_buscados):
    resultado = []

    for jedi in lista.traverse():
        for maestro in jedi.maestros:
            if maestro in maestros_buscados:
                resultado.append(jedi.nombre)

    return resultado


def jedi_humanos_twilek(lista):
    r = []
    for jedi in lista.traverse():
        if jedi.especie.lower() in ["humano", "twi'lek"]:
            r.append(jedi.nombre)
    return r


def jedi_con_a(lista):
    return [j.nombre for j in lista.traverse() if j.nombre.startswith("A")]


def mas_de_un_color(lista):
    return [j.nombre for j in lista.traverse() if len(j.colores_sable) > 1]


def sable_amarillo_o_violeta(lista):
    r = []
    for j in lista.traverse():
        colores = [c.lower() for c in j.colores_sable]
        if "amarillo" in colores or "violeta" in colores:
            r.append(j.nombre)
    return r


def padawans_de_qgj_y_mw(lista):
    maestros = ["Qui-Gon Jinn", "Mace Windu"]
    return padawans_de(lista, maestros)
