# 1 - Comptar quantes paraules té la frase
# 2 - Mostrar lA paraulA més llarga
# 3 - Mostrar només les paraules que comencen amb una 
#     lletra donada poer l'usuari. Genera una llista
# 4 - Afegir una nova paraula a la llista de paraules que comencen....
# 5 - Eliminar una paraula de la llista. la que digui l'usuari
#     0 - Sortir

def len_palabras(frase):
    palabras = frase.split()
    return len(palabras)

def palabra_mas_larga(frase):
    palabra = max(frase.split(), key=len)
    return palabra

def palabras_con_letra(frase, letra):
    palabras = frase.split()
    lista = [musica for musica in palabras if musica.startswith('m')] 
    return lista 

def agregar_palabra(lista, palabra):
    lista.append(palabra)
    return lista 

def eliminar_palabra(lista, palabra):
    if palabra in lista:
        lista.remove(palabra)
        return lista
    else: 
        return "La palabrano esta en la lista"
     
