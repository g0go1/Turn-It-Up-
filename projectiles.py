import pygame
import math



class orbiting:

    def __init__(self, x, y, radius, speed):
        self.x = x
        self.y = y
        self.radius = radius * 2
        self.d = ((x - 720) ** 2 + (y - 433) ** 2) ** 0.5

        self.speed = speed

        self.sprite = pygame.Surface((radius * 2, radius * 2))
        pygame.draw.circle(self.sprite, (178, 16, 48), (radius, radius), radius)
        pygame.draw.circle(self.sprite, (255, 255, 255), (radius, radius), max(radius - 4, 0))
        self.sprite.set_colorkey((0, 0, 0))
        self.sprite = pygame.transform.scale_by(self.sprite, 2)

        self.killable = False

    def tick(self, level):
        self.x += (self.y - 433) * self.speed * max(1, 1 + (level - 4) / 10)
        self.y -= (self.x - 720) * self.speed * max(1, 1 + (level - 4) / 10)

        magnitude = ((self.x - 720) ** 2 + (self.y - 433) ** 2) ** 0.5

        self.x = 720 + (self.x - 720) * self.d / magnitude
        self.y = 433 + (self.y - 433) * self.d / magnitude





class bullet:

    def __init__(self, x, y, dir, speed):
        self.x = x
        self.y = y
        self.radius = 11
        self.dir = dir
        self.speed = speed

        self.sprite = pygame.image.load("Assets\\Bullet.png")
        self.sprite = pygame.transform.rotate(self.sprite, self.dir * -57.2957795)

        self.killable = True

    def tick(self):
        self.x += math.cos(self.dir) * self.speed
        self.y += math.sin(self.dir) * self.speed



class turret:

    def __init__(self, x, y, dir, speed):
        self.x = x
        self.y = y
        self.radius = 14
        self.movedir = dir
        self.prevdir = 0
        self.speed = speed

        self.timer = 60
        self.spawn = []

        self.sprite = pygame.image.load("Assets\\Turret.png")

        self.killable = True

    def tick(self, playerpos):
        self.spawn = []

        self.x += math.cos(self.movedir) * self.speed
        self.y += math.sin(self.movedir) * self.speed

        self.aimdir = math.atan2(playerpos[1] - self.y, playerpos[0] - self.x)

        dirchange = self.aimdir - self.prevdir

        self.sprite = pygame.image.load("Assets\\Turret.png")
        self.sprite = pygame.transform.rotate(self.sprite, dirchange * -57.2957795)

        if self.timer <= 0:
            self.timer += 120
            self.spawn.append(bullet(self.x, self.y, self.aimdir, 5))
        else:
            self.timer -= 1