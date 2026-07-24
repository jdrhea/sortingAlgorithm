import random
import pygame

WIDTH, HEIGHT = 1600, 800
BAR_COLOR = (100, 255, 0)
BG_COLOR = (30, 30, 30)

my_list = []
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bubble Sort")
clock = pygame.time.Clock()


length = 100
my_list = [(HEIGHT/length)*i for i in range(length)]
random.shuffle(my_list)
print(my_list)


def draw(screen, list):
    screen.fill(BG_COLOR)
    bar_width = WIDTH / len(list)
    for i in range(len(list)):
        value = list[i]
        rect = (i * bar_width, HEIGHT-value, bar_width - 1, value)
        pygame.draw.rect(screen, BAR_COLOR, rect)
    pygame.display.flip()
switchDirection = False

def sortList(list):
    for i in range(len(list)):
        for i in range(len(list) -1):
            if list[i] > list[i+1]:
                less = list[i+1]
                greater = list[i]
                list[i+1] = greater
                list[i] = less
                draw(screen, list)
                clock.tick(60)
        switchDirection = True
        if switchDirection:
            for i in range(len(list) -2, 0, -1):
                if list[i] < list[i-1]:
                    less = list[i]
                    greater = list[i-1]
                    list[i-1] = less
                    list[i] = greater
                    draw(screen, list)
                    clock.tick(60)
            switchDirection = False

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    sortList(my_list)
pygame.quit()