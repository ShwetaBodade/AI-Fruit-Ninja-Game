import random
import cv2


class Particle:

    def __init__(self, x, y):

        self.x = x
        self.y = y

        self.size = random.randint(4, 10)

        self.speed_x = random.randint(-8, 8)
        self.speed_y = random.randint(-8, 8)

        self.life = 30

    def update(self):

        self.x += self.speed_x
        self.y += self.speed_y

        self.life -= 1

        self.size = max(1, self.size - 0.2)

    def draw(self, img):

        cv2.circle(
            img,
            (int(self.x), int(self.y)),
            int(self.size),
            (0, 255, 255),
            -1
        )
