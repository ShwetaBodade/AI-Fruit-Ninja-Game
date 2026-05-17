import cv2
import random
import pygame

from hand_tracking import HandTracker
from fruit import Fruit
from utils import calculate_distance
from settings import *
from particle import Particle
from slice_piece import SlicePiece

pygame.init()
pygame.mixer.init()

slice_sound = pygame.mixer.Sound("assets/sounds/slice.wav")
bomb_sound = pygame.mixer.Sound("assets/sounds/bomb.wav")
gameover_sound = pygame.mixer.Sound("assets/sounds/gameover.wav")

cap = cv2.VideoCapture(0)

cap.set(3, WIDTH)
cap.set(4, HEIGHT)

tracker = HandTracker()
apple_img = cv2.imread("assets/fruits/apple.png")
orange_img = cv2.imread("assets/fruits/orange.png")
banana_img = cv2.imread("assets/fruits/banana.png")
watermelon_img = cv2.imread("assets/fruits/watermelon.png")

bomb_img = cv2.imread("assets/bomb/bomb.png")

apple_img = cv2.resize(apple_img, (80, 80))
orange_img = cv2.resize(orange_img, (80, 80))
banana_img = cv2.resize(banana_img, (80, 80))
watermelon_img = cv2.resize(watermelon_img, (80, 80))

bomb_img = cv2.resize(bomb_img, (90, 90))

fruit_images = [
    apple_img,
    orange_img,
    banana_img,
    watermelon_img
]

fruits = [

    Fruit(random.choice(fruit_images))

    for _ in range(10)
]
for i in range(MAX_FRUITS):

    img = random.choice(fruit_images)

    fruits.append(Fruit(img))

bomb = Fruit(bomb_img, True)

score = 0

trail_points = []

particles = []

slice_pieces = []

game_over = False

while True:

    success, img = cap.read()

    img = cv2.flip(img, 1)

    img, finger = tracker.detect_hands(img)

    if not game_over:

        for fruit in fruits:
            fruit.move()

            fruit.draw(img)

            if fruit.sliced and fruit.slice_timer <= 0:

                fruit.sliced = False

                fruit.reset()

            if finger:

                trail_points.append(finger)

                if len(trail_points) > 15:
                    trail_points.pop(0)

                fx, fy = finger

                distance = calculate_distance(
                    fx,
                    fy,
                    fruit.x,
                    fruit.y
                )

                if distance < SLICE_DISTANCE:

                    slice_sound.play()

                    score += 1

                    for i in range(20):

                        particles.append(
                            Particle(fruit.x, fruit.y)
                        )

                    h, w = fruit.image.shape[:2]

                    left_half = fruit.image[:, :w//2]

                    right_half = fruit.image[:, w//2:]

                    slice_pieces.append(
                        SlicePiece(
                            left_half,
                            fruit.x - 20,
                            fruit.y,
                            "left"
                        )
                    )

                    slice_pieces.append(
                        SlicePiece(
                            right_half,
                            fruit.x + 20,
                            fruit.y,
                            "right"
                        )
                    )

                    fruit.reset()
    
        bomb.move()

        bomb.draw(img)

        if finger:

            fx, fy = finger

            bomb_distance = calculate_distance(
                fx,
                fy,
                bomb.x,
                bomb.y
            )

            if bomb_distance < SLICE_DISTANCE:

                bomb_sound.play()

                gameover_sound.play()

    
                game_over = True
    for particle in particles:

        particle.update()

        particle.draw(img)

    particles = [
        p for p in particles
        if p.life > 0
    ]
    for piece in slice_pieces:

        piece.update()

        piece.draw(img)

        slice_pieces = [
            p for p in slice_pieces
            if p.life > 0
        ]
    for i in range(1, len(trail_points)):

        cv2.line(
            img,
            trail_points[i - 1],
            trail_points[i],
            (255, 255, 0),
            5
        )

    cv2.putText(
        img,
        f"Score: {score}",
        (30, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    if game_over:

        cv2.putText(
            img,
            "GAME OVER",
            (450, 300),
            cv2.FONT_HERSHEY_SIMPLEX,
            2,
            (0, 0, 255),
            5
        )
        cv2.putText(
            img,
            "Press R to Restart",
            (420, 380),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            3
        )

    cv2.imshow(GAME_TITLE, img)

    key = cv2.waitKey(1)

    if key == ord('q') or key == 27:
        break

    if key == ord('r'):

        game_over = False

        score = 0

        bomb.reset()
        for fruit in fruits:
            fruit.reset()

cap.release()
cv2.destroyAllWindows()
cv2.waitKey(1)