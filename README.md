Link for Final Presentation and Analysis: https://youtu.be/4md4AT2uCAU

Link for Final Presentation SlideDeck: https://studentcscc-my.sharepoint.com/:p:/g/personal/acooper107_student_cscc_edu/IQBrnaNxdBHgRrmfNFzPH0XvAe1DQA7D6dzfcIq4oDPtMe4?e=Khm2iy

Link for Final Demo:  https://youtu.be/OYYUfL-b998

Link for Milestone 2:  https://youtu.be/SLYZlJHnmTM


Link for Milesone 1
YouTube Link for Demo:  https://youtu.be/RZmG2QcCzHI

# Alien Invasion - Track 1: Custom Game Mechanics

## Overview

This project is based on the Alien Invasion game from Python Crash Course by
Eric Mattes.  For the final prject, I selected Track1: Custom Game Mechanics.

The goal of this project is to create new weapon systems and gameplay mechanics.

## Mileston 1 Features

The following features have been completed for Milestone 1:

- Standard Shot weapon - "Basic"
- Double Shot weapon - "Power"
- Spread Shot weapon - "Ultimate"
- Select the weapons using the keyboard
- Added Arsenal class for weapon management
- Modified bullet behavior to support multiple firing patterns

Controls
--------

Left arrow -> moves ship to the left
Right arrow -> move ship to the right
Spacebar -> shoots bullets at aliens
1 -> Select the standard or Basic shot
2 -> Select the double or Power shot
3 -> Select the spread or Ultimate shot

## Milestone 2 Features

There are three types of aliens now:

    "Scouts"
        Blue in coler
        'Die' or are removed after 1 bullet collision
        Move faster than the other aliens

    "Soldier"
        Green in color
        'Die' or are removed after 3 bullet collisions
        Move slower than "Scouts" but faster than "Tanks"

    "Tank"
        Yellow in color
        'Die' or are rmoeved after 5 bullet collicions
        Move slower than other aliens

    
    Fleet speed increases as waves are cleared.

## Project contains:

alien_invasion.py -> main game controller and game loop
ship.py -> Player ship functionality
bullet.py -> Projectile behavior and movement
aresenal.py -> Weapon selection
alien.py -> Alien functionality
settings.py -> Game settings 

## Final Features 

Added a start button and a pause option, by pressing p

Added a list of how many aliens remained as they were being shot per wave.

Added the score and the high score

THe weapon choice is still viewable, but is in the center top of the screen.