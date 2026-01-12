import pygame
import sys
from random import randint

class Player(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super(Player,self).__init__()
        self.moveY = 0
        self.x = x
        self.y = y
        self.index = 0
        self.direction = "right"
        self.jump_count = 0
        self.right_jump_image = pygame.image.load("graphics/jump.png").convert_alpha()
        self.right_files = ["graphics/player_walk_1.png", "graphics/player_walk_2.png"]
        self.right_images = [pygame.image.load(filename).convert_alpha() for filename in self.right_files]
        self.pics = [[pygame.image.load("graphics/player_stand.png")],[pygame.transform.flip(img, True, False) for img in self.right_images],[pygame.transform.flip(self.right_jump_image,True,False)], [pygame.image.load(filename).convert_alpha() for filename in self.right_files],[self.right_jump_image]]
        self.image = self.pics[0][0]
        self.rect = self.image.get_rect(center = (self.x, self.y))
        self.alive = True


    def move_right(self):
        self.direction = "right"
        self.index = (self.index +1)%2
        self.image = self.pics[3][self.index]
        self.rect.center = (self.x,self.y)
    def move_left(self):
        self.direction = "left"
        self.index = (self.index +1)%2
        self.image = self.pics[1][self.index]
        self.rect.center = (self.x,self.y)
    def stand(self):
        self.image = self.pics[0][0]
    
    def jump(self):
        if self.direction == "right":
            self.image = self.pics[4][0]
        else:
            self.image = self.pics[2][0]

        if self.jump_count < 50:
            self.y -= 15
            self.rect.centery = self.y
        self.jump_count += 1

        
    def gravity(self):
        self.y += 10
        self.rect.centery = self.y
        if self.rect.centery > 600:
            self.kill()
            self.alive = False
            print("Death")

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        # Create the platform surface
        self.image = pygame.Surface((width, height))
        self.image.fill((randint(15,20),randint(20,25),randint(15,20)))  # gray platform

        # Create the rectangle and position it
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def move(self, deltax, deltay):
        self.rect.x += deltax
        self.rect.y += deltay
        if self.rect.x > 1500:
            self.rect.x = -400
        if self.rect.x < -700:
            self.rect.x = 1200


# Initialize Pygame and give access to all the methods in the package
pygame.init()

# Set up the screen dimensions
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Basic Platformer")

# Create clock to later control frame rate
clock = pygame.time.Clock()

platforms = pygame.sprite.Group()
platforms.add(Platform(0, 550, 500, 60))
platforms.add(Platform(700, 550, 650, 60))
platforms.add(Platform(1400, 350, 400, 60))

player = Player(200,510)

all_sprites = pygame.sprite.Group() #contains all surfaces
all_sprites.add(platforms)
all_sprites.add(player)
# Main game loop
running = True
while running:
    # Event handling
    for event in pygame.event.get(): # pygame.event.get()
        if event.type == pygame.QUIT:
            running = False
        # Get the state of all keys
    keys = pygame.key.get_pressed()

    # Update rectangle position based on key presses
    if keys[pygame.K_LEFT] and player.alive:
        for platform in platforms:
            platform.move(5,0)
        # player.move_left()
    if keys[pygame.K_RIGHT]and player.alive:
        for platform in platforms:
            platform.move(-5,0)
        # player.move_right()	
    if keys[pygame.K_UP] and player.alive:
        # player.jump_count+=1
        player.jump()

    # Fill the screen with a color (e.g., white)
    screen.fill((23, 45, 32))

    # The player falls if it is not touch a platform
    # if not pygame.sprite.spritecollide(player,platforms,False):
    #     player.gravity()
    # else:
    #     player.jump_count = 0

    all_sprites.draw(screen)
    # Update the display
    pygame.display.flip()
    # Set a frame rate to 60 frames per second
    clock.tick(60)

# Quit Pygame properly
pygame.quit()
sys.exit()
