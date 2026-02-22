import pygame
import random

pygame.init()

screen= pygame.display.set_mode((800, 600))
pygame.display.set_caption('Space Shooter Game')
alien=pygame.image.load('alien.png')
pygame.display.set_icon(alien)

background = pygame.image.load('bg.jpg')
background = pygame.transform.scale(background, (800, 600))

spaceshipimg =pygame.image.load('plane.png')
alienimg =pygame.image.load('enemy.png')
alienX = random.randint(0,736)
alienY = random.randint(0,150)



spaceshipX = 370
spaceshipY = 480
changeX = 0

running = True
while running:
    screen.blit (background,(0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type== pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                changeX = -5
            if event.key == pygame.K_RIGHT:
                changeX = 5
        if event.type== pygame.KEYUP:
            changeX = 0
    spaceshipX += changeX
    if spaceshipX < 0:
        spaceshipX = 0
    elif spaceshipX > 736:
        spaceshipX = 736

    screen.blit(spaceshipimg, (spaceshipX,spaceshipY))
    screen.blit(alienimg, (alienX, alienY))
    pygame.display.update()