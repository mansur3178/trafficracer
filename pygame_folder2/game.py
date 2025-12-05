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


    rect = pygame.Surface((500, 220))
    rect.fill((0, 0, 0))
    window.blit(rect, (300, 180))

    t1 = font.render("Traffic Racer", True, (255,0,0))
    t2 = small_font.render("Нажмите Enter чтобы начать", True, (255, 255, 255))
    t3 = small_font.render("ESC — выход", True, (255, 255, 255))

    window.blit(t1, (350, 200))
    window.blit(t2, (350, 300))
    window.blit(t3, (450, 350))

    pygame.display.update()


class GameSprite(pygame.sprite.Sprite):
    def __init__(self, sprite_image, width, height, x, y, speed_x=0, speed_y=0):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(sprite_image), (width, height))
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed_x = speed_x
        self.speed_y = speed_y

    def draw(self):
        window.blit(self.image, self.rect)


class Player(GameSprite):
    def __init__(self, img, w, h, x, y, speed_x, speed_y, hp):
        super().__init__(img, w, h, x, y, speed_x, speed_y)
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
boom_sound = pygame.mixer.Sound('boom.ogg')
player = Player('player.png', 140, 140, 200, 500, 0, 0, 3)
enemies = pygame.sprite.Group()
nitro = GameSprite('nitro.png', 70, 70, random.randint(200, 600), random.randint(100, 400))
shield = GameSprite('shield.png', 70, 70, random.randint(200, 600), random.randint(100, 400))
clock = pygame.time.Clock()
game = True
finish = False
score = 0
level = 1
level_score = 0


def start_level(level):
    global player, enemies, nitro, shield, level_score
    level_score = 0 
    player.rect.x = 200
    player.rect.y = 500
    player.hp = 3
    enemies.empty()


    nitro.rect.x = random.radint(200, 600)
    nitro.rect.y = random.randint(100, 400)
    shield.rect.x = random.randint(200, 600)
    shield.rect.y = random.randint(100, 400)


start_level(level)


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
            if event.key == pygame.K_a:
                player.speed_x = 0
            if event.key == pygame.K_d:
                player.speed_x = 0
            if event.key == pygame.K_w:
                player.speed_y = 0
            if event.key == pygame.K_s:
                player.speed_x = 0

    if not finish:
        window.blit(background, (0, 0))
        player.update()
        enemies.update()
        player.draw()
        enemies.draw(window)
        nitro.draw()
        shield.draw()
        window.blit(small_font.render(f"Level: {level}", True, (255, 255, 255)), (10, 10))
        window.blit(small_font.render(f"HP: {player.hp}", True, (255, 255, 255)), (10, 50))
        window.blit(small_font.render(f"Score: {score}", True, (255, 255, 255)), (10, 90))

     
        if pygame.sprite.spritecollide(player, enemies, True):
            player.hp -= 1
            boom_sound.play()
            score -= 5
            enemies.add(Enemy('car1.png', 150, 150,random.randint(0, 700), -200, 0, random.randint(2, 5)))


        if pygame.sprite.collide_rect(player, nitro):
            player.speed_x *= 1.5
            nitro.rect.y = -1000

       
        if pygame.sprite.collide_rect(player, shield):
            player.hp += 1
            shield.rect.y = -1000

        
        if player.hp <= 0:
            finish = True

        
        score += 1
        level_score += 1

        if level_score >= 1200:  
            level += 1
            start_level(level)

    else:
        pygame.mixer.music.stop()
        window.blit(font.render("YOU LOST!", True, (255, 0, 0)), (300, 300))

    pygame.display.update()
    clock.tick(60)



