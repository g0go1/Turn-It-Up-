import projectiles
import random
import math

class ai:

    def __init__(self):
        self.wallspawnsleft = 5
        self.walltimer = 0

        self.bullettimer = 0

        self.spawnedfastwall = False

        self.turrettimer = 0
        self.turretangle = math.pi / 4

        self.attacks = []

    def tick(self, playerpos, level):

        self.attacks = []
        

        if self.wallspawnsleft > 0 and self.walltimer <= 0:

            if random.randint(1, 3) == 3:
                num = 1
            elif random.randint(1, 2) == 2:
                num = 2
            else:
                num = 3

            if num != 1:
                self.attacks.append(projectiles.orbiting(720, 623, 20, 1 / 75))
            if num != 2:
                self.attacks.append(projectiles.orbiting(720, 699, 20, 1 / 75))
            if num != 3:
                self.attacks.append(projectiles.orbiting(720, 775, 20, 1 / 75))

            self.attacks.append(projectiles.orbiting(720, 851, 20, 1 / 75))

            self.wallspawnsleft -= 1
            self.walltimer += 468 / 5
        else:
            self.walltimer -= 1



        if math.floor(level) >= 1:

            if self.bullettimer <= 0:
                
                self.attacks.append(projectiles.bullet(720, 433, math.atan2(playerpos[1] - 344, playerpos[0] - 720), 5))
                self.bullettimer = 95 - math.floor(level) * 5
            else:
                self.bullettimer -= 1


        if math.floor(level) >= 3:

            if not self.spawnedfastwall:
                self.attacks.append(projectiles.orbiting(720, 699, 20, 1 / 50))
                self.attacks.append(projectiles.orbiting(720, 775, 20, 1 / 50))

                self.spawnedfastwall = True


        if math.floor(level) >= 5:

            if self.turrettimer <= 0:

                self.attacks.append(projectiles.turret(720, 433, self.turretangle, 3))
                self.turretangle += math.pi / 2
                self.turrettimer = 180
            else:
                self.turrettimer -= 1