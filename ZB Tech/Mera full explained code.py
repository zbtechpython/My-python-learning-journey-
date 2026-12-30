import pygame as pg #pygame library install ki or short kr k pg ka name diya h 
#ab pygame library start ho Gai h
pg.init()
#jo likhna h usky Liye font bnaya
font = pg.font.SysFont("Times New Roman", 30)
# ab usi font me likh k usy render kiya
text = font.render("Drag me",True, (0, 0,0))
#screen bni h
s=pg.display.set_mode((720,1478))
while True:
	#user ka touch pkda
	x,y=pg.mouse.get_pos()
	#screen me rng bhra
	s.fill((100,255,255))
	#cicle bnaya
	pg.draw.circle(s,(120,220,120),(x,y),100)
	#yha py ye  is Liye ta k text circle me fit ho sky achi trh center me
	j=x-60
	k=y-15
	#yha py wo dono variables use huy h tuble me or text ko screen py chipka diya h
	s.blit(text, (j,k))
	#in sb ko screen py dikha diya
	pg.display.update()