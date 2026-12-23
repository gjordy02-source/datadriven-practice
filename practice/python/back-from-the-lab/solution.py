def flatten(nested):
    output = []
    
    for n in nested:
        if isinstance(n, list):
           output.extend(n)
        else:
            output.append(n)

    return output
