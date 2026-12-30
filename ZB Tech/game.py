import pygame as pg
pg.init()
screen=pg.display.set_mode((400,400))
while True:
	screen.fill((0,254,0))
	pg.draw.rect(screen,(254,150,0),(330,700,100,100))
	pg.display.update()