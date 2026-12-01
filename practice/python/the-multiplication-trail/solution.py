def cumulative_product(nums: list) -> list:
    output = []
    x = 1
    
    for num in nums:
        x = num*x
        output.append(x)

    return output
