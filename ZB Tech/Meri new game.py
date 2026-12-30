import pygame as _7A9B
_7A9B.init()
_1a = _7A9B.display.set_mode((720, 1478))
_bx, _by, _sx, _sy = 30, 30, 8, 0
_2b = _7A9B.image.load("".join([chr(x) for x in [90, 97, 105, 110, 32, 97, 108, 105, 32, 49, 48, 53, 46, 112, 110, 103]]))
_2b = _7A9B.transform.scale(_2b, (250, 350))
_3c = _7A9B.font.SysFont("Times New Roman", 50)
_4d = _3c.render("".join([chr(x) for x in [67, 114, 101, 97, 116, 101, 100, 32, 98, 121, 58, 90, 66]]), True, (30, 30, 30))
while True:
	_1a.fill((0, 191, 255))
	_7A9B.draw.rect(_1a, (255, 0, 0), (0, 0, 360, 1478))
	_7A9B.draw.rect(_1a, (10, 10, 50), (230, 23, 290, 400))
	for _q, _w, _e in [(360, 739, 0), (90, 739, 0), (620, 739, 0)]:
		for _r, _c in [(100, (0, 255, 0)), (90, (255, 255, 0)), (80, (100, 155, 100)), (70, (255, 0, 0)), (60, (0, 0, 255)), (50, (255, 0, 255))]:
			_7A9B.draw.circle(_1a, _c, (_q, _w), _r)
	_1a.blit(_4d, (200, 1200))
	_1a.blit(_2b, (250, 50))
	_bx += _sx
	_by += _sy
	if _bx >= 690 and _by == 30:
		_sx, _sy = 0, 8
	if _by >= 1448 and _bx >= 690:
		_sx, _sy = -8, 0
	if _bx <= 30 and _by >= 1448:
		_sx, _sy = 0, -8
	if _by <= 30 and _bx <= 30:
		_sx, _sy = 8, 0
	_7A9B.draw.circle(_1a, (255, 0, 255), (_bx, _by), 30)
	_7A9B.display.update()