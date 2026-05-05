import pygame
import sys
import os
import math

# ── Init ──────────────────────────────────────────────────────────────────────
pygame.init()

WIDTH, HEIGHT = 900, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🚗 Car Racing Scene")
clock = pygame.time.Clock()
FPS = 60

# ── Colors ────────────────────────────────────────────────────────────────────
SKY_TOP      = (135, 206, 250)
SKY_BOT      = (255, 220, 130)
SUN_COLOR    = (255, 240, 80)
GROUND_COLOR = (80, 160, 60)
ROAD_COLOR   = (60, 60, 60)
LANE_COLOR   = (240, 240, 240)
MOUNTAIN     = (150, 110, 80)
TREE_TRUNK   = (100, 70, 40)
TREE_LEAF    = (34, 139, 34)

# ── Load car PNG ──────────────────────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PNG_NAME   = "carsV2full.png"
PNG_PATH   = os.path.join(SCRIPT_DIR, PNG_NAME)

if not os.path.exists(PNG_PATH):
    print(f"⚠  '{PNG_NAME}' not found next to this script.")
    print(f"   Put it here: {PNG_PATH}")
    pygame.quit()
    sys.exit(1)

full_sheet = pygame.image.load(PNG_PATH).convert_alpha()
sw, sh = full_sheet.get_size()

# The sprite sheet has 3 cars side-by-side – crop the first one
car_w = sw // 3
car_rect_src = pygame.Rect(0, 0, car_w, sh)
car_raw = full_sheet.subsurface(car_rect_src)

# Scale car to a nice road size
TARGET_H = 90
scale_f  = TARGET_H / sh
car_img  = pygame.transform.smoothscale(
    car_raw, (int(car_w * scale_f), TARGET_H)
)
CAR_W, CAR_H = car_img.get_size()

# ── Scrolling state ───────────────────────────────────────────────────────────
road_y      = int(HEIGHT * 0.65)   # where road starts
lane_scroll = 0.0
tree_scroll = 0.0
cloud_scroll= 0.0

# Car bounce - sit ON the road surface
car_x  = WIDTH // 2 - CAR_W // 2
car_y_base = road_y - CAR_H + 2   # wheels touching road top
t      = 0.0

# Clouds
clouds = [
    {"x": 120, "y": 60,  "r": 40},
    {"x": 380, "y": 40,  "r": 55},
    {"x": 680, "y": 75,  "r": 35},
    {"x": 820, "y": 50,  "r": 48},
]

# Trees (x, size)
trees = [
    {"x": x, "size": s}
    for x, s in [(60,38),(200,30),(340,42),(520,35),(700,40),(850,33)]
]

speed     = 5.0          # pixels/frame for road scroll
car_speed = 0.0          # horizontal drift
DRIFT_MAX = 3.0
wobble    = 0.0

# ── Helper – gradient rect ────────────────────────────────────────────────────
def draw_gradient_rect(surf, top_col, bot_col, rect):
    x0, y0, rw, rh = rect
    for i in range(rh):
        f  = i / max(rh - 1, 1)
        r  = int(top_col[0] + f * (bot_col[0] - top_col[0]))
        g  = int(top_col[1] + f * (bot_col[1] - top_col[1]))
        b  = int(top_col[2] + f * (bot_col[2] - top_col[2]))
        pygame.draw.line(surf, (r, g, b), (x0, y0 + i), (x0 + rw - 1, y0 + i))

# ── Helper – draw a cloud puff ────────────────────────────────────────────────
def draw_cloud(surf, cx, cy, r):
    for dx, dy, dr in [(0,0,1.0),(-r*.6,r*.2,.7),(r*.6,r*.2,.7),(0,-r*.4,.65)]:
        pygame.draw.circle(surf, (255,255,255), (int(cx+dx), int(cy+dy)), int(r*dr))

