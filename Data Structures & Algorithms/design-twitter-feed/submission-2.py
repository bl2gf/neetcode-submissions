class Twitter:

    def __init__(self):
        self.userFollowMap = {}
        self.userTweets = {}
        self.tweetNumber = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.userTweets.keys():
            self.userTweets[userId] = [[self.tweetNumber, tweetId]]
        else:
            self.userTweets[userId].append([self.tweetNumber, tweetId])
        self.tweetNumber += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        feedUsers = set()
        if userId in self.userFollowMap.keys():
            feedUsers = self.userFollowMap[userId]
        feedUsers.add(userId)
        feedTweetHeap = []
        for user in feedUsers:
            if user in self.userTweets.keys():
                latestTweetForUser = []
                latestTweetForUser.append(self.userTweets[user][-1][0] * -1)
                latestTweetForUser.append(self.userTweets[user][-1][1])
                idx = len(self.userTweets[user]) - 1
                latestTweetForUser.append(user)
                latestTweetForUser.append(idx)
                feedTweetHeap.append(latestTweetForUser)
        heapq.heapify(feedTweetHeap)
        print(feedTweetHeap)
        

        tweetFeed = []
        while len(tweetFeed) < 10 and len(feedTweetHeap) > 0:
            top = heapq.heappop(feedTweetHeap)
            tweetFeed.append(top[1])
            user = top[2]
            idx = top[3] - 1
            if idx >= 0:
                nextTweetForUser = []
                nextTweetForUser.append(self.userTweets[user][idx][0] * -1)
                nextTweetForUser.append(self.userTweets[user][idx][1])
                nextTweetForUser.append(user)
                nextTweetForUser.append(idx)
                heapq.heappush(feedTweetHeap, nextTweetForUser)
        return tweetFeed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.userFollowMap.keys():
            self.userFollowMap[followerId] = set([followeeId])
        else:
            self.userFollowMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.userFollowMap.keys() and followeeId in self.userFollowMap[followerId]:
            self.userFollowMap[followerId].remove(followeeId)
        else:
            print("no followerId in userFollowMap or user not following followeeId")