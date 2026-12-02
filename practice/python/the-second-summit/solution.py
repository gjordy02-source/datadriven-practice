def second_largest_no_builtins(nums: list[int]) -> int:
    first = nums[0]
    second = float('-inf')
    for n in nums:
        if n > first:
            second = first
            first = n
        elif first > n > second:
            second = n
         
        

    return second
