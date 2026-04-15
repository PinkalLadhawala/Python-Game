import pygame
pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))

ball = pygame.Rect(300, 200, 10, 10)
paddle = pygame.Rect(250, 350, 100, 10)
ball_speed = [3, -3]

bricks = [pygame.Rect(x*60, y*20, 58, 18)
          for x in range(10) for y in range(4)]

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Paddle movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle.left > 0:
        paddle.x -= 5
    if keys[pygame.K_RIGHT] and paddle.right < WIDTH:
        paddle.x += 5

    # Move ball
    ball.x += ball_speed[0]
    ball.y += ball_speed[1]

    # Wall bounce
    if ball.left <= 0 or ball.right >= WIDTH:
        ball_speed[0] *= -1
    if ball.top <= 0:
        ball_speed[1] *= -1

    # Paddle collision
    if ball.colliderect(paddle):
        ball_speed[1] *= -1

    # Brick collision
    for brick in bricks[:]:
        if ball.colliderect(brick):
            bricks.remove(brick)
            ball_speed[1] *= -1
            break

    # Game over
    if ball.bottom >= HEIGHT:
        print("Game Over")
        running = False

    # Draw everything
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 255, 255), paddle)
    pygame.draw.ellipse(screen, (255, 0, 0), ball)
    for brick in bricks:
        pygame.draw.rect(screen, (0, 255, 0), brick)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
