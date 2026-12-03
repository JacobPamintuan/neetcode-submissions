class Twitter:

    def __init__(self):
        self.count = 0
        self.follows = defaultdict(set)
        self.tweets = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        
        self.tweets[userId].append([self.count, tweetId])
        self.count -= 1


    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = []
        heapq.heapify(minHeap)

        for followeeId in self.follows[userId]:
            for count, tweetId in self.tweets[followeeId]:
                heapq.heappush(minHeap, (count, tweetId))

        for count, tweetId in self.tweets[userId]:
            heapq.heappush(minHeap, (count, tweetId))


        for i in range(10):
            if minHeap:
                res.append(heapq.heappop(minHeap)[1])
            else:
                break

        return res

        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)
