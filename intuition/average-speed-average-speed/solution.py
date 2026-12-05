def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip

    t = []

    for i in speeds:
        t.append(60/i)

    total_time = sum(t)
    total_distance = 60*(len(speeds))

    one_speed = total_distance/total_time

    return one_speed

