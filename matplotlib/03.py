from collections import OrderedDict

def check_order(input_str, pattern):
    # Create an OrderedDict to store the order of characters in the pattern
    pattern_order = OrderedDict.fromkeys(pattern)

    # Initialize an iterator for the pattern order
    pattern_iter = iter(pattern_order)

    # Iterate through the characters in the input string
    for char in input_str:
        # Check if the current character matches the next character in the pattern order
        if char == next(pattern_iter, None):
            continue
        else:
            return False

    # Check if all characters in the pattern have been matched in order
    return next(pattern_iter, None) is None

# Example usage:
input_string = "hello world"
pattern = "hlo"

result = check_order(input_string, pattern)
print(result)
