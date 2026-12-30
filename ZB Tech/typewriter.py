import time, sys
def Typewriter(t,speed):
	for e in t:
		sys.stdout.write(e)
		sys.stdout.flush()
		time.sleep(speed)
if __name__=="__main__":
	try:
		Typewriter("hi me ho zain and ye my text animation or argument Waly functions dono ki practice kr rha ho Q k mujy Jo dosry functions h wo dono hi aaty h",0.05)
	except KeyboardInterrupt:
		print("\n bye bye 👋 me ja rha ho Q K tm ny Ctrl+C press kr diya h")
	

