import pygame
import sys
import os
import math

# ── Init ──────────────────────────────────────────────────────────────────────
pygame.init()

WIDTH, HEIGHT = 900, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Scene")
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
PNG_NAME   = "CarsV3.png"
PNG_PATH   = os.path.join(SCRIPT_DIR, PNG_NAME)

if not os.path.exists(PNG_PATH):
    print(f"  '{PNG_NAME}' not found next to this script.")
    print(f"   Put it here: {PNG_PATH}")
    pygame.quit()
    sys.exit(1)

# ── Auto-trim transparent padding ─────────────────────────────────────────────
def trim_transparent(surf):
    w, h = surf.get_size()
    min_x, min_y = w, h
    max_x, max_y = 0, 0
    found = False
    for y in range(h):
        for x in range(w):
            if surf.get_at((x, y))[3] > 10:
                if x < min_x: min_x = x
                if y < min_y: min_y = y
                if x > max_x: max_x = x
                if y > max_y: max_y = y
                found = True
    if not found:
        return surf
    crop   = pygame.Rect(min_x, min_y, max_x - min_x + 1, max_y - min_y + 1)
    result = pygame.Surface(crop.size, pygame.SRCALPHA)
    result.blit(surf, (0, 0), crop)
    return result

full_sheet = pygame.image.load(PNG_PATH).convert_alpha()
sw, sh = full_sheet.get_size()
print(f"Sprite sheet size: {sw}x{sh}")

NUM_FRAMES = 3
frame_w    = sw // NUM_FRAMES   # width of each frame in sheet

# ── Slice all 3 frames, trim each one, scale to same size ────────────────────
TARGET_H = 80
frames   = []

for i in range(NUM_FRAMES):
    # Slice frame i from sheet
    raw = pygame.Surface((frame_w, sh), pygame.SRCALPHA)
    raw.blit(full_sheet, (0, 0), pygame.Rect(i * frame_w, 0, frame_w, sh))

    # Trim transparent padding
    trimmed = trim_transparent(raw)
    tw, th  = trimmed.get_size()

    # Scale to target height
    scale_f = TARGET_H / th
    scaled  = pygame.transform.smoothscale(trimmed, (int(tw * scale_f), TARGET_H))
    frames.append(scaled)
    print(f"Frame {i}: trimmed={trimmed.get_size()} → scaled={scaled.get_size()}")

# Use frame 0 dimensions as the car size (all frames should match)
CAR_W, CAR_H = frames[0].get_size()

# ── Animation state ───────────────────────────────────────────────────────────
frame_index    = 0
frame_timer    = 0.0
# Speed of animation: faster car = faster wheel spin
# At max speed (18) we want ~12 fps of sprite animation
def get_anim_fps(spd):
    return max(2.0, spd * 0.8)

# ── Scene layout ──────────────────────────────────────────────────────────────
road_y     = int(HEIGHT * 0.65)
car_x      = WIDTH // 2 - CAR_W // 2
car_y_base = road_y - CAR_H

lane_scroll  = 0.0
tree_scroll  = 0.0
cloud_scroll = 0.0
t            = 0.0

clouds = [
    {"x": 120, "y": 60,  "r": 40},
    {"x": 380, "y": 40,  "r": 55},
    {"x": 680, "y": 75,  "r": 35},
    {"x": 820, "y": 50,  "r": 48},
]
trees = [{"x": x, "size": s}
         for x, s in [(60,38),(200,30),(340,42),(520,35),(700,40),(850,33)]]

speed     = 5.0
car_speed = 0.0
DRIFT_MAX = 3.0
wobble    = 0.0

# ── Helpers ───────────────────────────────────────────────────────────────────
def draw_gradient_rect(surf, top_col, bot_col, rect):
    x0, y0, rw, rh = rect
    for i in range(rh):
        f = i / max(rh - 1, 1)
        r = int(top_col[0] + f * (bot_col[0] - top_col[0]))
        g = int(top_col[1] + f * (bot_col[1] - top_col[1]))
        b = int(top_col[2] + f * (bot_col[2] - top_col[2]))
        pygame.draw.line(surf, (r, g, b), (x0, y0+i), (x0+rw-1, y0+i))

def draw_cloud(surf, cx, cy, r):
    for dx, dy, dr in [(0,0,1.0),(-r*.6,r*.2,.7),(r*.6,r*.2,.7),(0,-r*.4,.65)]:
        pygame.draw.circle(surf, (255,255,255), (int(cx+dx), int(cy+dy)), int(r*dr))

