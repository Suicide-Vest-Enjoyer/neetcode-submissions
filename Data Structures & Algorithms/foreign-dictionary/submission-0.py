class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        level = {}
        char = {}

        for word in words:
            for ch in word:
                if ch not in char:
                    char[ch] = set()
                    level[ch] = 0

        for i in range(len(words) - 1):
            w1 = words[i]
            w2 = words[i + 1]

            if len(w1) > len(w2) and w1.startswith(w2):
                return ""

            for j in range(min(len(w1), len(w2))):
                if w1[j] != w2[j]:
                    if w2[j] not in char[w1[j]]:
                        char[w1[j]].add(w2[j])
                        level[w2[j]] += 1
                    break

        res = ""
        que = deque()

        for key in level:
            if level[key] == 0:
                que.append(key)

        while que:
            x = que.popleft()
            res += x

            for i in char[x]:
                level[i] -= 1
                if level[i] == 0:
                    que.append(i)

        if len(res) != len(char):
            return ""

        return res