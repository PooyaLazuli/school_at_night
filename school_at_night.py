import pygame as py
import math
import random

NASA = int(input('کنترل با چه دکمه‌ای؟ (1=جهت‌ها | 2=WSAD): '))

# راه‌اندازی Pygame
py.init()
py.mixer.init()

# موزیک بک‌گراند
py.mixer.music.load("bluee.wav")
py.mixer.music.play(-1)

# تنظیم صفحه
screen_width, screen_height = 1280, 720
screen = py.display.set_mode((screen_width, screen_height))
py.display.set_caption('.::SAN::.')
icon = py.image.load('icon.png')
py.display.set_icon(icon)

# رنگ‌ها
GREEN = (0, 204, 0)

# بارگذاری نقشه
map_img = py.image.load('map.png')
map_width, map_height = map_img.get_size()

# پلیر
player_img = py.image.load('player.png')
player_x = map_width // 2
player_y = map_height // 2
player_speed = 2
player_angle = 0

# دوربین
camera_x, camera_y = 0, 0

# گلوله‌ها
bullets = []
bullet_speed = 10

# زامبی‌ها
zombies = []
zombie_speed = 0.5

# چهار نقطه اسپان (خودت می‌تونی تغییر بدی)
spawn_points = [
    (100, 100),
    (map_width // 100, 100),
    (100, map_height - 100),
    (map_width - 100, map_height - 100)
]

# تایمر اسپان
SPAWN_EVENT = py.USEREVENT + 1
py.time.set_timer(SPAWN_EVENT, 3000)  # هر ۳ ثانیه یک زامبی

# حلقه بازی
clock = py.time.Clock()
run = True
while run:
    clock.tick(60)

    for event in py.event.get():
        if event.type == py.QUIT:
            run = False
        if event.type == py.MOUSEBUTTONDOWN and event.button == 1:
            mouse_x, mouse_y = py.mouse.get_pos()
            rel_x, rel_y = mouse_x - screen_width // 2, mouse_y - screen_height // 2
            angle = math.atan2(-rel_y, rel_x)
            bullets.append({"x": player_x, "y": player_y, "angle": angle})

        if event.type == SPAWN_EVENT:  # اسپان زامبی جدید
            sp = random.choice(spawn_points)
            zombies.append({"x": sp[0], "y": sp[1], "angle": 0})

    # حرکت پلیر
    keys = py.key.get_pressed()
    new_x, new_y = player_x, player_y
    if keys[py.K_ESCAPE]:
        run = False

    if NASA == 1:
        if keys[py.K_LEFT]:
            new_x -= player_speed
        if keys[py.K_RIGHT]:
            new_x += player_speed
        if keys[py.K_UP]:
            new_y -= player_speed
        if keys[py.K_DOWN]:
            new_y += player_speed
    elif NASA == 2:
        if keys[py.K_a]:
            new_x -= player_speed
        if keys[py.K_d]:
            new_x += player_speed
        if keys[py.K_w]:
            new_y -= player_speed
        if keys[py.K_s]:
            new_y += player_speed

    # بروزرسانی موقعیت پلیر
    player_x, player_y = new_x, new_y

    # دوربین
    camera_x = player_x - screen_width // 2
    camera_y = player_y - screen_height // 2
    camera_x = max(0, min(camera_x, map_width - screen_width))
    camera_y = max(0, min(camera_y, map_height - screen_height))

    # زاویه پلیر
    mouse_x, mouse_y = py.mouse.get_pos()
    rel_x, rel_y = mouse_x - screen_width // 2, mouse_y - screen_height // 2
    player_angle = math.degrees(math.atan2(rel_y, rel_x))
    rotated_player_img = py.transform.rotate(player_img, -player_angle)

    # حرکت گلوله‌ها
    for bullet in bullets[:]:
        bullet["x"] += bullet_speed * math.cos(bullet["angle"])
        bullet["y"] -= bullet_speed * math.sin(bullet["angle"])
        if bullet["x"] < 0 or bullet["x"] > map_width or bullet["y"] < 0 or bullet["y"] > map_height:
            bullets.remove(bullet)

    # حرکت زامبی‌ها
    for zombie in zombies[:]:
        rel_x, rel_y = player_x - zombie["x"], player_y - zombie["y"]
        zombie["angle"] = math.atan2(rel_y, rel_x)
        zombie["x"] += zombie_speed * math.cos(zombie["angle"])
        zombie["y"] += zombie_speed * math.sin(zombie["angle"])

        # برخورد گلوله
        zombie_rect = py.Rect(zombie["x"], zombie["y"], 30, 30)
        for bullet in bullets[:]:
            bullet_rect = py.Rect(bullet["x"], bullet["y"], 10, 10)
            if zombie_rect.colliderect(bullet_rect):
                zombies.remove(zombie)
                bullets.remove(bullet)
                break

    # رسم
    screen.fill(GREEN)
    screen.blit(map_img, (-camera_x, -camera_y))

    # پلیر
    screen.blit(rotated_player_img,
                (screen_width // 2 - rotated_player_img.get_width() // 2,
                 screen_height // 2 - rotated_player_img.get_height() // 2))

    # گلوله‌ها
    for bullet in bullets:
        bullet_screen_x = bullet["x"] - camera_x
        bullet_screen_y = bullet["y"] - camera_y
        py.draw.circle(screen, (255, 255, 0), (int(bullet_screen_x), int(bullet_screen_y)), 5)

    # زامبی‌ها
    for zombie in zombies:
        zombie_screen_x = zombie["x"] - camera_x
        zombie_screen_y = zombie["y"] - camera_y
        py.draw.circle(screen, (255, 0, 0), (int(zombie_screen_x), int(zombie_screen_y)), 15)

    py.display.update()

py.quit()
