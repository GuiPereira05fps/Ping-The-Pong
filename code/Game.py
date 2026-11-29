#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame

from code.Menu import Menu
from code.Level import Level
from code.Menu_ControlsScreen import Controls
from code.Const import WIN_HEIGHT, WIN_WIDTH


class Game:

    def __init__(self):
        pygame.init()
        pygame.display.set_icon(pygame.image.load('assets/icon.ico'))
        self.window = pygame.display.set_mode(size=(WIN_WIDTH, WIN_HEIGHT))
        pygame.display.set_caption("Ping the Pong")

    def run(self):
        while True:
            menu = Menu(self.window)
            menu_return = menu.run()

            if menu_return == 0:
                pygame.mixer.music.stop()
                level = Level(self.window)
                level_return = level.run()
                pass
            elif menu_return == 1:
                controls = Controls(self.window)
                control_return = controls.run()
                pass
            elif menu_return == 2:
                # Funny song played once game quits
                music_end_event = pygame.event.custom_type()
                pygame.mixer.music.set_endevent(music_end_event)
                pygame.mixer.music.load("./assets/quitting.mp3")
                pygame.mixer.music.play()

                playing = True
                while True:
                    for event in pygame.event.get():
                        if event.type == music_end_event:
                            pygame.quit()
                            quit()
