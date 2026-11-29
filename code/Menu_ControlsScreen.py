#!/usr/bin/python
# -*- coding: utf-8 -*-

import pygame


class Controls:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load("./assets/menu_controls.png")
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self):
        while True:
            self.window.blit(source=self.surf, dest=self.rect)
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return
