"""
Program: hud.py

Purpose: Display custom HUD Information for the Alien Invasion game,
         including weapon status, wave number, alien counts,
         and pause state.
         
Author: Ann Cooper

Starter Code: Original work

Date Created 12/12/26
Date Updates 12/12/26"""

import pygame

class HUD:
    """Display custom game HUD information"""

    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.game = ai_game

        self.font = pygame.font.SysFont(None, 36)
        self.pause_font = pygame.font.SysFont(None, 72)

    def draw(self):
        """Draw HUD information."""

        scouts, soldiers, tanks = self.game._count_alien_types()

        weapon_text = self.font.render(
            f"Weapon:  {self.game.arsenal.current_weapon}",
            True,
            (60,60,60)
        ) 

        level_text = self.font.render(
            f"    Wave:   {self.game.stats.level}",
            True,
            (60,60,60)
        )  

        scout_text = self.font.render(
            f"Scouts: {scouts}",
            True,
            (60,60,60)
        )

        soldier_text = self.font.render(
            f"Soldiers: {soldiers}",
            True,
            (60,60,60)
        )

        tank_text = self.font.render(
            f"Tanks: {tanks}",
            True,
            (60,60,60)
        )   

        self.screen.blit(weapon_text, (350,20))
        self.screen.blit(level_text, (350,60))          
        self.screen.blit(scout_text, (20,70))
        self.screen.blit(soldier_text, (20,100))
        self.screen.blit(tank_text, (20,130))   

        if self.game.game_paused:
            pause_text = self.pause_font.render(
                "Paused",
                True,
                (255, 0, 0)
            )

            pause_rect = pause_text.get_rect()
            pause_rect.center = self.screen.get_rect().center

            self.screen.blit(pause_text, pause_rect)     