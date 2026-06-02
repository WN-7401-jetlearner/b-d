import pygame
import time

pygame.init()

WIDTH=500
HEIGHT=500

display_surface=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Birthday greetings")

running=True

star_bg=pygame.image.load("C:\\Users\\muham\\OneDrive\\Pictures\\Desktop\\Jet learn WANIYA\\pro game developer\\birthday animatiopns\\images\\im3.jpg")
star_bg=pygame.transform.scale(star_bg,(WIDTH,HEIGHT))

star=pygame.image.load("C:\\Users\\muham\\OneDrive\\Pictures\\Desktop\\Jet learn WANIYA\\pro game developer\\birthday animatiopns\\images\\Im2.jpg")
star=pygame.transform.scale(star,(WIDTH,HEIGHT))

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
         running=False

    display_surface.blit(star_bg,(0,0))
    font=pygame.font.SysFont("Aptos",25)
    text=font.render("HAPPY BIRTHDAY TO U DA DA DA",True,"dark orange")
    display_surface.blit(text,(100,150))
    pygame.display.update()
    time.sleep(2)

    
    display_surface.blit(star,(0,0))
    font=pygame.font.SysFont("Arial",25)
    text=font.render("HAVE a great dayyyy ",True,"purple")
    display_surface.blit(text,(120,50))
    pygame.display.update()
    time.sleep(2)
    










    pygame.display.update()
    

