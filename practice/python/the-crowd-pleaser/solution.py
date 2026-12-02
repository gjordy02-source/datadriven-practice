def majority_element(nums: list[int]) -> int:
    count = 0
    candidate = 0
    for n in nums:
        if count == 0:
            candidate = n
        if len(nums) // 2:
            count = n
        
            
          






    return candidate
