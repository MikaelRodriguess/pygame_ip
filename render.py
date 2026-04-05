import pygame as py
import time

tela = py.display.set_mode((1200, 750))
status = [py.transform.scale(py.image.load(f"sprites/menu_acoes/pixil-frame-{i}.png"),(1200, 750)) for i in range(14)]

def render_dados(face_sorteada, fonte2):

    faces = [py.image.load(f'sprites/dado_faces/face{i}.png') for i in range(1, 11)]

    for i in range(3):
        for j in range(len(faces)):
            tela.blit(faces[j], (500, 200))
            py.display.update()
            time.sleep(0.04)

    tela.blit(faces[face_sorteada-1], (500, 200))

    if face_sorteada == 10:

        tela.blit(fonte2.render("Acerto crítico!", True, (255,255,255)), (530, 430))
        
    py.display.update()
    time.sleep(0.5)


def render_vidas(vida_jogador, fonte):

    tela.blit(fonte.render(str(vida_jogador), True, (71, 44, 7)), (190, 7))
   

def render_status(fonte, vida_jogador, key=False):

    status = [py.transform.scale(py.image.load(f"sprites/menu_acoes/pixil-frame-{i}.png"),(1200, 750)) for i in range(14)]
    
    if key == 1:

        for frame in status:
            tela.blit(frame, (0, 0))
            tela.blit(fonte.render(str(vida_jogador), True, (71, 44, 7)), (190, 7))
            time.sleep(0.03)
            py.display.update()
    
    else:    
        tela.blit(status[0], (0, 0))


def render_defesa_ia(bg, personagem, vida_jogador, fonte):

    desefa_sprites = [py.transform.scale(py.image.load(f'sprites/vilao_defesa/pixil-frame-{i}.png'), (300, 200)) for i in range(7)]

    for frame in desefa_sprites:
        tela.blit(bg, (0,0))
        tela.blit(status[0], (0, 0))
        tela.blit(fonte.render(str(vida_jogador), True, (71, 44, 7)), (190, 7))
        tela.blit(personagem, (130, 310))
        tela.blit(frame, (850, 250))
        py.display.update()
        time.sleep(0.05)

    time.sleep(1.0)

    for i in range(-1, -(len(desefa_sprites)) -1, -1):
        tela.blit(bg, (0,0))
        tela.blit(status[0], (0, 0))
        tela.blit(fonte.render(str(vida_jogador), True, (71, 44, 7)), (190, 7))
        tela.blit(personagem, (130, 310))
        tela.blit(desefa_sprites[i], (850, 250))
        py.display.update()
        time.sleep(0.05)


def render_ataque_personagem(chefe, bg, vida_jogador, fonte):


    status = [py.transform.scale(py.image.load(f"sprites/menu_acoes/pixil-frame-{i}.png"),(1200, 750)) for i in range(14)]
    personagem_sprites = [py.transform.scale(py.image.load(f'sprites/ataque_jogador/pixil-frame-{i}.png'), (250, 150)) for i in range(21)]
    coord_x_personagem = 130
    coord_x_ia = 850
    contador = 0

    for j in range(coord_x_personagem, coord_x_ia, 60):
        for k in range(1):

            tela.blit(bg, (0,0))
            tela.blit(chefe[15], (850, 250))
            tela.blit(personagem_sprites[contador], (j, 310))
            tela.blit(status[0], (0, 0))
            tela.blit(fonte.render(str(vida_jogador), True, (71, 44, 7)), (190, 7))
            py.display.update()

            if contador <= 11:
                contador += 1
            time.sleep(0.1)

    contador = 12

    for j in range(coord_x_ia, coord_x_personagem - 20, -80):
  
        for k in range(1):

            tela.blit(bg, (0,0))
            tela.blit(chefe[15], (850, 250))
            tela.blit(personagem_sprites[contador], (j, 310))
            tela.blit(status[0], (0, 0))
            tela.blit(fonte.render(str(vida_jogador), True, (71, 44, 7)), (190, 7))
            py.display.update()

            if contador <= 19:
                contador += 1
            time.sleep(0.1)


def render_ataque_ia(personagem, bg, vida_jogador, fonte):

    status = [py.transform.scale(py.image.load(f"sprites/menu_acoes/pixil-frame-{i}.png"),(1200, 750)) for i in range(14)]
    chefe_sprites = [py.transform.scale(py.image.load(f'sprites/ataque_vilao/pixil-frame-{i}.png'), (300, 200)) for i in range(14)]
    coord_x_personagem = 130
    coord_x_ia = 850
    contador = 0

    for j in range(coord_x_ia, coord_x_personagem, -70):
        for k in range(1):

            tela.blit(bg, (0,0))
            tela.blit(personagem, (130, 310))
            tela.blit(chefe_sprites[contador], (j, 250))
            tela.blit(status[0], (0, 0))
            tela.blit(fonte.render(str(vida_jogador), True, (71, 44, 7)), (190, 7))
            py.display.update()

            if contador <= 11:
                contador += 1
            time.sleep(0.1)

    contador = 12
    
    for j in range(coord_x_personagem, coord_x_ia + 20, 60):
  
        for k in range(1):

            tela.blit(bg, (0,0))
            tela.blit(personagem, (130, 310))
            tela.blit(chefe_sprites[contador], (j, 250))
            tela.blit(status[0], (0, 0))
            tela.blit(fonte.render(str(vida_jogador), True, (71, 44, 7)), (190, 7))
            py.display.update()

            if contador <= 12:
                contador += 1
            time.sleep(0.1)

        