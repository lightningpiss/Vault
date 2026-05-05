import pygame
import sys
import random

pygame.init()
screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption("Bus Game")
clock = pygame.time.Clock()

# --- Load bus sprite sheet ---
sheet = pygame.image.load(r"C:\Users\allan\Documents\FInalBus.png").convert_alpha()

FRAME_W = 96
FRAME_H = 48
SCALE = 3

def get_frame(col, row):
    surf = pygame.Surface((FRAME_W, FRAME_H), pygame.SRCALPHA)
    surf.blit(sheet, (0, 0), (col * FRAME_W, row * FRAME_H, FRAME_W, FRAME_H))
    return pygame.transform.scale(surf, (FRAME_W * SCALE, FRAME_H * SCALE))

idle_frames  = [get_frame(col, 0) for col in range(3)]
drive_frames = [get_frame(col, 1) for col in range(3)]
bump_frames  = [get_frame(col, 2) for col in range(3)]

# --- Load car sprite sheet ---
car_sheet = pygame.image.load(r"C:\Users\allan\Downloads\kenney_pixel-vehicle-pack\Spritesheet\spritesheet_cars.png").convert_alpha()

# ✅ FIXED VALUES
CAR_W = 48
CAR_H = 24
CAR_SCALE = 3

def get_car(col, row):
    surf = pygame.Surface((CAR_W, CAR_H), pygame.SRCALPHA)
    surf.blit(car_sheet, (0, 0), (col * CAR_W, row * CAR_H, CAR_W, CAR_H))
    return pygame.transform.scale(surf, (CAR_W * CAR_SCALE, CAR_H * CAR_SCALE))

# ✅ FIXED EXTRACTION
cars = []
for row in range(8):
    for col in range(8):
        cars.append(get_car(col, row))

GROUND_Y = 320

# ✅ FIXED TRAFFIC (no lanes, grounded properly)
traffic = []
for i in range(8):
    traffic.append({
        "img": random.choice(cars),
        "x": random.randint(0, 800),
        "y": GROUND_Y - (CAR_H * CAR_SCALE) + 5,
        "speed": random.randint(3, 6)
    })

BUS_W = FRAME_W * SCALE
BUS_H = FRAME_H * SCALE

bus_x    = 80
bus_y    = float(GROUND_Y - BUS_H)
vel_y    = 0.0
vel_x    = 0.0
on_ground = True

GRAVITY  = 0.7
JUMP_VEL = -15
SPEED    = 5

scroll     = 0
anim_tick  = 0
anim_frame = 0

while True:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
                if on_ground:
                    vel_y = JUMP_VEL
                    on_ground = False

    keys = pygame.key.get_pressed()

    was_moving = vel_x != 0

    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        vel_x = SPEED
    elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
        vel_x = -SPEED
    else:
        vel_x = 0

    moving = vel_x != 0 and on_ground

    vel_y += GRAVITY
    bus_y += vel_y

    floor = GROUND_Y - BUS_H
    if bus_y >= floor:
        bus_y = floor
        vel_y = 0
        on_ground = True

    bus_x += vel_x
    bus_x = max(0, min(800 - BUS_W, bus_x))

    scroll -= 3 + int(vel_x)

    # --- Update traffic ---
    for car in traffic:
        car["x"] -= car["speed"]

        if car["x"] < -150:
            car["x"] = 800 + random.randint(50, 200)
            car["y"] = GROUND_Y - (CAR_H * CAR_SCALE) + 5
            car["img"] = random.choice(cars)

    # Animate bus
    anim_tick += 1
    if anim_tick % 8 == 0:
        anim_frame = (anim_frame + 1) % 3

    if not on_ground:
        frame = bump_frames[anim_frame]
    elif moving:
        frame = drive_frames[anim_frame]
    else:
        frame = idle_frames[anim_frame]

    # --- Draw ---
    screen.fill((135, 206, 235))

    pygame.draw.rect(screen, (80, 160, 80), (0, GROUND_Y, 800, 80))
    pygame.draw.rect(screen, (60, 60, 60),  (0, GROUND_Y, 800, 40))

    for i in range(8):
        x = (i * 160 + scroll) % 900 - 100
        pygame.draw.rect(screen, (255, 220, 0), (x, GROUND_Y + 17, 100, 6))

    # draw traffic
    for car in traffic:
        screen.blit(car["img"], (car["x"], car["y"]))

    screen.blit(frame, (bus_x, int(bus_y)))

    pygame.display.flip()