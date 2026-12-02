class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        srsc_color = image[sr][sc]

        if srsc_color == color:
            return image
        else:
            image[sr][sc] = color

        directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]
        q = collections.deque()

        q.append([sr, sc])

        while q:
            curr_idx = q.popleft()

            for idx in directions:
                r, c = curr_idx[0] + idx[0], curr_idx[1] + idx[1]

                if (
                    r < 0 or c < 0 or
                    r > len(image) - 1 or c >= len(image[0]) or
                    image[r][c] != srsc_color
                ):
                    continue
                else:
                    image[r][c] = color
                    q.append((r, c))
            
        return image
        
# O(m * n) Time, O(m * n) Space
