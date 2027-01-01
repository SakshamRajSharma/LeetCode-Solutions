class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:

        result = []
        i = 0
        n = len(words)

        while i < n:

            line = []
            line_length = 0

            # Select as many words as possible
            while i < n and line_length + len(words[i]) + len(line) <= maxWidth:
                line.append(words[i])
                line_length += len(words[i])
                i += 1

            # Last line or single word
            if i == n or len(line) == 1:
                current = " ".join(line)
                current += " " * (maxWidth - len(current))

            else:
                total_spaces = maxWidth - line_length
                gaps = len(line) - 1

                spaces = total_spaces // gaps
                extra_spaces = total_spaces % gaps

                current = ""

                for j in range(gaps):
                    current += line[j]
                    current += " " * (spaces + (1 if j < extra_spaces else 0))

                current += line[-1]

            result.append(current)

        return result