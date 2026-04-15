import pgzero
import pgzrun
import random

WIDTH = 600
HEIGHT = 400

score = 0
game_over = False

ship = Actor("playership2_blue")
gem = Actor("hud_gem_green")
ship.x = 250
ship.y = 350
gem.x = 300
gem.y = 0


def draw():
    
    if game_over:
        screen.draw.text('Game Over', (360, 300), color=(255, 255, 255), fontsize=60)
        screen.draw.text('Score: ' + str(score), (360, 350), color=(255, 255, 255), fontsize=60)
    else:
        screen.fill((50, 0, 0))
        ship.draw()
        gem.draw()
        screen.draw.text('Score: ' + str(score), (15, 10), color=(255, 255, 255), fontsize=30)
    

def update():
    global score, game_over
    
    if keyboard.left:
        ship.x = ship.x - 5
    if keyboard.right:
        ship.x = ship.x + 5

    gem.y = gem.y + 5 + score / 5
    if gem.y > 600:
        game_over = True

    if gem.colliderect(ship):
        gem.y = 0
        score = score + 1
        gem.x = random.randint(0, WIDTH)

    


pgzrun.go()

