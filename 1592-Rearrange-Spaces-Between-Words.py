class Solution:
    def reorderSpaces(self, text: str) -> str:

        # Step 1: Count total spaces
        total_spaces = text.count(' ')

        # Step 2: Extract words
        words = text.split()

        n = len(words)

        # Step 3: Handle single word
        if n == 1:
            return words[0] + ' ' * total_spaces

        # Step 4: Calculate spaces between words
        spaces_between = total_spaces // (n - 1)
        extra_spaces = total_spaces % (n - 1)

        # Step 5: Join words with equal spaces
        result = (' ' * spaces_between).join(words)

        # Step 6: Add remaining spaces at the end
        result += ' ' * extra_spaces

        return result
