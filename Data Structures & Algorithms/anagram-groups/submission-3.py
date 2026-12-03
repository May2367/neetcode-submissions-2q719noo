class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_set = {}

        for string in strs:
            freq = [0] * 26
            for char in string:
                freq[ord(char) - ord('a')] += 1

            key = tuple(freq)

            if key in hash_set:
                hash_set[key].append(string)
            else:
                hash_set[key] = [string]

        return list(hash_set.values())

# O(n * k) time, O(n) Space
