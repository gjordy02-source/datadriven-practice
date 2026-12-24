def find_intersection(list1: list, list2: list) -> list:
    
    lst = []
    for i in list1:
        for j in list2:
            if j == i:
                lst.append(j)
    
    ans = sorted(list(set(lst)))
    
    return ans
