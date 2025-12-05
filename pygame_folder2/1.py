import pygame
import sys
import random

pygame.init()
width = 1000
height = 800
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Traffic racer")
background = pygame.transform.scale(pygame.image.load('road.jpg'), (width, height))

small_font = pygame.font.SysFont("ExtraBold", 38)
font = pygame.font.SysFont("ExtraBold", 85)


menu = True
while menu:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                menu = False
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

    window.blit(background, (0, 0))

    rect_surface = pygame.Surface((500, 220))
    rect_surface.set_alpha(150)
    rect_surface.fill((0, 0, 0))
    window.blit(rect_surface, (300, 180))

    t1 = font.render("Traffic Racer", True, (255, 0, 0))
    t2 = small_font.render("Нажмите Enter чтобы начать", True, (255, 255, 255))
    t3 = small_font.render("ESC — выход", True, (255, 255, 255))

    window.blit(t1, (350, 200))
    window.blit(t2, (350, 300))
    window.blit(t3, (450, 350))

    pygame.display.update()


nitro_time = False
nitro_end = 0

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, sprite_image, width, height, x, y, speed_x=0, speed_y=0):
        super().__init__()
        self.width = width
        self.height = height
        self.image = pygame.transform.scale(pygame.image.load(sprite_image),(width, height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed_x = speed_x
        self.speed_y = speed_y

    def draw(self):
        window.blit(self.image, self.rect)



class Player(GameSprite):
    def __init__(self, image, width, height, x, y, speed_x, speed_y, hp):
        super().__init__(image, width, height, x, y, speed_x, speed_y)
        self.hp = hp

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y


class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed_y
        if self.rect.y > height:
            self.rect.y = -100
            self.rect.x = random.randint(50, 800)



pygame.mixer.init()
pygame.mixer.music.load('music.mp3')
pygame.mixer.music.play(-1)
boom_sound = pygame.mixer.Sound('boom1.ogg')

player = Player('player.png', 170, 170, 200, 500, 0, 0, 3)

enemies = pygame.sprite.Group()
for i in range(2):
    enemies.add(Enemy('car1.png', 130, 130, random.randint(0, 700), -200, 0, random.randint(2, 5)))
for i in range(2):
    enemies.add(Enemy('motorcycle.png', 130, 130, random.randint(0, 700), -200, 0, random.randint(2, 4)))

nitro = GameSprite('nitro.png', 70, 70, random.randint(200, 600), random.randint(100, 400))
shield = GameSprite('shield.png', 70, 70, random.randint(200, 600), random.randint(100, 400))

clock = pygame.time.Clock()
game = True
finish = False
score = 0
level = 1




while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                player.speed_x = -5
            if event.key == pygame.K_d:
                player.speed_x = 5
            if event.key == pygame.K_w:
                player.speed_y = -5
            if event.key == pygame.K_s:
                player.speed_y = 5

        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_a, pygame.K_d):
                player.speed_x = 0
            if event.key in (pygame.K_w, pygame.K_s):
                player.speed_y = 0

    if not finish:
        window.blit(background, (0, 0))
        window.blit(small_font.render(f"Level: {level}", True, (255, 255, 0)), (10, 130))
        player.update()
        enemies.update()
        player.draw()
        enemies.draw(window)
        nitro.draw()
        shield.draw()
        window.blit(small_font.render(f"HP: {player.hp}", True, (255, 255, 255)), (10, 50))
        window.blit(small_font.render(f"Score: {score}", True, (255, 255, 255)), (10, 90))

     
        if pygame.sprite.spritecollide(player, enemies, True):
            player.hp -= 1
            boom_sound.play()
            score -= 5
            enemies.add(Enemy('car1.png', 150, 150, random.randint(0, 700), -200, 0, random.randint(2, 5)))

       
        if pygame.sprite.collide_rect(player, nitro):
            player.speed_x *= 1.5
            nitro.rect.y = -1000


        if pygame.sprite.collide_rect(player, shield):
            player.hp += 1
        if player.hp > 5:
            player.hp = 5
            shield.rect.x = random.randint(100, 800)
            shield.rect.y = random.randint(50, 600)



        if random.randint(1, 250) == 1:
            shield.rect.x = random.randint(100, 800)


        if player.hp <= 0:
            finish = True

        score += 1


        if level == 1 and score >= 2000:
            level = 2
            for enemy in enemies:
                enemy.speed_y += 1
            for i in range(2):
                enemies.add(Enemy('car1.png', 130, 130, random.randint(0, 700), -200, 0, random.randint(4, 7)))
            print("LEVEL 2")

        if level == 2 and score >= 3500:
            level = 3
            for enemy in enemies:
                enemy.speed_y += 1
            for i in range(3):
                enemies.add(Enemy('motorcycle.png', 130, 130, random.randint(0, 700), -200, 0, random.randint(5, 8)))
            print("LEVEL 3")

        if level == 3 and score >= 5000:
            level = 4
            for enemy in enemies:
                enemy.speed_y += 2
            for i in range(4):
                enemies.add(Enemy('car1.png', 130, 130, random.randint(0, 700), -200, 0, random.randint(6, 10)))
            print("LEVEL 4")

        if level == 4 and score >= 7500:
            level = 5
            for enemy in enemies:
                enemy.speed_y += 2
            for i in range(5):
                enemies.add(Enemy('motorcycle.png', 130, 130, random.randint(0, 700), -200, 0, random.randint(8, 12)))
            print("LEVEL 5")
        
        if score >= 8000:
            level = "YOU WON!"
            game = False

        
        

    else:
        pygame.mixer.music.stop()
        window.blit(font.render("YOU LOST!", True, (255, 0, 0)), (300, 300))


    pygame.display.update()
    clock.tick(60)
