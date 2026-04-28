# 2. Subarrays with given sum

def SubarraySum(nums,k):
    count = 0

    prefix_sum = 0
    prefix_sum_count = {0:1}

    for num in nums:

        prefix_sum += num
        if (prefix_sum - k) in prefix_sum_count:
            count += prefix_sum_count[prefix_sum - k]
        if prefix_sum in prefix_sum_count:
            prefix_sum_count[prefix_sum] += 1
        else:
            prefix_sum_count[prefix_sum] = 1

    return count



arr = [1,1,1]
k = 2
print(SubarraySum(arr,k))