import pygame

pygame.init()
width, height = 500, 500
display = pygame.display.set_mode((width, height))
pygame.display.set_caption("Adding image and bg to the game window!")

background_pic = pygame.transform.scale(pygame.image.load('wood_bg.jpg').convert(), (width, height))
character_pic = pygame.transform.scale(pygame.image.load('toy_img.jpg').convert(), (200, 200))
character_rect = character_pic.get_rect(center=(width // 2, height // 2 - 30))

text = pygame.font.Font(None, 55).render("Toy Story", True, pygame.Color('white'))
text_rect = text.get_rect(center=(width // 2, height // 2 + 110))

def game_loop():
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        display.blit(background_pic, (0, 0))
        display.blit(character_pic, character_rect)
        display.blit(text, text_rect)
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()

if __name__ == "__main__":
    game_loop()