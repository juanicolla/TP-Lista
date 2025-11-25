from lista import Lista
from jedi import Jedi
from funciones import (
    listado_ordenado,
    info_ahsoka_y_kit,
    padawans_de,
    jedi_humanos_twilek,
    jedi_con_a,
    mas_de_un_color,
    sable_amarillo_o_violeta,
    padawans_de_qgj_y_mw
)

lista = Lista()

lista.insert(Jedi("Ahsoka Tano", ["Anakin Skywalker"], ["azul", "blanco"], "Togruta"))
lista.insert(Jedi("Luke Skywalker", ["Obi-Wan Kenobi", "Yoda"], ["verde"], "Humano"))
lista.insert(Jedi("Yoda", [], ["verde"], "Desconocida"))
lista.insert(Jedi("Kit Fisto", ["Yoda"], ["verde"], "Nautolano"))
lista.insert(Jedi("Anakin Skywalker", ["Obi-Wan Kenobi"], ["azul"], "Humano"))
lista.insert(Jedi("Qui-Gon Jinn", ["Dooku"], ["verde"], "Humano"))
lista.insert(Jedi("Mace Windu", ["Cyslin Myr"], ["violeta"], "Humano"))
lista.insert(Jedi("Aayla Secura", ["Quinlan Vos"], ["azul"], "Twi'lek"))
lista.insert(Jedi("Rey", ["Leia Organa", "Luke Skywalker"], ["azul", "amarillo"], "Humano"))

print("\na) Listado ordenado por nombre y especie:")
for j in listado_ordenado(lista):
    print(j.nombre, "-", j.especie)

print("\nb) Info de Ahsoka y Kit Fisto:")
for j in info_ahsoka_y_kit(lista):
    print(j)

print("\nc) Padawans de Yoda y Luke:")
print(padawans_de(lista, ["Yoda", "Luke Skywalker"]))

print("\nd) Jedi humanos y twi'lek:")
print(jedi_humanos_twilek(lista))

print("\ne) Jedi qe comienzan con A:")
print(jedi_con_a(lista))

print("\nf) Jedi con mas de un color:")
print(mas_de_un_color(lista))

print("\ng) Jedi que usaron amarillo o violeta:")
print(sable_amarillo_o_violeta(lista))

print("\nh) Padawans de Qui-Gon Jinn y Mace Windu:")
print(padawans_de_qgj_y_mw(lista))
