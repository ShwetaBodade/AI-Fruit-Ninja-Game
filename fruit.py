import random
import cv2

from settings import *


class Fruit:

    def __init__(self, image, is_bomb=False):
        self.active = True

        self.sliced = False

        self.slice_timer = 0

        self.x = random.randint(100, WIDTH - 100)
        self.y = HEIGHT + 100

        self.speed = random.randint(7, 11)

        self.image = image

        self.is_bomb = is_bomb

        self.active = True

    def move(self):

        if self.sliced:

            self.slice_timer -= 1

            self.y += 10

            return

        self.y -= self.speed

        if self.y < -100:
            self.reset()

    def draw(self, img):

        img_h, img_w = self.image.shape[:2]

        x1 = int(self.x - img_w / 2)
        y1 = int(self.y - img_h / 2)

        x2 = x1 + img_w
        y2 = y1 + img_h

        if x1 < 0 or y1 < 0 or x2 > img.shape[1] or y2 > img.shape[0]:
            return

        roi = img[y1:y2, x1:x2]

        if self.image.shape[2] == 4:

            alpha = self.image[:, :, 3] / 255.0

            for c in range(3):

                roi[:, :, c] = (
                alpha * self.image[:, :, c] +
                (1 - alpha) * roi[:, :, c]
                )

        else:

            roi[:] = self.image[:, :, :3]

    def reset(self):

        self.x = random.randint(100, WIDTH - 100)

        self.y = HEIGHT + random.randint(50, 300)

        self.speed = random.randint(7, 11)
