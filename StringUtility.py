class StringUtility:

    @staticmethod
    def uppercase(s):
        return s.upper()

    @staticmethod
    def lowercase(s):
        return s.lower()

    @staticmethod
    def reverse(s):
        return s[::-1]

    @staticmethod
    def count(s):
        return len(s)

    @staticmethod
    def palindrome(s):
        return s == s[::-1]


text = input("Enter a string: ")

print("Uppercase:", StringUtility.uppercase(text))
print("Lowercase:", StringUtility.lowercase(text))
print("Reverse:", StringUtility.reverse(text))
print("Length:", StringUtility.count(text))
print("Palindrome:", StringUtility.palindrome(text))