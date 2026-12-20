class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        cnt = Counter(s)
        if max(cnt.values()) < 2:
            return 0
        arraySet= set()
        for char, count in cnt.items():
            if (count < 2):
                continue
            i = s.find(char)
            for j in range(i + 1, len(s)):
                if s[j] == char and j - i >= 2:
                    for mid in s[i + 1:j]:
                        arraySet.add(char + mid + char)
        return len(arraySet)
