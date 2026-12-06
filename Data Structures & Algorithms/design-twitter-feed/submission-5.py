import heapq 
class Twitter:

    def __init__(self):

        self.time = 0
        self.tweetMap = {} # userIDs -> list of [time, tweetIDs]
        self.followMap = {} # userIDs -> (follweeIds)
        
    def postTweet(self, userId: int, tweetId: int) -> None:

        if userId not in self.tweetMap:
            self.tweetMap[userId] = []
        self.tweetMap[userId].append([self.time, tweetId])

        if len(self.tweetMap[userId]) > 10:
            self.tweetMap[userId].pop(0)
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:

        res = []
        maxHeap = []

        users = self.followMap.get(userId, set()).copy()
        users.add(userId)

        for user in users:
            if user in self.tweetMap and self.tweetMap[user]:
                index = len(self.tweetMap[user]) - 1
                time, tweet = self.tweetMap[user][index]
                heapq.heappush(maxHeap, [-time, tweet, user, index - 1])


        while maxHeap and len(res) < 10:
    
            t, latestTweet, user, i = heapq.heappop(maxHeap)
            res.append(latestTweet)
            if i >= 0:
                time, tweet = self.tweetMap[user][i]
                heapq.heappush(maxHeap, [-time, tweet, user, i - 1])
        return res


    def follow(self, followerId: int, followeeId: int) -> None:

        if followerId != followeeId:
            if followerId not in self.followMap:
                self.followMap[followerId] = set()
            self.followMap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:

        if followerId in self.followMap:
            self.followMap[followerId].discard(followeeId)

        
