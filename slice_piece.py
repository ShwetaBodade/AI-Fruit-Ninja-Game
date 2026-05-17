import cv2


class SlicePiece:

    def __init__(self, image, x, y, direction):

        self.image = image

        self.x = x
        self.y = y

        self.direction = direction

        self.speed_y = -5

        self.gravity = 0.5

        self.life = 30

    def update(self):

        if self.direction == "left":
            self.x -= 8

        else:
            self.x += 8

        self.speed_y += self.gravity

        self.y += self.speed_y

        self.life -= 1

    def draw(self, img):

        h, w = self.image.shape[:2]

        x1 = int(self.x - w / 2)
        y1 = int(self.y - h / 2)

        x2 = x1 + w
        y2 = y1 + h

        if x1 < 0 or y1 < 0 or x2 > img.shape[1] or y2 > img.shape[0]:
            return

        roi = img[y1:y2, x1:x2]

    # If image has alpha channel
        if self.image.shape[2] == 4:

            alpha = self.image[:, :, 3] / 255.0

            for c in range(3):

                roi[:, :, c] = (
                alpha * self.image[:, :, c] +
                (1 - alpha) * roi[:, :, c]
                )

    # If image has only RGB
        else:

            roi[:] = self.image[:, :, :3]