# ── Helper – draw a tree ─────────────────────────────────────────────────────
def draw_tree(surf, cx, ground, size):
    trunk_h = size // 2
    pygame.draw.rect(surf, TREE_TRUNK,
                     (cx - size//6, ground - trunk_h, size//3, trunk_h))
    pygame.draw.polygon(surf, TREE_LEAF, [
        (cx,              ground - trunk_h - size),
        (cx - size//2,    ground - trunk_h),
        (cx + size//2,    ground - trunk_h),
    ])

# ── Helper – draw mountains ───────────────────────────────────────────────────
def draw_mountains(surf, horizon):
    peaks = [(0,120),(150,60),(320,100),(500,55),(670,90),(900,70),(900,120)]
    pts = [(x, horizon - h) for x, h in peaks] + [(900, horizon), (0, horizon)]
    pygame.draw.polygon(surf, MOUNTAIN, pts)

# ── Main loop ─────────────────────────────────────────────────────────────────
running = True
while running:
    dt = clock.tick(FPS) / 1000.0

    # ── Events ────────────────────────────────────────────────────────────────
    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    # Speed control
    if keys[pygame.K_UP]   or keys[pygame.K_w]: speed = min(speed + 0.3, 18)
    if keys[pygame.K_DOWN] or keys[pygame.K_s]: speed = max(speed - 0.3, 1)
    if keys[pygame.K_LEFT] or keys[pygame.K_a]: car_speed = max(car_speed - 0.5, -DRIFT_MAX)
    if keys[pygame.K_RIGHT]or keys[pygame.K_d]: car_speed = min(car_speed + 0.5,  DRIFT_MAX)
    else: car_speed *= 0.92   # friction

    car_x += car_speed
    car_x = max(30, min(WIDTH - CAR_W - 30, car_x))

    # Scroll
    lane_scroll  = (lane_scroll  + speed)    % 80
    tree_scroll  = (tree_scroll  + speed * 0.4) % WIDTH
    cloud_scroll = (cloud_scroll + 0.3)      % (WIDTH + 200)

    t += dt * speed * 0.4
    wobble = math.sin(t * 6) * (speed / 18) * 3   # bounce with speed

    # ── Draw ─────────────────────────────────────────────────────────────────
    horizon = road_y - 30

    # Sky gradient
    draw_gradient_rect(screen, SKY_TOP, SKY_BOT, (0, 0, WIDTH, horizon))

    # Sun
    pygame.draw.circle(screen, SUN_COLOR, (WIDTH - 100, 70), 45)

    # Clouds (scrolling)
    for c in clouds:
        cx = (c["x"] - cloud_scroll) % (WIDTH + 200) - 100
        draw_cloud(screen, cx, c["y"], c["r"])

    # Mountains
    draw_mountains(screen, horizon)

    # Ground strip
    pygame.draw.rect(screen, GROUND_COLOR, (0, horizon, WIDTH, road_y - horizon))

    # Trees (parallax, on grass strip before road)
    tree_ground = road_y - 2
    for tr in trees:
        tx = (tr["x"] - int(tree_scroll * 0.6)) % WIDTH
        draw_tree(screen, tx, tree_ground, tr["size"])

    # Road
    pygame.draw.rect(screen, ROAD_COLOR, (0, road_y, WIDTH, HEIGHT - road_y))

    # Road edge lines
    pygame.draw.line(screen, (200,200,0), (0, road_y+2), (WIDTH, road_y+2), 3)
    pygame.draw.line(screen, (200,200,0), (0, HEIGHT-3), (WIDTH, HEIGHT-3), 3)

    # Dashed lane lines
    lane_y = road_y + (HEIGHT - road_y) // 2
    dash_len, gap_len = 50, 30
    seg = dash_len + gap_len
    offset = int(lane_scroll) % seg
    x = -seg + offset
    while x < WIDTH + seg:
        x1 = max(0, x)
        x2 = min(WIDTH, x + dash_len)
        if x2 > x1:
            pygame.draw.line(screen, LANE_COLOR, (x1, lane_y), (x2, lane_y), 4)
        x += seg

    # Car shadow
    shadow_y = road_y + 2
    pygame.draw.ellipse(screen, (20, 20, 20),
                        (car_x + 8, shadow_y, CAR_W - 16, 8))

    # Car (with vertical bounce wobble)
    car_y = int(car_y_base + wobble)
    screen.blit(car_img, (car_x, car_y))

    # HUD
    font = pygame.font.SysFont("monospace", 18, bold=True)
    spd_surf = font.render(f"SPEED: {int(speed * 10)} km/h", True, (255,255,255))
    screen.blit(spd_surf, (14, 12))
    ctrl_surf = font.render("↑↓ speed  ←→ steer  ESC quit", True, (200,200,200))
    screen.blit(ctrl_surf, (14, HEIGHT - 28))

    pygame.display.flip()

pygame.quit()
sys.exit()