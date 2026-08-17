def get_first_unique(s):
    if not s:
        return "-1"
        
    freq = {}
    # first pass to count characters
    for char in s:
        freq[char] = freq.get(char, 0) + 1
        
    # secnd pass to find the frist one that appear exactly once
    for char in s:
        if freq[char] == 1:
            return char
            
    return '-1'

if __name__ == '__main__':
    # testing the examples and some edge cases
    test_cases = {
        "swiss": "w",
        'aabbcc': "-1",
        "programming": "p",
        "": "-1",
        "a": "a",
        "zzzz": "-1",
        "a b c a b": "c",
        "AbCabc": "A",
        "1231234": "4",
        "!@#!@": "#"
    }
    
    for string, expected in test_cases.items():
        ans = get_first_unique(string)
        if ans == expected:
            print(f"passed: '{string}' -> {ans}")
        else:
            print(f"Failed: '{string}', got {ans} insted of {expected}")
