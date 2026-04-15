from typing import List
def twoSum(nums: List[int], target:int)-> List[int]: 
    ansList = []
    for i in range(0, len(nums)):
        for j in range(i+1, len(nums) ):
            if nums[i] + nums[j] == target:
                ansList.append(i)
                ansList.append(j)
                return ansList       
    return
