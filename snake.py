import pygame
import random

pygame.init()

screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()


def get_font(size):
    return pygame.font.SysFont("Arial", size, bold=True)

def menu():
    in_menu = True
    while in_menu:
        bg = (12, 8, 75)
        screen.fill(bg)  
        
        menu_mouse_pos = pygame.mouse.get_pos()
        menu_text = get_font(100).render("SNAKE PYGAME ;)", True, "#1687CF")
        menu_rect = menu_text.get_rect(center=(640, 100))
        screen.blit(menu_text, menu_rect)

        play_btn = pygame.Rect(0, 0, 300, 80)
        play_btn.center = (640, 360)  

        
        if play_btn.collidepoint(menu_mouse_pos):
            btn_color = "#1687CF"
        else:
            btn_color = "#0E5A8A"

        pygame.draw.rect(screen, btn_color, play_btn, border_radius=12)

        play_text = get_font(50).render("PLAY", True, "White")
        play_text_btn = play_text.get_rect(center=play_btn.center)
        screen.blit(play_text, play_text_btn)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:  
                if play_btn.collidepoint(menu_mouse_pos):
                    in_menu = False

        pygame.display.flip()
        clock.tick(60)

def game():
    running = True
    ScreenColor = (87, 138, 52)
    lineColor = (162, 209, 73)
    food = pygame.Rect(random.randrange(0, 1280 // 27) * 27, random.randrange(0, 720 // 27) * 27, 27, 27)
    x = 81
    y = 108
    snake = [[x, y]]
    direction = "Right"

    while running:
        # EVENTS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    direction = "Up"
                if event.key == pygame.K_DOWN:
                    direction = "Down"
                if event.key == pygame.K_LEFT:
                    direction = "Left"
                if event.key == pygame.K_RIGHT:
                    direction = "Right"

        screen.fill(ScreenColor)

        # MECHANICS
        if snake[0][0] == food.x and snake[0][1] == food.y:
            snake += [[food.x, food.y]]
            food.x = random.randrange(0, 1280 // 27) * 27
            food.y = random.randrange(0, 720 // 27) * 27

        for i in range(len(snake) - 1, 0, -1):
            snake[i][0] = snake[i - 1][0]
            snake[i][1] = snake[i - 1][1]

        if direction == "Right" and snake[0][0] % 27 == 0:
            snake[0][0] += 27
        if direction == "Left" and snake[0][0] % 27 == 0:
            snake[0][0] -= 27
        if direction == "Up" and snake[0][0] % 27 == 0:
            snake[0][1] -= 27
        if direction == "Down" and snake[0][0] % 27 == 0:
            snake[0][1] += 27

        # IF SNAKE collide with itself
        if len(snake) >= 4:
            for i in range(1, len(snake)):
                if snake[0][0] == snake[i][0] and snake[0][1] == snake[i][1]:
                    running = False

        # IF SNAKE collide with walls
        if snake[0][0] >= 1280 or snake[0][0] < 0:
            running = False
        if snake[0][1] < 0 or snake[0][1] >= 720:
            running = False

        # RENDER YOUR GAME
        pygame.draw.rect(screen, "cyan", food)

        for i in range(0, 1280, 27):
            pygame.draw.line(screen, lineColor, (i, 0), (i, 720))
        for i in range(0, 720, 27):
            pygame.draw.line(screen, lineColor, (0, i), (1280, i))

        for snake_part in snake:
            color = "red" if snake_part == snake[0] else "green"
            rect = pygame.Rect(snake_part[0], snake_part[1], 27, 27)
            pygame.draw.rect(screen, color, rect)

        pygame.display.flip()
        clock.tick(10)


while True:
    menu() 
    game()  
