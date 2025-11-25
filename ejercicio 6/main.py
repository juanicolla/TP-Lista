from lista import Lista
from superheroe import SuperHeroe
from funciones import (
    eliminar_linterna_verde,
    anio_wolverine,
    cambiar_dr_strange,
    heroes_con_traje_armadura,
    anteriores_a_1963,
    casa_capitana_marvel_y_mujer_maravilla,
    info_flash_starlord,
    listar_por_letra,
    contar_por_casa
)

lista = Lista()

lista.insert(SuperHeroe("Batman", 1939, "DC", "Usa traje de murciélago"))
lista.insert(SuperHeroe("Linterna Verde", 1940, "DC", "Porta un anillo de poder"))
lista.insert(SuperHeroe("Flash", 1940, "DC", "Traje rojo con rayos"))
lista.insert(SuperHeroe("Wolverine", 1974, "Marvel", "Armadura de adamantium"))
lista.insert(SuperHeroe("Dr. Strange", 1963, "DC", "Hechicero con capa mística"))
lista.insert(SuperHeroe("Capitana Marvel", 1968, "Marvel", "Piloto con traje especial"))
lista.insert(SuperHeroe("Star-Lord", 1976, "Marvel", "Lleva una máscara y armadura"))
lista.insert(SuperHeroe("Mujer Maravilla", 1941, "DC", "Armadura amazona"))

print("a) Eliminado:", eliminar_linterna_verde(lista))
print("b) Año aparición Wolverine:", anio_wolverine(lista))

cambiar_dr_strange(lista)
print("c) Dr Strange cambiado a Marvel.")

print("\nd) Héroes que mencionan traje o armadura:")
for n in heroes_con_traje_armadura(lista):
    print("-", n)

print("\ne) Superhéroes anteriores a 1963:")
for nombre, casa in anteriores_a_1963(lista):
    print(nombre, "-", casa)

print("\nf) Casa de Capitana Marvel y Mujer Maravilla:")
print(casa_capitana_marvel_y_mujer_maravilla(lista))

print("\ng) Info Flash y Star-Lord:")
for h in info_flash_starlord(lista):
    print(h)

print("\nh) Listado por letras B, M y S:")
print(listar_por_letra(lista))

print("\ni) Cantidad por casa de cómic:")
print(contar_por_casa(lista))
