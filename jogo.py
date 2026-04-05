import pygame as py
import random as rd
import personagens, funcoes, time, render


py.init()
py.mixer.init()

tela = py.display.set_mode((1200, 750))
fonte = py.font.Font(None, 56)
fonte2 = py.font.Font(None, 32)
menu = [py.image.load("sprites/sprites-menu/menu-0.png"), py.image.load("sprites/sprites-menu/menu-1.png")]
transicao = [py.image.load(f'sprites/transição_menu-jogo/pixil-frame-{i}.png') for i in range(30)]
fase1_bg = py.transform.scale(py.image.load('sprites/sptites-jogo/background.jpg'), (1200, 543))
chefe = [py.transform.scale(py.image.load(f'sprites\sprites_vilao\pixil-frame-{i}.png'), (300, 200)) for i in range(16)]
personagem_sprites = py.transform.scale(py.image.load(f'sprites/ataque_jogador/pixil-frame-0.png'), (250, 150))
running = True
começar_Jogo = False
escolha = True

jogador = personagens.dicionario["Nome1"]
Vida_jogador  = jogador["Status"]["Vida"]

ia = personagens.dicionario["Nome2"]
vida_ia = ia["Status"]["Vida"]
dano_ia = 0

while running:

    py.mixer.music.load("sons/The Sylvan Realm - Derek Fiechter - Topic (128k).mp3")
    py.mixer.music.play(-1)
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False

    while começar_Jogo == False:
        for frame in menu:
            tela.blit(frame, (0, 0)) 
            py.display.update()
            time.sleep(0.1)

            for event in py.event.get():
                if event.type == py.QUIT:
                    py.quit()

                if event.type == py.KEYDOWN:
                    if event.key == py.K_RETURN:
                        py.mixer.music.fadeout(1000)
                        py.mixer.music.load("sons/Demon's Souls - SIE Sound Team - Topic (128k).mp3")
                        py.mixer.music.play(-1)
                        py.mixer.music.set_volume(0.3)
                        for frame in transicao:
                            tela.blit(frame, (0, 0))
                            py.display.update()
                        começar_Jogo = True
  
    for frame in chefe:
        tela.blit(fase1_bg, (0, 0)) 
        tela.blit(frame, (850, 250))
        tela.blit(personagem_sprites, (130, 310))
        render.render_status(fonte, Vida_jogador)
        render.render_vidas(Vida_jogador, fonte)
        py.display.update()
        time.sleep(0.03)

    while vida_ia > 0 and Vida_jogador > 0: 
        #if animação de defesa:
        #   #voltar para padrão

        Dano_jogador = 0
        critico_personagem = False
        dano_ia = 0
        critico_ia = False
        fila_defesa = False
        fila_defesa_ia = False

        df = 0
        df_ia = 0

        tela.blit(fase1_bg, (0, 0))
        tela.blit(chefe[15], (850, 250))
        tela.blit(personagem_sprites, (130, 310))
        render.render_status(fonte, Vida_jogador)
        render.render_vidas(Vida_jogador, fonte)
        py.display.update()

        while escolha:

            for event in py.event.get():
                
                if event.type == py.QUIT:
                    py.quit()

                if event.type == py.KEYDOWN:
                    if event.key == py.K_1:
                        key = 1
                        escolha = False
                    elif event.key == py.K_2:
                        key = 2
                        escolha = False
                    elif event.key == py.K_3:
                        key = 3
                        escolha = False
        
        escolha = True

        tela.blit(fase1_bg, (0, 0))
        tela.blit(chefe[15], (850, 250))
        tela.blit(personagem_sprites, (130, 310))
        render.render_status(fonte, Vida_jogador)
        render.render_vidas(Vida_jogador, fonte)
        py.display.update()

        if key == 1:

            tela.blit(fase1_bg, (0, 0))
            tela.blit(chefe[15], (850, 250))
            tela.blit(personagem_sprites, (130, 310))
            render.render_status(fonte, Vida_jogador, key)
            render.render_vidas(Vida_jogador, fonte)
            py.display.update()

            while escolha:

                for event in py.event.get():
                    
                    if event.type == py.QUIT:
                        py.quit()

                    if event.type == py.KEYDOWN:
                        if event.key == py.K_1:
                            key = 1
                            escolha = False
                        elif event.key == py.K_2:
                            key = 2
                            escolha = False

            escolha = True

            tela.blit(fase1_bg, (0, 0)) 
            tela.blit(chefe[15], (850, 250))
            tela.blit(personagem_sprites, (130, 310))
            render.render_status(fonte, Vida_jogador)
            render.render_vidas(Vida_jogador, fonte)
            py.display.update()

            if key in jogador["Ataques"]:
                Dano_jogador,critico_personagem,dados = funcoes.ataques(jogador,key)
                render.render_dados(dados, fonte2)
                time.sleep(1.0)
                render.render_ataque_personagem(chefe, fase1_bg, Vida_jogador, fonte)
            
            key = 0

        if key == 2:
            fila_defesa = True
            #animação de defesa

        if key == 3:

            frascos = jogador["Itens"]["Porção de cura"]

            if frascos <= 0:
                tela.blit(fonte2.render('Não possui mais curas disponíveis!', True, (255,255,255)), (100, 250))
                py.display.update()
                time.sleep(1.0)
                
            else:
                curas,frascos = funcoes.cura(jogador)
                Vida_jogador += curas
                tela.blit(fonte2.render(f'Você se curou! +{curas} de vida. {frascos} frascos de cura restantes', True, (255,255,255)), (100,250))
                py.display.update()
                time.sleep(1.0)

        tela.blit(fase1_bg, (0, 0)) 
        tela.blit(chefe[15], (850, 250))
        tela.blit(personagem_sprites, (130, 310))
        render.render_status(fonte, Vida_jogador)
        render.render_vidas(Vida_jogador, fonte)
        py.display.update()
                
        prob_ia = rd.randrange(2,11)
        prob_ataque_ia = rd.randrange(1,3)
        ia = personagens.dicionario["Nome2"]

        if Vida_jogador <= 5:
                
                if prob_ia <= 7:
                    dano_ia,critico_ia,_ = funcoes.ataques(ia,prob_ataque_ia)
                    render.render_ataque_ia(personagem_sprites, fase1_bg, Vida_jogador, fonte)
            
                elif prob_ia <= 9:
                    df_ia = funcoes.defesa(ia,Dano_jogador,critico_personagem)
                    fila_defesa_ia = True
            
                else:
                    frascos_IA = ia["Itens"]["Porção de cura"]

                    if frascos_IA <= 0: 
                        continue

                    else: 
                        curas,frascos_IA = funcoes.cura(ia)
                        vida_ia += curas
                        tela.blit(fonte2.render(f'Ininimgo se cura! +{curas} de vida.', True, (255,255,255)), (800,250))
                        tela.blit(fonte2.render(f'{frascos_IA} frascos de cura restantes', True, (255,255,255)), (800,300))
                        py.display.update()
                        time.sleep(1.0)
                        continue
                        
        elif vida_ia <= 5:
                if prob_ia <= 6:
                    df_ia = funcoes.defesa(ia,Dano_jogador,critico_personagem)
                    fila_defesa_ia = True

                elif prob_ia <= 9:
                    dano_ia,critico_ia,_ = funcoes.ataques(ia,prob_ataque_ia)
                    render.render_ataque_ia(personagem_sprites, fase1_bg, Vida_jogador, fonte)
                   
                else:
                    frascos_IA = ia["Itens"]["Porção de cura"]

                    if frascos_IA <= 0: 
                        continue

                    else: 
                        curas,frascos_IA = funcoes.cura(ia)
                        vida_ia += curas
                        tela.blit(fonte2.render(f'Ininimgo se cura! +{curas} de vida.', True, (255,255,255)), (800,250))
                        tela.blit(fonte2.render(f'{frascos_IA} frascos de cura restantes', True, (255,255,255)), (800,300))
                        py.display.update()
                        time.sleep(1.0)
                        continue
                        
        else:
                if prob_ia <= 6:
                    dano_ia,critico_ia,_ = funcoes.ataques(ia,prob_ataque_ia)
                    render.render_ataque_ia(personagem_sprites, fase1_bg, Vida_jogador, fonte)
                   
                elif prob_ia <= 8:
                        frascos_IA = ia["Itens"]["Porção de cura"]

                        if frascos_IA <= 0: 
                            continue
                        else: 
                            curas,frascos_IA = funcoes.cura(ia)
                            vida_ia += curas
                            tela.blit(fonte2.render(f'Ininimgo se cura! +{curas} de vida.', True, (255,255,255)), (800,250))
                            tela.blit(fonte2.render(f'{frascos_IA} frascos de cura restantes', True, (255,255,255)), (800,300))
                            py.display.update()
                            time.sleep(1.0)
                            continue
                        
                else:
                    df_ia = funcoes.defesa(ia,Dano_jogador,critico_personagem)
                    fila_defesa_ia = True   
                    
        if fila_defesa_ia == True:
            render.render_defesa_ia(fase1_bg, personagem_sprites, Vida_jogador, fonte)
            vida_ia -= df_ia
            tela.blit(fonte2.render(f'Se defende! Dano recebido: {df_ia}', True, (255,255,255)), (800,250))
            py.display.update()
            time.sleep(1.0)
            fila_defesa_ia = False

        elif key != 3:
            vida_ia -= Dano_jogador
            tela.blit(fonte2.render(f'Dano recebido: {Dano_jogador}', True, (255,255,255)), (950,250))
            py.display.update()
            time.sleep(1.0)

        if fila_defesa == True:
            df = funcoes.defesa(jogador,dano_ia,critico_ia)
            Vida_jogador -= df
            tela.blit(fonte2.render(f'Se defende! Dano recebido: {df}', True, (255,255,255)), (100,250))
            py.display.update()
            time.sleep(1.0)
            fila_defesa = False

        else:
            Vida_jogador -= dano_ia
            tela.blit(fonte2.render(f'Dano recebido: {dano_ia}', True, (255,255,255)), (100,250))
            py.display.update()
            time.sleep(1.0)

        tela.blit(fase1_bg, (0, 0))
        tela.blit(chefe[15], (850, 250))
        tela.blit(personagem_sprites, (130, 310))
        render.render_status(fonte, Vida_jogador)
        render.render_vidas(Vida_jogador, fonte)
        py.display.update()

        key = 0 

    running = False

py.display.set_caption("Meu Jogo Pygame")
py.quit()