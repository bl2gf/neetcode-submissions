class WordDictionary:

    def __init__(self):
        self.root = PrefixNode()
        

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.characterMap:
                curr.characterMap[c] = PrefixNode()
            curr = curr.characterMap[c]
        curr.isWord = True

    def search(self, word: str) -> bool:
        # debug = False
        # if word == "day":
        #     debug = True

        curr = self.root
        for index, c in enumerate(word):
            # if debug:
            #     print(c, c in curr.characterMap)
            if c == '.':
                if len(curr.characterMap) == 0:
                    return False
                for k, v in curr.characterMap.items():
                    if self.searchHelper(v, word[index+1:]):
                        return True
                return False
            elif c not in curr.characterMap:
                return False
            else:
                curr = curr.characterMap[c]
        return curr.isWord
    
    def searchHelper(self, root, word):
        curr = root
        # if word == "":
        #     return True
        for index, c in enumerate(word):
            if c == '.':
                if len(curr.characterMap) == 0:
                    return False
                for k, v in curr.characterMap.items():
                    if self.searchHelper(v, word[index+1:]):
                        return True
                return False
            elif c not in curr.characterMap:
                return False
            else:
                curr = curr.characterMap[c]
        return curr.isWord


class PrefixNode:
    def __init__(self):
        self.characterMap = {}
        self.isWord = False