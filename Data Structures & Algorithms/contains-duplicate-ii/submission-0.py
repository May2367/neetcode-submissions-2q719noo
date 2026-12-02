class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        hash_table = {}

        for i, num in enumerate(nums):
            if num in hash_table:
                for j in hash_table[num]:
                    if abs(i - j) <= k:
                        return True

                hash_table[num].append(i)
            else:
                hash_table[num] = [i]

        return False