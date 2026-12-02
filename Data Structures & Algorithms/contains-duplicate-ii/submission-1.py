class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        window = collections.deque()

        for i in range(len(nums)):
            curr = nums[i]

            if curr in window:
                return True
            
            window.append(curr)

            if len(window) == k + 1:
                window.popleft()

        return False
