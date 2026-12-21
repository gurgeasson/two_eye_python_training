'''
Instructions

BUG Fix

def reverse_repeat(text times):
  reversed_text = text.reverse()
  result = reversed_text * "times"
  return result

Define a function called reverse_repeat.
Accept two input parameters called text (string) and times (integer).
Reverse the string.
Repeat it the given number of times.
Return the final string.
Fix all 3 bugs.
Optional: Improve the code using simple best practices.
'''

def reverse_repeat(text, times):
    reversed_text = text[::-1]
    result = reversed_text * times
    return result

'''
My first interpretation
# def reverse_repeat(text, times):
#     while times > 0:
#         reversed = ""
#         for char in string:
#             reversed = char + reversed
#         print (reversed)

#         text = reversed

#         integer -= 1
'''

if __name__ == "__main__":
    print(reverse_repeat("abcd", 3))
