"""
Program: alien_invasion.py

Purpose:  A modified version of the Alien Invasion game.  Added 
          mulitple weapon types, including standard (basic), double (standard), and 
          spread(ultimate) shots.
          
          Added Scout, Soldier, and Tank alien types with health-based collision logic,
          varied movement speeds, and dynamic fleet creation.
          
Author: Ann Cooper

Starter Code: Python Crash Course, 3rd Edition by Eric Matthes

Date Created: 10/22/26
Date Updated: 12/12/26
"""

import sys
from time import sleep
import pygame
from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from arsenal import Arsenal
from button import Button
from ship import Ship
from bullet import Bullet
from alien import Alien


class AlienInvasion:
    """Overall class to manage game assets and behavior"""

    def __init__(self):
        """Initialize the game and create game resources."""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.arsenal = Arsenal()
        self.weapon_font = pygame.font.SysFont(None, 36)

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion - Track 1 - Milestone 2")

        # Create an instance to store game statistics,
        # and create a scoreboard
        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()
        # Start Alien Invasion in an inactive state.
        self.game_active = False
        self.game_paused = False

        # Make the Play Button
        self.play_button = Button(self, "Play")


    def _create_fleet(self):
        """Create the fleet of aliens"""
        # Create an alien and keep adding aliens until there is no room left.
        # Spacing between aliens is one alien width and one alien height.
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        alien_ship = "Scout"
        row_number = 0

        current_x, current_y = alien_width, alien_height*2
        while current_y < (self.settings.screen_height - 3 * alien_height):
            if row_number < 1:
                alien_ship = "Tank"
            elif row_number < 3:
                alien_ship = "Soldier"
            else:
                alien_ship = "Scout"
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x, current_y, alien_ship)
                current_x +=2 * alien_width

            # Finished a row; reset x value, and increment y value
            current_x = alien_width
            current_y += 2 * alien_height
            row_number += 1    

    def _create_alien(self, x_position, y_position, alien_type):   
        """Create an alien at the specified x and y coordinates and 
            add it to the fleet."""     
        new_alien = Alien(self, alien_type)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _check_fleet_edges(self):
        """Respond appropriately if any aliens have reached an edge."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _count_alien_types(self):
        """Count the remaining alien types"""

        scouts = 0
        soldiers = 0
        tanks = 0

        for alien in self.aliens:
            if alien.alien_type == "Scout":
                scouts +=1
            elif alien.alien_type =="Soldier":
                soldiers +=1
            elif alien.alien_type == "Tank":
                tanks +=1

        return scouts, soldiers, tanks        

    def _change_fleet_direction(self):
        """Drop the entire fleet and change the fleet's direction."""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1
            
    def _ship_hit(self):
        """Respond to the ship being hit by an alien"""
        if self.stats.ships_left > 0:
           # Decrement  ships_left, and update the scoreboard.
            self.stats.ships_left -= 1
            self.sb.prep_ships()

            # Get rid of any remaining bullets and aliens
            self.bullets.empty()
            self.aliens.empty()

            #Create a new fleet and center the ship
            self._create_fleet()
            self.ship.center_ship()

            # Pause.
            sleep (0.5)

        else:
            self.game_active = False
            pygame.mouse.set_visible(True)

    def run_game(self):
        """Start the main loop for the game"""
        while True:
            # Watch for keyboard and mouse events
            self._check_events()
            if self.game_active and not self.game_paused:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        """Respond to keypresses and mouse events"""  
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()   
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    # Move the ship to the right
                    self.ship.moving_right = True
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = True
                elif event.key == pygame.K_q:
                    sys.exit()
                elif event.key == pygame.K_SPACE:
                    self._fire_weapon()
                elif event.key == pygame.K_1:
                    self.arsenal.current_weapon = "Basic"
                elif event.key == pygame.K_2:
                    self.arsenal.current_weapon = "Power"
                elif event.key == pygame.K_3:
                    self.arsenal.current_weapon = "Ultimate"
                elif event.key == pygame.K_p:
                    self.game_paused = not self.game_paused
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = False
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos):
        """Start a new game when the player clicks Play"""
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            # Reset the game settings.
            self.settings.initialize_dynamic_settings()
            # Reset the game statistics.
            self.stats.reset_stats()
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_ships()
            self.game_active = True

            # Get rid of any remaining bullets and aliens.
            self.bullets.empty()
            self.aliens.empty()

            # Create a new fleet and center the ship.
            self._create_fleet()
            self.ship.center_ship()

            # Hide the mouse cursor.
            pygame.mouse.set_visible(False)

    def _fire_weapon(self):
        """Fire the weapon that is currently selected in the player's arsenal"""
        if self.arsenal.current_weapon == "Basic":
            self._fire_standard()

        elif self.arsenal.current_weapon == "Power":
            self._fire_double()

        elif self.arsenal.current_weapon == "Ultimate":
            self._fire_spread()


    def _update_bullets(self):
        """Update position of bullets and get rid of old bullets."""
        # Update bullet positions.
        self.bullets.update()

        # Get rid of bullets that have disappeared.
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

        self._check_bullet_alien_collisions() 

    def _check_aliens_bottom(self):
        """Check if any aliens have reached the bottom of the screen"""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                # Treat this the same as if the ship got hit.
                self._ship_hit()
                break

    def _fire_standard(self):
        """Fire a single bullet straight ahead"""
        bullet = Bullet(self)
        self.bullets.add(bullet)

    def _fire_double(self):
        """Fire two bullets at the same time from slightly differnt positions.
           Both bullets go straight up."""
        left_bullet = Bullet(self)
        right_bullet = Bullet(self)

        left_bullet.rect.x -=10
        right_bullet.rect.x +=10

        self.bullets.add(left_bullet)
        self.bullets.add(right_bullet)

    def _fire_spread(self):
        """Fire three bullets in a spread pattern"""
        left = Bullet(self, dx=-2)
        center = Bullet(self)
        right = Bullet(self, dx=2)

        self.bullets.add(left)
        self.bullets.add(center)
        self.bullets.add(right)

    def _check_bullet_alien_collisions(self):
        """Respond to bullet-alien collisions"""  
        # Remove any bullets and aliens that have collided.
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, False)

        if collisions:
            for aliens_hit in collisions.values():
                for alien in aliens_hit:
                    alien.health -= 1
                    if alien.health <= 0:
                        alien.kill()
                        self.stats.score += alien.points
            self.sb.prep_score()
            self.sb.check_high_score()

        if not self.aliens:
            #Destroy exiting bullets and create new fleet.
            self.bullets.empty()
            self._create_fleet()
            self.settings.increase_speed()

            #Increase level
            self.stats.level +=1
            self.sb.prep_level()
        

    def _update_aliens(self):
        """Update the position of all aliens in the fleet"""
        self._check_fleet_edges()
        self.aliens.update()    

        # Look for alien-ship collisions.
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()  

        # Look for aliens hitting the bottom of the screen.
        self._check_aliens_bottom()           

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()  
        self.aliens.draw(self.screen)  

        # Draw the scoreboard information.
        self.sb.show_score()

        # Draw the play button if the game is inactive.
        if not self.game_active:
            self.play_button.draw_button() 

        weapon_text = self.weapon_font.render(
            f"Weapon:  {self.arsenal.current_weapon}",
            True,
            (60,60,60)
        ) 

        level_text = self.weapon_font.render(
            f"    Wave:   {self.stats.level}",
            True,
            (60,60,60)
        )    



        self.screen.blit(weapon_text, (350,20))
        self.screen.blit(level_text, (350,60))
        scouts, soldiers, tanks = self._count_alien_types()

        scout_text = self.weapon_font.render(
            f"Scouts: {scouts}",
            True,
            (60,60,60)
        )

        soldier_text = self.weapon_font.render(
            f"Soldiers: {soldiers}",
            True,
            (60,60,60)
        )

        tank_text = self.weapon_font.render(
            f"Tanks: {tanks}",
            True,
            (60,60,60)
        )

        self.screen.blit(scout_text, (20,70))
        self.screen.blit(soldier_text, (20,100))
        self.screen.blit(tank_text, (20,130))

        if self.game_paused:
            pause_text = self.weapon_font.render(
                "Paused",
                True,
                (255, 0, 0)
            )

            pause_rect = pause_text.get_rect()
            pause_rect.center = self.screen.get_rect().center

            self.screen.blit(pause_text, pause_rect)

        pygame.display.flip()   

if __name__ == '__main__':
    # make a game instance, and run the game
    ai = AlienInvasion()
    ai.run_game()                    