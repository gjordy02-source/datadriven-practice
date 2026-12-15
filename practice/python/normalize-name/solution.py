def normalize_name(name: str) -> str:
    
    name = name.split()
    ans = []
    for i in name:
        ans.append(i.capitalize())
    x = ' '.join(ans)
   
    
    
    return x
