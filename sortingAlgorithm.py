import random
import pygame

WIDTH, HEIGHT = 800, 400
BAR_COLOR = (100, 255, 0)
BG_COLOR = (30, 30, 30)

my_list = []
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bubble Sort")
clock = pygame.time.Clock()

def createList(length):
    for i in range(length):
        element = random.randint(0,HEIGHT)
        my_list.append(element)
    print(my_list)


def draw(screen, list):
    screen.fill(BG_COLOR)
    bar_width = WIDTH / len(list)
    for i in range(len(list)):
        value = list[i]
        rect = (i * bar_width, HEIGHT-value, bar_width - 2, value)
        pygame.draw.rect(screen, BAR_COLOR, rect)
    pygame.display.flip()


def sortList(list):
    for i in range(len(list)):
        for i in range(len(list) -1):
            if list[i] > list[i+1]:
                less = list[i+1]
                greater = list[i]
                list[i+1] = greater
                list[i] = less
                print(my_list)
                draw(screen, list)
                clock.tick(60)


createList(200)




running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    sortList(my_list)
pygame.quit()