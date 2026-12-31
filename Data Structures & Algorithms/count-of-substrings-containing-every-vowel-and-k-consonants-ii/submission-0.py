class Solution:
    def countOfSubstrings(self, word: str, k: int) -> int:
        vowels = set("aeiou")

        def atLeastK(k):
            count = 0
            left = 0
            consonants = 0
            freq = {}

            for right in range(len(word)):
                ch = word[right]

                if ch in vowels:
                    freq[ch] = freq.get(ch, 0) + 1
                else:
                    consonants += 1

                while len(freq) == 5 and consonants >= k:
                    ch = word[left]

                    if ch in vowels:
                        freq[ch] -= 1
                        if freq[ch] == 0:
                            del freq[ch]
                    else:
                        consonants -= 1

                    left += 1

                count += left

            return count

        return atLeastK(k) - atLeastK(k + 1)
        #time and space is O(n) and O(1) respectively