def safe_divide_batch(pairs: list) -> list:
    # pairs: list of [numerator, denominator]
    # Return float result, 'division by zero', or 'invalid input'
    
    results = []
    
    for key, value in pairs:
        if isinstance(key, (float,int)) == False or isinstance(value, (float,int)) == False:
            results.append("invalid input")
            continue
        if value == 0:
            results.append("division by zero")
            continue
        else:
            results.append(key/value)
            continue






    return results
