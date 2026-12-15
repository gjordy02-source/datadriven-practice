def the_crowd_splitter(nums: list[int]):
    
    return max(set(nums), key=nums.count)
