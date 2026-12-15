from random import randint
from pygame import *
window = display.set_mode((700, 500))
display.set_caption('ШУТЕР!')
background = transform.scale(image.load('galaxy.jpg'), (700, 500))
font.init()
mixer.init()
rocket = transform.scale(image.load('rocket.png'), (100, 100))
ufo_pnf = transform.scale(image.load('ufo.png'), (50, 50))
timer = time.Clock()
mixer.music.load('space.ogg')
mixer.music.set_volume(0.1)
mixer.music.play()
music1 = mixer.Sound('fire.ogg')
music1.set_volume(0.5)
price = 0
price2 = 0
class Game_sprite(sprite.Sprite):
    def __init__(self, x, y, player_img, size_x, size_y):
        super().__init__()
        
        self.size_x = size_x
        self.size_y = size_y
        self.image = transform.scale(image.load(player_img), (self.size_x, self.size_y))
        self.rect = self.image.get_rect() 
        self.rect.x = x
        self.rect.y = y
        
    
    def draw(self):
        window.blit(self.image,(self.rect.x,self.rect.y))
class Player(Game_sprite):
    def fire(self):
        bullet = Pulka(self.rect.centerx, self.rect.y, 'bullet.png', 10, 10)
        bullets.add(bullet)
    def move(self):
        key_bind = key.get_pressed()
        
        if key_bind[K_d] and self.rect.x <= 600:
            self.rect.x += 4
        if key_bind[K_a] and self.rect.x > 0:
            self.rect.x -= 4
        
class Enemy(Game_sprite):
    def update(self):
        self.rect.y += 1
        if self.rect.y > 501:
            self.rect.x = randint(50, 650)
            self.rect.y = -50
            
        
            
            
class Text(): 
    
    def set_text(self, text, t_size, text_color):
        self.text = text
        self.image = font.Font(None, t_size).render(text, True, text_color)
    
    def draw(self, x, y):
        window.blit(self.image, (x,y))
class Pulka(Game_sprite):
    def update(self):
        self.rect.y -= 5
        if self.rect.y < 0:
            self.kill()
            


game = True
rocket_hero = Player(250, 400, 'rocket.png', 100, 100)
text1 = Text()
text2 = Text()
text3 = Text()
text4 = Text()
text1.set_text('Пропущенно:', 30, (255, 255, 255))
text2.set_text('Сбито:', 30, (255, 255, 255))
text3.set_text(str(price), 30, (255, 255, 255))
text4.set_text(str(price2), 30, (255, 255, 255))
text_lose = Text()
text_win = Text()
text_lose.set_text('YOU LOSE!', 150, (255, 5, 5))
text_win.set_text('YOU WIN!', 150, (5, 255, 5))
ufos = sprite.Group()
bullets = sprite.Group()

for i in range(10):
    rand_x = randint(20, 680)
    rand_y = randint(-100, 0)
    ufo = Enemy(rand_x, rand_y, 'ufo.png', 50, 35)
    ufos.add(ufo)

game_game = True
while game:
    for e in event.get():
        if e.type == KEYDOWN:
            if e.key == K_SPACE:

                rocket_hero.fire()
                music1.play()
        if e.type == QUIT:
            game = False
        
    if game_game == True:
        window.blit(background,(0,0))
        text1.draw(10, 10)
        text2.draw(10, 30)
        text3.draw(150, 10)
        text4.draw(80, 30)
        rocket_hero.draw()
        
        rocket_hero.move()
        bullets.draw(window)
        bullets.update()
    
        ufos.draw(window)
        ufos.update()
        for r in ufos:
            if r.rect.y == 480:
                price += 1
                text3.set_text(str(price), 30, (255, 255, 255))
        if sprite.spritecollide(rocket_hero, ufos, False):
            text_lose.draw(70, 200)
            game_game = False
        if sprite.groupcollide(ufos, bullets, True, True):
            price2 += 1
            text4.set_text(str(price2), 30, (255, 255, 255))
        if price == 4:
            
            text_lose.draw(100, 200)
            game_game = False
        if price2 == 10:
            text_win.draw(100, 200)
            game_game = False
        display.update()
        timer.tick(60)






























