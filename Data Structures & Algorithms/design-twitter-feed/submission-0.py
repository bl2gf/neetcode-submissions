class Twitter:

    def __init__(self):
        self.userFollowMap = {}
        self.tweetList = []

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetList.append([userId, tweetId])

    def getNewsFeed(self, userId: int) -> List[int]:
        feedUsers = set()
        if userId in self.userFollowMap.keys():
            feedUsers = self.userFollowMap[userId]
        feedUsers.add(userId)
        # print(feedUsers)
        tweetFeed = []
        # print(self.tweetList)
        for i in range(len(self.tweetList)-1, -1, -1):
            tweet = self.tweetList[i]
            # print(tweet)
            if tweet[0] in feedUsers:
                tweetFeed.append(tweet[1])
            if len(tweetFeed) == 10:
                break
        # print("finished getNewsFeed")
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