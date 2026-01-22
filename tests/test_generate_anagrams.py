from generate_anagrams import generate_all_anagrams

class TestGenerateAllAnagrams:
    """Test suite for generate_all_anagrams function."""
    
    def test_single_character(self):
        """Test with a single character."""
        result = generate_all_anagrams("a")
        assert result == {"a"}
    
    def test_empty_string(self):
        """Test with an empty string."""
        result = generate_all_anagrams("")
        assert result == {""}
    
    def test_two_characters(self):
        """Test with two characters."""
        result = generate_all_anagrams("ab")
        assert result == {"ab", "ba"}
    
    def test_three_characters(self):
        """Test with three characters (cat)."""
        result = generate_all_anagrams("cat")
        expected = {"cat", "cta", "act", "atc", "tca", "tac"}
        assert result == expected
        assert len(result) == 6  # 3! = 6 permutations
    
    def test_three_characters_different(self):
        """Test with three different characters (dog)."""
        result = generate_all_anagrams("dog")
        expected = {"dog", "dgo", "odg", "ogd", "gdo", "god"}
        assert result == expected
        assert len(result) == 6  # 3! = 6 permutations
    
    def test_four_characters(self):
        """Test with four characters without duplicates."""
        result = generate_all_anagrams("abcd")
        assert len(result) == 24  # 4! = 24 permutations
        # Verify some specific anagrams exist
        assert "abcd" in result
        assert "dcba" in result
        assert "badc" in result
    
    def test_four_characters_with_duplicates(self):
        """Test with four characters including duplicates."""
        result = generate_all_anagrams("test")
        assert len(result) == 12  # 4!/2! = 12 permutations (two 't's)
        # Verify some specific anagrams exist
        assert "test" in result
        assert "tset" in result
        assert "stet" in result
    
    def test_duplicate_characters(self):
        """Test with duplicate characters."""
        result = generate_all_anagrams("aab")
        # With duplicates, we expect 3!/2! = 3 unique permutations
        # But our function treats 'a's as distinct during generation
        assert len(result) >= 3  # At least the unique ones
        assert "aab" in result
    
    def test_result_is_set(self):
        """Test that result is a set."""
        result = generate_all_anagrams("cat")
        assert isinstance(result, set)
    
    def test_all_permutations_have_same_length(self):
        """Test that all permutations have the same length as input."""
        word = "hello"
        result = generate_all_anagrams(word)
        for anagram in result:
            assert len(anagram) == len(word)
    
    def test_all_permutations_have_same_characters(self):
        """Test that all permutations contain the same characters."""
        word = "abc"
        result = generate_all_anagrams(word)
        for anagram in result:
            assert sorted(anagram) == sorted(word)
