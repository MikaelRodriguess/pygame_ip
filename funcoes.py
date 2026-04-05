import random as rd

def danos(ataque,resultado,tipo):
    dano = 0
    if resultado != 10:
        dano = rd.randrange(1, ataque[tipo] + 1)
        return dano
    else:
        dano = ataque[tipo]
        return dano
  

def ataques(nome,tipo):
    ataque = nome["Ataques"]
    vontade = nome["Status"]["Vontade"]
    dano = 0
    critico = False
    chance_acerto = rd.randrange(2,11)

    if chance_acerto == 10:
        dano = danos(ataque,chance_acerto,tipo)
        critico = True
    if chance_acerto >= vontade:
        dano = danos(ataque, chance_acerto, tipo)
    return dano,critico,chance_acerto
 

def defesa(nome,dano = False,critico = False):
    defesa = nome["Status"]["Defesa"]
    if critico == True:
        return dano
    if defesa >= dano:
        return 0
    dano -= dano//defesa
    return dano


def cura(nome):
    
    frascos = nome["Itens"]["Porção de cura"]

    if frascos == 0:
        return 0,0     
    else:
        cura = rd.randrange(1,5)
        frascos = nome["Itens"]["Porção de cura"]
        frascos -= 1
        nome["Itens"]["Porção de cura"] = frascos
        return cura, frascos