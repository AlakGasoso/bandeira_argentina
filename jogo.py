import pygame


def inicializa():
    pygame.init()
    window = pygame.display.set_mode((300, 200))
    pygame.display.set_caption("Bandeira da Argentina")

    # TODO: carregar imagem aqui e criar dicionário assets
    sol = pygame.image.load('sol.png')
    assets = {'sol': sol}


    return window , assets 


def recebe_eventos():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False

    return True


def desenha(window, assets):
    # TODO: desenhar a bandeira aqui

    azul = (116, 172, 223)
    branco = (255, 255, 255)

    window.fill(branco)

    pygame.draw.polygon(window, azul, [(0,0), (300,0), (300,50), (0,50)])
    
    pygame.draw.polygon(window, azul, [(0,150), (300,150), (300,200), (0,200)])

    sol = assets['sol']
    sol_x = 100   # posição horizontal
    sol_y = 50    # posição vertical
    window.blit(assets["sol"], (sol_x, sol_y))

    pygame.display.update() 


def game_loop(window , assets):
    # TODO: receber assets como argumento e repassar para desenha
    while recebe_eventos():
        desenha(window, assets)


if __name__ == '__main__':
    # TODO: receber assets aqui e repassar para game_loop
    window, assets = inicializa()
    game_loop(window , assets)
