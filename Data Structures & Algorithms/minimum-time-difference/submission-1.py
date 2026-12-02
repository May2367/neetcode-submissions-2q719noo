class Solution:
    def findMinDifference(self, timePoints: List[str]) -> int:
        int_times = []

        for time in timePoints:
            curr_time = ((int) (time[0] + time[1])) * 60
            curr_time += (int) (time[3] + time[4])

            int_times.append(curr_time)

        int_times.sort()

        min_dist = 1440

        for i in range(len(int_times)):
            time_1 = int_times[i]
            time_2 = int_times[(i + 1) % (len(int_times))]

            if time_1 <= time_2:
                curr_dist = time_2 - time_1
            else:
                curr_dist = time_2 + 1440 - time_1

            if curr_dist < min_dist:
                min_dist = curr_dist

        return min_dist

# O(nlogn) Time, O(n) Space
