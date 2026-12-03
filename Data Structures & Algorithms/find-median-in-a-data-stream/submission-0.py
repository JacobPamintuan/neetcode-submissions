import bisect
class MedianFinder:

    def __init__(self):
        self.nums = []

    def addNum(self, num: int) -> None:
        bisect.insort(self.nums, num)

    def findMedian(self) -> float:
        n = len(self.nums)

        if n % 2 == 0:
            return (
                (self.nums[n//2] + self.nums[n//2-1])/2
            )
        else:
            return self.nums[n // 2]
        
        