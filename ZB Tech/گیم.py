import pygame as pg
pg.init()
screen = pg.display.set_mode((400, 400))
font = pg.font.SysFont("Times New Roman", 40)
text = font.render("Created by:ZB",True, (0, 0,0))
while True:

	speed_x = 100
	speed_y = 30
	# ball left to right sedhi gai ball ka rang white
	while True:
		speed_x = speed_x + 16
		if speed_x > 700:
			speed_x = 0
			break
		if speed_x < 0:
			speed_x = 0
			break
		screen.fill((200, 10, 100))
		screen.blit(text, (210,1200))
		pg.draw.circle(screen, (255, 255, 255), (speed_x, speed_y), 30)
		pg.display.update()
	x = 690
	# ab ball top right corner sy nichy jye gi
	while True:
		speed_y = speed_y + 24
		screen.fill((220, 220, 100))
		screen.blit(text, (210,1200))
		pg.draw.circle(screen, (5,255,255), (x, speed_y), 30)
		pg.display.update()
		if speed_y > 1450:
			break
	x = 700
	# ab ball bottom right corner sy left jye gi
	while True:
		x = x - 16
		if x > 700:
			x = 0
			break
		if x < 30:
			x = 30
			break
		screen.fill((220, 10,210))
		screen.blit(text, (210, 1200))
		pg.draw.circle(screen, (255, 55, 100), (x, speed_y), 30)
		pg.display.update()
	y = 1450
	# ab ball bottom left corner sy oper jye gi ab ball ka rang black
	while True:
		y = y - 24
		if y < 30:
			break
		screen.fill((60, 10, 255))
		screen.blit(text, (210,1200))
		pg.draw.circle(screen, (0, 255, 0), (x, y), 30)
		pg.display.update()