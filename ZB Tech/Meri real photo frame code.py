import pygame as p
p.init()
p.mixer.init()
scr = p.display.set_mode((720, 1478))

# Ball ki jagah or speed
ball_x = 30
ball_y = 30
ball_speed_x = 8
ball_speed_y = 0
p.mixer.music.load("Kaun_Langeya_Slow_Reverb.mp3")
p.mixer.music.play(-1)
photo = p.image.load("Zain ali 105.jpg")
photo = p.transform.scale(photo, (250, 350))
font = p.font.SysFont("Times New Roman", 40)
text = font.render("Created by:ZB",True, (30, 30, 30))

while True:
	scr.fill((0, 191, 255))
	p.draw.rect(scr, (255, 0, 0), (0, 0, 360, 1478))
	p.draw.rect(scr, (10, 10, 90), (230, 23, 290, 400))
	p.draw.circle(scr, (0, 255, 0), (360, 739), 100)
	p.draw.circle(scr, (255, 255, 0), (360, 739), 90)
	p.draw.circle(scr, (100, 155, 100), (360, 739), 80)
	p.draw.circle(scr, (255, 0, 0), (360, 739), 70)
	p.draw.circle(scr, (0, 0, 255), (360, 739), 60)
	p.draw.circle(scr, (255, 0, 255), (360, 739), 50)
	p.draw.circle(scr, (0, 255, 0), (90, 739), 100)
	p.draw.circle(scr, (255, 255, 0), (90, 739), 90)
	p.draw.circle(scr, (100, 155, 100), (90, 739), 80)
	p.draw.circle(scr, (255, 0, 0), (90, 739), 70)
	p.draw.circle(scr, (0, 0, 255), (90, 739), 60)
	p.draw.circle(scr, (255, 0, 255), (90, 739), 50)
	p.draw.circle(scr, (0, 255, 0), (620, 739), 100)
	p.draw.circle(scr, (255, 255, 0), (620, 739), 90)
	p.draw.circle(scr, (100, 155, 100), (620, 739), 80)
	p.draw.circle(scr, (255, 0, 0), (620, 739), 70)
	p.draw.circle(scr, (0, 0, 255), (620, 739), 60)
	p.draw.circle(scr, (255, 0, 255), (620, 739), 50)
	scr.blit(text, (200, 1200))
	scr.blit(photo, (250,50))

	# Ball ko chalao - Poora chakkar
	ball_x = ball_x + ball_speed_x
	ball_y = ball_y + ball_speed_y

	# Upar se Right jao
	if ball_x >= 690 and ball_y == 30:
		ball_speed_x = 0
		ball_speed_y = 8
	# Right se Neeche jao
	if ball_y >= 1448 and ball_x >= 690:
		ball_speed_x = -8
		ball_speed_y = 0
	# Neeche se Left jao
	if ball_x <= 30 and ball_y >= 1448:
		ball_speed_x = 0
		ball_speed_y = -8
	# Left se Upar jao
	if ball_y <= 30 and ball_x <= 30:
		ball_speed_x = 8
		ball_speed_y = 0

	# Ball banao - White
	p.draw.circle(scr, (255,0, 255), (ball_x, ball_y), 30)

	p.display.update()