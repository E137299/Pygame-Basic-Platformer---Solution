import pygame
import sys

class Wall(pygame.sprite.Sprite):
    # Constructor
    def __init__(self, x, y, width, height):
        super().__init__()
        # the name of a surface in a class must be self.image
        self.image = pygame.Surface((width, height))
        self.image.fill((255,255,255))
        self.rect = self.image.get_rect(topleft = (x, y))

class Player(pygame.sprite.Sprite):
    def __init__(self, x,y):
        super().__init__()
        self.direction = "Left"
        self.index = 0
        self.blob_files = ["graphics/blob1.png", "graphics/blob2.png","graphics/blob3.png"]
        self.blob_images = [pygame.image.load(filename).convert_alpha() for filename in self.blob_files]
        self.blobs = [pygame.transform.scale(image, (35, 35)) for image in self.blob_images]
        self.pics = [pygame.transform.flip(img, True, False) for img in self.blobs]
        self.image = self.pics[0]
        # self.image = pygame.Surface((20,20))
        # self.image.fill(background)
        # pygame.draw.circle(self.image, (0, 255, 0, 128), (10, 10), 10)
        self.rect = self.image.get_rect(center = (x,y))
    
    def move(self, deltax, deltay, direction):
        self.index = (self.index +1)%3
        self.image = self.pics[self.index]
        # pygame.draw.circle(self.image, (0, 255, 0, 128), (10, 10), 10)
        for wall in walls:
            wall.image.fill((255,255,255))
        self.rect.centerx += deltax
        self.rect.centery += deltay
        self.direction = direction
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                for w in walls:
                    w.image.fill((255,0,0))
                # pygame.draw.circle(self.image, (255, 0, 0, 128), (10, 10), 10)
                if self.direction == "left":
                    self.rect.left = wall.rect.right
                elif self.direction == "right":
                    self.rect.right = wall.rect.left
                elif self.direction == "up":
                    self.rect.top = wall.rect.bottom
                else:
                    self.rect.bottom = wall.rect.top

class Exit(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((30,30))
        self.image.fill((70,200,70))
        self.rect = self.image.get_rect(center=(450,300))


# Initialize Pygame and give access to all the methods in the package
pygame.init()

# Set up the screen dimensions
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Simple Maze")

# Create clock to later control frame rate
clock = pygame.time.Clock()

GOLD = (255, 215, 0)
background = (25,25,45)

player = Player(790,560)
exit = Exit()
wall_dimensions = [(0,0,800,20),
                    (0,0,20,600),
                    (0,580,800,20),
                    (780,0,20,530),
                    (680,100,20,500),
                    (100,100,600,20),
                    (100, 180, 500, 20),
                    (100,180,20,340),
                    (100, 500, 360,20),
                    (600,180,20,350),
                    (520,260,20,340),
                    (180, 420, 340,20)]

# Create a Group object - fancy list
walls = pygame.sprite.Group()
for wall in wall_dimensions:
    walls.add(Wall(*wall))

all_sprites = pygame.sprite.Group()
all_sprites.add(player)
all_sprites.add(exit)
all_sprites.add(walls)
# Main game loop
running = True
while running:
    # Event handling
    for event in pygame.event.get(): # pygame.event.get()
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Update rectangle position based on key presses
    if keys[pygame.K_LEFT]:
        player.move(-5,0,"left")
    if keys[pygame.K_RIGHT]:
        player.move(5,0,"right")
    if keys[pygame.K_UP]:
        player.move(0,-5,"up")
    if keys[pygame.K_DOWN]:
        player.move(0,5,"down")

    # Fill the screen with a color (e.g., white)
    screen.fill(background)

    if player.rect.colliderect(exit.rect):
        font = pygame.font.Font(None,100)
        text_surface = font.render("You Win!", False,"Green")
        player.image.fill(GOLD)
        background = GOLD



    all_sprites.draw(screen)

    # Update the display
    pygame.display.flip()

    # Set a frame rate to 60 frames per second
    clock.tick(60)

# Quit Pygame properly
pygame.quit()
sys.exit()