import pygame
pygame.init()

screen = pygame.display.set_mode((800, 600))

# 1. Mixer ko start karo
pygame.mixer.init()

# 2. Music load karo
pygame.mixer.music.load("Kaun_Langeya_Slow_Reverb.mp3")

# 3. Music chalao
# -1 ka matlab = Baar baar chalta rahe (Loop)
pygame.mixer.music.play(-1)

# 0 ka matlab = Sirf 1 baar chale
# pygame.mixer.music.play(0)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))
    pygame.display.update()

pygame.quit()