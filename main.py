import pygame
import sys
#from constants import SCREEN_WIDTH
#from constants import SCREEN_HEIGHT
#from constants import PLAYER_RADIUS
from constants import *
from logger import log_state
from logger import log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")

	pygame.init()
	clock = pygame.time.Clock()
	dt = 0
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()
	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = (updatable)
	Shot.containers = (shots, drawable, updatable)

	player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
	asteroidfield = AsteroidField()
	game_running = 0
	while game_running == 0:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		updatable.update(dt)
		for asteroid in asteroids:
			if asteroid.collides_with(player) == True:
				log_event("player_hit")
				print("Game over!")
				sys.exit()
			for shot in shots:
				if shot.collides_with(asteroid) == True:
					log_event("asteroid_shot")
					shot.kill()
					asteroid.split()
		screen.fill("black")
		for object in drawable:
			object.draw(screen)
		pygame.display.flip()
		clock.tick(60)
		dt = clock.tick(60) / 1000



if __name__ == "__main__":
	main()
