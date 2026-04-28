class Solution(object):
    def countHillValley(self, nums):
        clean_nums = [nums[0]]
        for i in range(1,len(nums)):
            if nums[i] != nums[i-1]:
                clean_nums.append(nums[i])

        count = 0
        for i in range(1,len(clean_nums)-1):
            if clean_nums[i] > clean_nums[i-1] and clean_nums[i] > clean_nums[i+1]:
                count +=1
            elif clean_nums[i] < clean_nums[i-1] and clean_nums[i] < clean_nums[i+1]:
                count +=1
            

        return count

nums = [2,4,1,1,6,5]

l1 = Solution()
print(l1.countHillValley(nums))