class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # Problem with this solution is it only works if the values get sequentially larger
        # [1,2], [2,6], [4,7], [6,8]
        if not intervals:
            return 0

        intervals.sort(key=lambda x: x[0])
        # print(intervals)
        previous = intervals[0]
        res = 0
        
        for start, end in intervals[1:]:
            # print(previous, start, end)
            if previous[1] <= start:
                previous = [start, end]
            
            else:
                if previous[1] > end:
                    previous = [start, end]
                    res += 1
                else:
                    res += 1
                
            
            # print(res)
                
        return res