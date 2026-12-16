import pygame

pygame.init()

SCREEN_WIDTH = 500
SCREEN_HEIGHT = 500

display_surface = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

pygame.display.set_caption(
    "Wildlife Adventure!"
)

background_image = pygame.transform.scale(
    pygame.image.load("background.png").convert(),
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

animals = [
    {
        "name": "Tiger",
        "image": "tiger.png",
        "fact": "Tigers are powerful wild cats."
    },
    {
        "name": "Dog",
        "image": "dog.png",
        "fact": "Dogs are loyal and friendly animals."
    },
    {
        "name": "Lion",
        "image": "lion.png",
        "fact": "Lions are known as kings of the jungle."
    }
]

animal_images = []

for animal in animals:
    image = pygame.transform.scale(
        pygame.image.load(animal["image"]).convert_alpha(),
        (220, 220)
    )
    animal_images.append(image)

heading_font = pygame.font.Font(None, 42)
fact_font = pygame.font.Font(None, 28)

def game_loop():
    clock = pygame.time.Clock()
    running = True
    current_animal = 0
    last_change = pygame.time.get_ticks()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        current_time = pygame.time.get_ticks()

        if current_time - last_change >= 3000:
            current_animal = (current_animal + 1) % len(animals)
            last_change = current_time

        display_surface.blit(background_image, (0, 0))

        animal = animals[current_animal]

        heading_text = heading_font.render(
            "Animals with Images and One Fact!",
            True,
            pygame.Color("green")
        )

        heading_rect = heading_text.get_rect(
            center=(SCREEN_WIDTH // 2, 45)
        )

        wildlife_rect = animal_images[current_animal].get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30)
        )

        fact_text = fact_font.render(
            animal["fact"],
            True,
            pygame.Color("black")
        )

        fact_rect = fact_text.get_rect(
            center=(SCREEN_WIDTH // 2, 420)
        )

        display_surface.blit(animal_images[current_animal], wildlife_rect)
        display_surface.blit(heading_text, heading_rect)
        display_surface.blit(fact_text, fact_rect)

        pygame.display.flip()

        clock.tick(30)

    pygame.quit()


if __name__ == "__main__":
    game_loop()