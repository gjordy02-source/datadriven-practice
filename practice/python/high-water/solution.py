def high_water_marks(readings):
    ans = []
   
    if not readings:
        return []
    
    highest = readings[0]
    for read in readings:
        if read > highest:
            highest = read
            ans.append(highest)
        else:
            ans.append(highest)

    return ans
