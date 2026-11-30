def first_failing_reading(readings):
    for i in readings:
        if i <= 0:
            return readings.index(i)
    else:
        return -1
