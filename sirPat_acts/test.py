import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("UDP Bus Game")
clock = pygame.time.Clock()

# --- Draw a bus frame onto a surface ---
def make_bus(w, h):
    surf = pygame.Surface((w, h), pygame.SRCALPHA)
    B = "#5BC8E8"; D = "#3A9BBF"; W = "#AED6F1"; K = "#333333"
    GR = "#888888"; WH = "#FFFFFF"; HL = "#FFFACD"

    def c(hex):
        return tuple(int(hex[i:i+2],16) for i in (1,3,5))

    # roof
    pygame.draw.rect(surf, c(D),  (4, 0, w-8, 6))
    # body
    pygame.draw.rect(surf, c(B),  (0, 6, w, h-30))
    # white stripe
    stripe_y = 6 + (h-36)//2 + 6
    pygame.draw.rect(surf, c(WH), (0, stripe_y, w, 8))
    # 4 windows
    win_w = (w - 20 - 20) // 4 - 4
    for i in range(4):
        wx = 8 + i*(win_w+4)
        pygame.draw.rect(surf, c(W),  (wx, 10, win_w, stripe_y-14))
        pygame.draw.rect(surf, c(D),  (wx, 10, win_w, 3))
    # front face
    pygame.draw.rect(surf, c(D),  (w-14, 6, 14, h-30))
    # headlight
    pygame.draw.rect(surf, c(HL), (w-12, 14, 8, 7))
    # grill
    pygame.draw.rect(surf, c(GR), (w-12, 24, 8, h-56))
    for gi in range(3):
        pygame.draw.rect(surf, c("#555555"), (w-11, 26+gi*5, 6, 2))
    # underbody
    pygame.draw.rect(surf, c(D),  (0, h-24, w, 6))
    # wheels
    for wx in [12, w-44]:
        pygame.draw.rect(surf, c(K),    (wx,   h-20, 32, 20))
        pygame.draw.rect(surf, c(GR),   (wx+4, h-18, 24, 16))
        pygame.draw.rect(surf, c(K),    (wx+9, h-14, 14, 12))
        pygame.draw.rect(surf, c("#999999"), (wx+12, h-12, 8, 8))
    return surf

# --- Build 3 frames ---
frame_normal  = make_bus(160, 90)
frame_jump    = make_bus(148, 110)   # taller
frame_land    = make_bus(176, 74)    # wider, squished

frames = [frame_normal, frame_jump, frame_land]

GROUND_Y = 300
BUS_FLOOR = GROUND_Y - frame_normal.get_height()

bus_x  = 80
bus_y  = float(BUS_FLOOR)
vel_y  = 0.0
on_ground = True
GRAVITY   = 0.7
JUMP_VEL  = -15

scroll = 0

while True:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
                if on_ground:
                    vel_y = JUMP_VEL
                    on_ground = False

    vel_y += GRAVITY
    bus_y += vel_y
    if bus_y >= BUS_FLOOR:
        bus_y = BUS_FLOOR
        vel_y = 0
        on_ground = True

    # Pick frame
    if not on_ground and vel_y < 0:
        frame = frame_jump      # going up
    elif not on_ground and vel_y > 6:
        frame = frame_land      # about to land
    else:
        frame = frame_normal

    scroll = (scroll - 4) % 800

    # Draw
    screen.fill((135, 206, 235))                                      # sky
    pygame.draw.rect(screen, (80,160,80),  (0, GROUND_Y, WIDTH, 100)) # grass
    pygame.draw.rect(screen, (60,60,60),   (0, GROUND_Y, WIDTH, 44))  # road
    for i in range(7):
        dx = (i*160 + scroll) % 900 - 100
        pygame.draw.rect(screen, (255,220,0), (dx, GROUND_Y+19, 100, 6))

    # Center frame on bus position
    bx = bus_x - (frame.get_width()  - frame_normal.get_width())  // 2
    by = int(bus_y) - (frame.get_height() - frame_normal.get_height())
    screen.blit(frame, (bx, by))

    # Hint
    font = pygame.font.SysFont("arial", 16)
    screen.blit(font.render("SPACE / W / UP to jump", True, (30,30,30)), (10,10))

    pygame.display.flip()