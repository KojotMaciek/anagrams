# Anagrams Generator

A Python program that generates all permutations (anagrams) of a given word using a recursive algorithm.

## Description

This project provides a recursive solution to generate all possible anagrams of any input word. An anagram is a rearrangement of the letters of a word to form a different word or combination of letters.

## Algorithm

The program uses a recursive divide-and-conquer approach:

1. **Base Case**: If the word has 1 or fewer characters, return it as-is (no permutations possible)
2. **Recursive Case**:
   - Iterate through each character position in the word
   - Remove the current character from the word
   - Recursively find all permutations of the remaining characters
   - Prepend the current character to each permutation
   - Collect all unique anagrams in a set

### Example: "cat"
- Take 'c', find permutations of "at" → ["at", "ta"]
- Combine 'c' with each → ["cat", "cta"]
- Take 'a', find permutations of "ct" → ["ct", "tc"]
- Combine 'a' with each → ["act", "atc"]
- Take 't', find permutations of "ca" → ["ca", "ac"]
- Combine 't' with each → ["tca", "tac"]
- **Result**: `{'cat', 'cta', 'act', 'atc', 'tca', 'tac'}`

## Complexity Analysis

- **Time Complexity**: O(n! × n) where n is the length of the word
- **Space Complexity**: O(n! × n) for storing all permutations

## Usage

### Running the Program

```bash
python3 generate_anagrams.py
```

This will generate anagrams for the sample string "cat" and display the results.

### Using as a Module

```python
from generate_anagrams import generate_all_anagrams

# Generate anagrams for a word
word = "dog"
anagrams = generate_all_anagrams(word)
print(anagrams)  # {'dog', 'dgo', 'odg', 'ogd', 'gdo', 'god'}
```

## Testing

Run the test suite to validate the implementation:

```bash
pytest -v
```

The test suite includes:
- Edge cases (empty string, single character)
- Basic functionality tests
- Duplicate character handling
- Result type and structure validation
- Character composition verification

All tests should pass successfully.

## Project Structure

```
anagrams/
├── generate_anagrams.py      # Main script with anagram generator function
├── tests/
│   └── test_generate_anagrams.py  # Unit tests
├── pytest.ini                 # Pytest configuration
├── .gitignore                 # Git ignore file
└── README.MD                  # This file
```

## Requirements

- Python 3.6+
- pytest (for running tests)

## Features

- ✅ Recursive algorithm implementation
- ✅ Comprehensive inline comments
- ✅ Detailed algorithm documentation
- ✅ Full unit test coverage
- ✅ Edge case handling
- ✅ Type hints

## License

This project is open source and available for educational purposes.
