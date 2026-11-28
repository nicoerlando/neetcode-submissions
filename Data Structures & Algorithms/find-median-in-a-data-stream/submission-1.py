class MedianFinder:

    def __init__(self):
        self.minHeap = []
        self.maxHeap = []
        self.minCount = 0
        self.maxCount = 0

    def addNum(self, num: int) -> None:

        if not self.minHeap or num <= self.minHeap[0]:
            heapq.heappush_max(self.maxHeap, num)
            self.maxCount += 1
        else:
            heapq.heappush(self.minHeap, num)
            self.minCount += 1

        if (self.maxCount - self.minCount >= 2):
            maxToBeMove = heapq.heappop_max(self.maxHeap)
            heapq.heappush(self.minHeap, maxToBeMove)
            self.maxCount -= 1
            self.minCount += 1

        if (self.minCount - self.maxCount >= 2):
            minToBeMove = heapq.heappop(self.minHeap)
            heapq.heappush_max(self.maxHeap, minToBeMove)
            self.maxCount += 1
            self.minCount -= 1

        return

    def findMedian(self) -> float:
        if self.maxCount > self.minCount:
            return float(self.maxHeap[0])
        if self.minCount > self.maxCount:
            return float(self.minHeap[0])
        return (self.maxHeap[0] + self.minHeap[0]) / 2
        
        