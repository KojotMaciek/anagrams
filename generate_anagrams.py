def generate_all_anagrams(word: str) -> set[str]:
    """
    Generate all permutations (anagrams) of a word recursively.
    
    Algorithm explanation:
    - Base case: If the word has 1 or fewer characters, return it as-is (no permutations possible)
    - Recursive case: 
      1. Iterate through each character in the word
      2. Remove the current character from the word (remaining = word without current char)
      3. Recursively find all permutations of the remaining characters
      4. For each permutation, prepend the current character to create new anagrams
      5. Add all generated anagrams to the result set
    
    Example: For "cat"
    - Take 'c', find permutations of "at" → ["at", "ta"]
    - Combine 'c' with each → ["cat", "cta"]
    - Take 'a', find permutations of "ct" → ["ct", "tc"]
    - Combine 'a' with each → ["act", "atc"]
    - Take 't', find permutations of "ca" → ["ca", "ac"]
    - Combine 't' with each → ["tca", "tac"]
    - Result: {"cat", "cta", "act", "atc", "tca", "tac"}
    
    Time Complexity: O(n! * n) where n is the length of the word
    Space Complexity: O(n! * n) for storing all permutations
    """
    if len(word) <= 1:  # Base case: single character or empty string
        return {word}
    
    anagrams = set()  # Store unique anagrams
    for i, char in enumerate(word):  # Iterate through each character position
        # Remove current character and get all permutations of remaining
        remaining = word[:i] + word[i+1:]  # Extract substring without current char
        for perm in generate_all_anagrams(remaining):  # Recursively get permutations
            anagrams.add(char + perm)  # Prepend current char to each permutation
    return anagrams  # Return all unique anagrams as a set

def main():
    sample_string = "cat"  # Sample word to generate anagrams for
    print(f"Generating anagrams for: {sample_string}")
    anagrams = generate_all_anagrams(sample_string)  # Call function to get all anagrams
    print(f"Result: {anagrams}")  # Display the final result

if __name__ == "__main__":
    main()
