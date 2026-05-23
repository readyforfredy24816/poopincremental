import pygame
import random
import math
from upgrades import PUpgrade

pygame.init()

"""soundzz >:)"""
fart1 = pygame.mixer.Sound("fart1.mp3")
fart2 = pygame.mixer.Sound("fart2.mp3")
fart3 = pygame.mixer.Sound("fart3.mp3")
fart4 = pygame.mixer.Sound("fart4.mp3")
fart1.set_volume(0.3)
fart2.set_volume(0.3)
fart3.set_volume(0.3)
fart4.set_volume(0.3)
music = pygame.mixer.Sound("entertaining.mp3")

"""upgradezz >:)"""
pgain_upgrade = PUpgrade(20, 1.3, "add", 1)
pmulti_upgrade = PUpgrade(100, 2, "mul", 1.5)
wgain_upgrade = PUpgrade(3000, 3, "add", 1)

"""coinzz >:)"""
poop = 0
water = 0
wmin = 0
wmax = 2


music.set_volume(0.3)
music.play(-1)

screen = pygame.display.set_mode((800, 600))

font = pygame.font.SysFont(None, 60)
font2 = pygame.font.SysFont(None, 38)

"""RECTANGLES FOR UPGRADES"""
pgain_upgrade.rect = pygame.Rect(370, 30, 370, 150)
pmulti_upgrade.rect = pygame.Rect(370, 230, 370, 150)
wgain_upgrade.rect = pygame.Rect(370, 430, 370, 150)

# load image
field = pygame.image.load("field.png")
field = pygame.transform.scale(field, (1200, 600))
kaka = pygame.image.load("kaka.webp")
kaka = pygame.transform.scale(kaka, (300, 300))

clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if poopy.collidepoint(event.pos):
                random.choice([fart1, fart2, fart3, fart4]).play()
                poop += pmulti_upgrade.get() * (pgain_upgrade.get() + 1) * (math.sqrt(water)+1)
                water += wgain_upgrade.get() * random.uniform(wmin, wmax)

            if pgain_upgrade.rect.collidepoint(event.pos):
                success, poop = pgain_upgrade.buy(poop)

            if pmulti_upgrade.rect.collidepoint(event.pos):
                success, poop = pmulti_upgrade.buy(poop)

            if wgain_upgrade.rect.collidepoint(event.pos):
                success, poop = wgain_upgrade.buy(poop)

            # upgrades from here
            #if event.key == pygame.K_a:
                #success, poop = pgain_upgrade.buy(poop) #fix later

    # clear screen FIRST
    screen.fill((255, 255, 255))

    screen.blit(field, (0, 0))

    info = font.render(str(math.floor(water*100)/100) + " W -> ", True, (0, 0, 125))
    info2 = font.render(str(math.floor(math.sqrt(water)*100)/100) + "x P", True, (150, 100, 0))

    # booxes
    poopy = pygame.draw.rect(screen, (255, 255, 255), (50, 40, 300, 410)) # poopy

    pygame.draw.rect(screen, (255, 255, 255), pgain_upgrade.rect)
    pygame.draw.rect(screen, (0, 0, 0), pgain_upgrade.rect, 3)

    pygame.draw.rect(screen, (150, 200, 255), wgain_upgrade.rect)
    pygame.draw.rect(screen, (0, 0, 0), wgain_upgrade.rect, 3)

    pygame.draw.rect(screen, (255, 255, 255), pmulti_upgrade.rect)
    pygame.draw.rect(screen, (0, 0, 0), pmulti_upgrade.rect, 3)
    if wgain_upgrade.level > 0:
        pygame.draw.rect(screen, (255, 255, 255), (50, 460, 300, 120))
        pygame.draw.rect(screen, (0, 0, 0), (50, 460, 300, 120), 3)
        screen.blit(info, (60, 470))
        screen.blit(info2, (60, 520))


    # black outline
    pygame.draw.rect(screen, (0, 0, 0), (50, 40, 300, 410), 4)

    # draw image
    screen.blit(kaka, (50, 150))

    # draw text
    ptext = font.render(str(math.floor(poop*100)/100)+" Poop", True, (100,50,0))
    wtext = font.render(str(math.floor(water*100)/100)+" Water", True, (0,0,200))
    text1_name = font.render("More Poop", True, (100, 50, 0))
    text1_cost = font2.render(str(int(pgain_upgrade.cost())) + " ->" + " +" + str(int(pgain_upgrade.get())+1) + "00% Poop", True, (75, 50, 0))
    text1_lvl = font.render("Lv " + str(pgain_upgrade.level), True, (200, 200, 0))

    text2_name = font.render("More Pressure", True, (60, 25, 0))
    text2_cost = font2.render(str(int(pmulti_upgrade.cost())) + " -> " + str(math.floor((float(pmulti_upgrade.get())/2+1)*100)/100) + "x Poop", True, (30, 10, 0))
    text2_lvl = font.render("Lv " + str(pmulti_upgrade.level), True, (200, 200, 0))

    text3_name = font.render("Wet Poop", True, (0, 0, 175))
    if wgain_upgrade.level > 0:
        text3_cost = font2.render(str(int(wgain_upgrade.cost())) + " ->" + " +" + str(int(wgain_upgrade.get())) + "00% Water", True, (0, 0, 50))
    else:
        text3_cost = font2.render(str(int(wgain_upgrade.cost())) + " ->" + " Unlock Water", True, (0, 0, 75))
    text3_lvl = font.render("Lv " + str(wgain_upgrade.level), True, (200, 200, 0))

    screen.blit(ptext, (80, 50))
    if wgain_upgrade.level > 0:
        screen.blit(wtext, (80, 100))
    screen.blit(text1_name, (450, 50))
    screen.blit(text1_cost, (380, 95))
    screen.blit(text1_lvl, (500, 135))

    screen.blit(text2_name, (410, 250))
    screen.blit(text2_cost, (380, 295))
    screen.blit(text2_lvl, (500, 335))

    screen.blit(text3_name, (450, 450))
    screen.blit(text3_cost, (380, 495))
    screen.blit(text3_lvl, (500, 535))


    # update screen ONCE
    pygame.display.flip()

    clock.tick(60)