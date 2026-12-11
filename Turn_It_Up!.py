import pygame
import sys
import math
import cursorlogic
import projectiles
import AI

# Set up pygame
pygame.init()
pygame.display.set_caption("Game")
screen = pygame.display.set_mode((1440,810))
clock = pygame.time.Clock()
pygame.mouse.set_visible(False)


# -y, x



# Variables
gamestate = "main menu"

mouse = cursorlogic.cursor(720, 405)

attacks = []

ai = AI.ai()
level = 0
highestlevel = 0

transitiontimer = 0
transitioning = False
transitionfrom = ""

x = 500
y = 430
invulnframes = 30
health = 5
# Radius = 8

progress = math.pi
prevangle = 0

# Main game loop
while True:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Handle controls
    keys = pygame.key.get_pressed()

    screen.fill((121, 121, 121))

    mousex = pygame.mouse.get_pos()[0]
    mousey = pygame.mouse.get_pos()[1]

    mouse.targetpos = pygame.mouse.get_pos()

    if gamestate == "main menu":


            if ((mouse.x - 720) ** 2 + (mouse.y - 405) ** 2) ** 0.5 < 175:
                mouse.tellhovering()

                if pygame.mouse.get_just_pressed()[0]:
                    transitioning = True
                    transitionfrom = "main menu"
                    setup = False

                    mouse.state = "dodging"

                    sound = pygame.mixer.Sound("Assets\\DialPress.mp3")
                    sound.set_volume(0.5)
                    sound.play()

                    gamestate = "1"

            if pygame.mouse.get_just_pressed()[0]:
                sound = pygame.mixer.Sound("Assets\\MousePress.mp3")
                sound.set_volume(0.5)
                sound.play()

            img = pygame.image.load("Assets\\Dial1.png")
            screen.blit(img, (720 - img.get_width() / 2, 419 - img.get_height() / 2))

            img = pygame.image.load("Assets\\Number Dial.png")
            screen.blit(img, (720 - img.get_width() / 2, 405 - img.get_height() / 2))
            

            img = pygame.image.load("Assets\\0.png")
            img = pygame.transform.scale_by(img, 1.05)
            screen.blit(img, (720 - img.get_width() / 2, 405 - img.get_height() / 2))

            img = pygame.image.load("Assets\\Dial Pointer.png")
            screen.blit(img, (720 - img.get_width() / 2, 405 - img.get_height() / 2))







    if gamestate == "1":

        relx = - x + mouse.x
        rely = - y + mouse.y

        magnitude_ = ((relx) ** 2 + (rely) ** 2) ** 0.5

        if magnitude_ < 17:
            x += relx
            y += rely
        else:
            x += relx / magnitude_ * 17
            y += rely / magnitude_ * 17


        magnitude = ((x - 720) ** 2 + (y - 433) ** 2) ** 0.5

        if magnitude < 165:
            theta = math.atan2(y - 433, x - 720)
            x = math.cos(theta) * 165 + 720
            y = math.sin(theta) * 165 + 433





        angle = - math.atan2(y - 433, x - 720)
        change = prevangle - angle

        progress += change
        if change > math.pi:
            progress -= 2 * math.pi
        if change < -math.pi:
            progress += 2 * math.pi
        
        prevangle = angle

        level = progress / (2 * math.pi)

        if level > highestlevel:
            if math.floor(level) > math.floor(highestlevel):
                sound = sound = pygame.mixer.Sound("Assets\\Tink.mp3")
                sound.set_volume(1.1)
                sound.play()

            highestlevel = level

        if highestlevel >= 11:
            mouse.state = "normal"
            gamestate = "win"
            transitionfrom = "1"
            transitioning = True
            setup = False
            highestlevel = 0
            level = 0
            attacks = []


        if invulnframes >= 0:
            invulnframes -= 1


        ai.tick((x, y), highestlevel)

        for attack in ai.attacks:
            attacks.append(attack)



        img = pygame.image.load("Assets\\Number Dial.png")
        screen.blit(img, (720 - img.get_width() / 2, 405 - img.get_height() / 2))

        img = pygame.image.load("Assets\\0.png")
        screen.blit(img, (720 - img.get_width() / 2, 405 - img.get_height() / 2))

        
        img = pygame.image.load("Assets\\Dial4.png")
        screen.blit(img, (720 - img.get_width() / 2, 419 - img.get_height() / 2))
                    
        img = pygame.image.load("Assets\\Dial Pointer.png")
        img = pygame.transform.rotate(img, level * -18)
        screen.blit(img, (720 - img.get_width() / 2, 433 - img.get_height() / 2))




        for attack in attacks:

            if type(attack) == projectiles.orbiting:
                attack.tick(highestlevel)

            elif type(attack) == projectiles.bullet:
                attack.tick()

            elif type(attack) == projectiles.turret:
                attack.tick((x, y))

                for attack_ in attack.spawn:
                    attacks.append(attack_)

            if ((x - attack.x) ** 2 + (y - attack.y) ** 2) ** 0.5 < 8 + attack.radius:
                if invulnframes <= 0:
                    if health > 0:
                        health -= 1
                        invulnframes = 45
                        sound = pygame.mixer.Sound("Assets\\Hit.mp3")
                        sound.set_volume(0.3)
                        sound.play()
                    else:
                        gamestate = "main menu"
                        mouse.state = "normal"
                        sound = pygame.mixer.Sound("Assets\\shidenbeatsmusic-no-luck-too-bad-disappointing-sound-effect-112943.mp3")
                        sound.set_volume(0.5)
                        sound.play()
                        highestlevel = 0
                        level = 0
                        attacks = []

            img = attack.sprite
            screen.blit(img, (attack.x - img.get_width() / 2, attack.y - img.get_height() / 2))
                    

        removed = 0
        for i in range(len(attacks)):
            i -= removed

            if attacks[i].killable:
                if attacks[i].x + img.get_width() / 2 < 0 or attacks[i].x - img.get_width() / 2 > 1440:
                    attacks.pop(i)
                    removed += 1

                elif attacks[i].x + img.get_width() / 2 < 0 or attacks[i].x - img.get_width() / 2 > 1440:
                    attacks.pop(i)
                    removed += 1


        for i in range(health):

            img = pygame.image.load("Assets\\Heart.png")
            screen.blit(img, (30 + 60 * i - img.get_width() / 2, 30 - img.get_height() / 2))
                    

            
        img = pygame.image.load("Assets\\Dot Mouse.png")
        screen.blit(img, (x - img.get_width() / 2, y - img.get_height() / 2))



    if gamestate == "win":
        if not setup:
            transitiontimer = 0
            setup = True

        if transitiontimer > 180:
            transitionfrom = "win"
            transitioning = True
            transitiontimer = 0
            gamestate = "main menu"


        img = pygame.image.load("Assets\\You Win!.png")
        screen.blit(img, (720 - img.get_width() / 2, 405 - img.get_height() / 2))




    if pygame.mouse.get_pressed()[0] or pygame.mouse.get_pressed()[2]:
        mouse.tellclicked()


    mouse.tick()
    screen.blit(mouse.sprite, (mouse.x + mouse.offset[0] - mouse.sprite.get_width() / 2, mouse.y + mouse.offset[1] - mouse.sprite.get_height() / 2))
    
    if transitioning:
        transitiontimer += 1
    

    pygame.display.flip()  # Update the screen



    clock.tick(60)  # Cap the frame rate to 60 FPS
