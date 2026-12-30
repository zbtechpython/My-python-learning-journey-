import time
from typewriter import Typewriter 
def login(func):
    def warrper():
        start = time.time()
        func()
        end = time.time()
        tw(f"time={end-start}",0.05)
    return warrper

@login
def show_dict():
    # Naam : Naam ki lambai
    names = ["Zain", "Ali", "Sara"]
    my_dict = {name: len(name) for name in names}
    tw(my_dict,0.05)

show_dict()