def index_of_all(readings, target):
    
    
    ans = []
    for i, reading in enumerate(readings):
        if target == reading:
            ans.append(i)


    return ans
