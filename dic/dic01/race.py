def race (x,y):
    """the toroise run x feet per minutes,and the hare run y feet per minutes  
    but the rare rest 5 min after keeping 5 min racing.Return the minutes it takes for
    the toroise to catch up with the hare"""
    assert y>x and   y <= x*2, 'the hare must run faster than the tortoise and not too fast'
    tortoise, hare , minutes = 0,0,0
    while minutes == 0 or tortoise < hare:
        tortoise += x 
        if minutes % 10 < 5:
            hare += y
        minutes += 1
    return minutes

print (race(5,7))