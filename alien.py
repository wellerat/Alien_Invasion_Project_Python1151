"""
Program: alien.py

Purpose:  Define the Alien class and its behavior within the game, 
          including movement, positioning, and rendering on the screen.

          Define Scout, Soldier, and Tank alien types, including
          health, movement behavior, and collision handling.
          
Author: Ann Cooper

Starter Code: Python Crash Course, 3rd Edition by Eric Matthes

Date Created: 10/22/26
Date Updated: 11/28/26
"""

from pathlib import Path
import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """A class to represent a single alien in the fleet"""

    def __init__(self, ai_game, alien_type="Scout"):
        """Initialize the alien and set its starting position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.alien_type = alien_type

        if self.alien_type == "Scout":
            self.health = 1
            self.speed_multiplier = 1.5
            self.points = 10
            self.image = pygame.image.load(Path("images/alien_scout.bmp"))
        elif self.alien_type == "Soldier":
            self.health = 3
            self.speed_multiplier = 1
            self.points = 30
            self.image = pygame.image.load(Path("images/alien_soldier.bmp"))
        elif self.alien_type == "Tank":
            self.health = 5
            self.speed_multiplier = 0.5
            self.points = 60
            self.image = pygame.image.load(Path("images/alien_tank.bmp"))

        # Load the alien image and set its rect attribute.
        #self.image = pygame.image.load(Path("images")/"alien.bmp")
        self.rect = self.image.get_rect()

        # Start each new alien near the top left of the screen
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Store the alien's exact horizontal position.
        self.x = float(self.rect.x)

    def check_edges(self):
        """Return True if alien is at edge of screen."""
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)   

    def update(self):
        """Move the alien according to its speed and fleet direction."""
        self.x += (self.settings.alien_speed * 
                   self.speed_multiplier *
                   self.settings.fleet_direction)
        self.rect.x = self.x