def draw_tree(surf, cx, ground, size):
    trunk_h = size // 2
    pygame.draw.rect(surf, TREE_TRUNK, (cx - size//6, ground - trunk_h, size//3, trunk_h))
    pygame.draw.polygon(surf, TREE_LEAF, [
        (cx,           ground - trunk_h - size),
        (cx - size//2, ground - trunk_h),
        (cx + size//2, ground - trunk_h),
    ])

def draw_mountains(surf, horizon):
    peaks = [(0,120),(150,60),(320,100),(500,55),(670,90),(900,70),(900,120)]
    pts   = [(x, horizon - h) for x, h in peaks] + [(900, horizon), (0, horizon)]
    pygame.draw.polygon(surf, MOUNTAIN, pts)

# ── Main loop ─────────────────────────────────────────────────────────────────
running = True
while running:
    dt = clock.tick(FPS) / 1000.0

    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    if keys[pygame.K_UP]    or keys[pygame.K_w]: speed = min(speed + 0.3, 18)
    if keys[pygame.K_DOWN]  or keys[pygame.K_s]: speed = max(speed - 0.3, 1)
    if keys[pygame.K_LEFT]  or keys[pygame.K_a]: car_speed = max(car_speed - 0.5, -DRIFT_MAX)
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]: car_speed = min(car_speed + 0.5,  DRIFT_MAX)
    else: car_speed *= 0.92

    car_x += car_speed
    car_x  = max(30, min(WIDTH - CAR_W - 30, car_x))

    # ── Advance sprite frame based on speed ───────────────────────────────────
    anim_fps   = get_anim_fps(speed)
    frame_timer += dt
    if frame_timer >= 1.0 / anim_fps:
        frame_timer  = 0.0
        frame_index  = (frame_index + 1) % NUM_FRAMES

    # Current frame to draw
    car_img = frames[frame_index]

    lane_scroll  = (lane_scroll  + speed)       % 80
    tree_scroll  = (tree_scroll  + speed * 0.4) % WIDTH
    cloud_scroll = (cloud_scroll + 0.3)         % (WIDTH + 200)
    t           += dt * speed * 0.4
    wobble       = math.sin(t * 6) * (speed / 18) * 2

    horizon = road_y - 30

    draw_gradient_rect(screen, SKY_TOP, SKY_BOT, (0, 0, WIDTH, horizon))
    pygame.draw.circle(screen, SUN_COLOR, (WIDTH - 100, 70), 45)

    for c in clouds:
        cx = (c["x"] - cloud_scroll) % (WIDTH + 200) - 100
        draw_cloud(screen, cx, c["y"], c["r"])

    draw_mountains(screen, horizon)
    pygame.draw.rect(screen, GROUND_COLOR, (0, horizon, WIDTH, road_y - horizon))

    for tr in trees:
        tx = (tr["x"] - int(tree_scroll * 0.6)) % WIDTH
        draw_tree(screen, tx, road_y - 4, tr["size"])

    pygame.draw.rect(screen, ROAD_COLOR, (0, road_y, WIDTH, HEIGHT - road_y))
    pygame.draw.line(screen, (200,200,0), (0, road_y + 2), (WIDTH, road_y + 2), 3)
    pygame.draw.line(screen, (200,200,0), (0, HEIGHT - 3), (WIDTH, HEIGHT - 3), 3)

    lane_y = road_y + (HEIGHT - road_y) // 2
    dash_len, gap_len = 50, 30
    seg    = dash_len + gap_len
    offset = int(lane_scroll) % seg
    x = -seg + offset
    while x < WIDTH + seg:
        x1 = max(0, x)
        x2 = min(WIDTH, x + dash_len)
        if x2 > x1:
            pygame.draw.line(screen, LANE_COLOR, (x1, lane_y), (x2, lane_y), 4)
        x += seg

    pygame.draw.ellipse(screen, (20, 20, 20),
                        (int(car_x + CAR_W*0.1), road_y + 3, int(CAR_W*0.8), 8))

    car_y = int(car_y_base + wobble)
    screen.blit(car_img, (car_x, car_y))

    # HUD
    font = pygame.font.SysFont("monospace", 18, bold=True)
    screen.blit(font.render(f"SPEED: {int(speed * 10)} km/h  |  FRAME: {frame_index+1}/{NUM_FRAMES}",
                            True, (255,255,255)), (14, 12))
    screen.blit(font.render("arrow keys / WASD  |  ESC quit", True, (200,200,200)),
                (14, HEIGHT - 28))

    pygame.display.flip()

pygame.quit()
sys.exit()