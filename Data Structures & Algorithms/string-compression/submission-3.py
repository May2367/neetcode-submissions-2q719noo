class Solution:
    def compress(self, chars: List[str]) -> int:
        i, ptr = 0, 0

        while i < len(chars):
            curr_char = chars[i]
            curr_pos = i
            
            chars[ptr] = curr_char
            ptr += 1

            i += 1
            while i < len(chars) and curr_char == chars[i]:
                i += 1

            if i - curr_pos > 1:
                group_len = str (i - curr_pos)

                for j in range(len(group_len)):
                    chars[ptr] = group_len[j]
                    ptr += 1

        while len(chars) != ptr:
            chars.pop()

        return len(chars)

# O(n) Time, O(1) Space
