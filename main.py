import sys

import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state, log_event
from player import Player
from asteroidField import *
from shot import *

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # create necessary groups and containers for use in the game loop
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    myPlayer = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)
    AsteroidField()

    gameClock = pygame.time.Clock()
    dt = 0

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        for updatableThing in updatable:
            updatableThing.update(dt)

        for drawableThing in drawable:
            drawableThing.draw(screen)

        for eachShot in shots:
            for eachAsteroid in asteroids:
                if eachShot.collidesWith(eachAsteroid):
                    log_event("asteroid_shot")
                    eachShot.kill()
                    eachAsteroid.split()

        for eachAsteroid in asteroids:
            if eachAsteroid.collidesWith(myPlayer):
                log_event("player_hit")
                print("Game over!")
                sys.exit()




        pygame.display.flip()
        dt = gameClock.tick(60)/1000.0



if __name__ == "__main__":
    main()
