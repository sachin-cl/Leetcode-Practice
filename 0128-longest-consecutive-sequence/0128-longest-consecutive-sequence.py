class Solution(object):
    def longestConsecutive(self, nums):
        numset = set(nums)
        total = 0
        for num in numset:
            if num - 1 not in numset:
                count = 1
                while num + 1 in numset:
                    count += 1
                    num += 1

                total = max(total, count)

        return total