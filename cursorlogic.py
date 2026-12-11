import pygame
import math

class cursor:

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.targetpos = (x, y)
        self.diff = (0, 0)

        self.size = 5
        self.targetsize = 1

        self.clicked = False

        self.state = "normal"
        self.spritepath = "Assets\\Mouse.png"
        self.sprite = pygame.transform.scale_by(pygame.image.load(self.spritepath), self.size)
        self.offset = (0, 0)

    def tellhovering(self):
        self.state = "hovering"

    def tellclicked(self):
        self.clicked = True

    def tick(self):
        self.diff = (self.x - self.targetpos[0], self.y - self.targetpos[1])

        if self.state != "dodging":
            self.x -= round(self.diff[0] * 0.4)
            self.y -= round(self.diff[1] * 0.4)

        if self.state == "normal":
            self.targetsize = 1
            self.spritepath = "Assets\\Mouse.png"
            self.offset = (11, 30)

        elif self.state == "hovering":
            self.targetsize = 1.3
            self.state = "normal"
            self.spritepath = "Assets\\Mouse.png"
            self.offset = (11, 30)

        elif self.state == "dodging":
            self.targetsize = 1
            self.spritepath = "Assets\\Mini Mouse.png"
            self.offset = (0, 0)


            self.x -= min(round(self.diff[0] * 0.4), 50)
            self.y -= min(round(self.diff[1] * 0.4), 50)

        if self.clicked:
            self.targetsize /= 1.3
            self.clicked = False

        self.size -= (self.size - self.targetsize) * 0.15

        self.sprite = pygame.transform.scale_by(pygame.image.load(self.spritepath), self.size)

        if self.state != "dodging":
            dir = (math.atan2(- self.diff[0], self.diff[1]) * -57.2958) * 0.04

            magnitude = (self.diff[0] ** 2 + self.diff[1] ** 2) ** 0.5
            cappedmagnitude = (5 - 400 / (magnitude + 80)) ** 2

            if magnitude >= 2:
                self.sprite = pygame.transform.rotate(self.sprite, dir * cappedmagnitude)