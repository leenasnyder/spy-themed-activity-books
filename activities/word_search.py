"""Word search puzzle generator."""

import random
from typing import List, Tuple, Dict
from utils.word_bank import get_word_list


class WordSearch:
    """Generate spy-themed word search puzzles."""
    
    DIRECTIONS = [
        (0, 1),    # Right
        (1, 0),    # Down
        (1, 1),    # Diagonal down-right
        (0, -1),   # Left
        (-1, 0),   # Up
        (-1, -1),  # Diagonal up-left
        (1, -1),   # Diagonal down-left
        (-1, 1),   # Diagonal up-right
    ]
    
    def __init__(self, size: int = 15, category: str = "agents"):
        """Initialize word search generator.
        
        Args:
            size: Grid size (size x size)
            category: Word category (agents, locations, operations, etc.)
        """
        self.size = size
        self.category = category
        self.grid = [['' for _ in range(size)] for _ in range(size)]
        self.words_placed = {}
        self.word_list = get_word_list(category)
    
    def generate(self, word_count: int = 10) -> Dict:
        """Generate a word search puzzle.
        
        Args:
            word_count: Number of words to include
            
        Returns:
            Dictionary with puzzle grid, word list, and answer key
        """
        # Select random words
        words = random.sample(self.word_list, min(word_count, len(self.word_list)))
        
        # Place words in grid
        for word in words:
            self._place_word(word)
        
        # Fill remaining spaces with random letters
        self._fill_empty_spaces()
        
        return {
            "grid": self.grid,
            "words": sorted(list(self.words_placed.keys())),
            "answer_key": self.words_placed.copy(),
            "size": self.size,
            "category": self.category
        }
    
    def _place_word(self, word: str, max_attempts: int = 50) -> bool:
        """Place a word in the grid.
        
        Args:
            word: Word to place
            max_attempts: Maximum placement attempts
            
        Returns:
            True if word was placed successfully
        """
        word = word.replace('_', ' ')  # Handle underscores
        
        for _ in range(max_attempts):
            row = random.randint(0, self.size - 1)
            col = random.randint(0, self.size - 1)
            direction = random.choice(self.DIRECTIONS)
            
            if self._can_place_word(word, row, col, direction):
                self._write_word(word, row, col, direction)
                self.words_placed[word] = {
                    "row": row,
                    "col": col,
                    "direction": direction
                }
                return True
        
        return False
    
    def _can_place_word(self, word: str, row: int, col: int, 
                        direction: Tuple[int, int]) -> bool:
        """Check if a word can be placed at a position.
        
        Args:
            word: Word to place
            row: Starting row
            col: Starting column
            direction: Direction tuple (dr, dc)
            
        Returns:
            True if word can be placed
        """
        dr, dc = direction
        
        for i, char in enumerate(word):
            r = row + (i * dr)
            c = col + (i * dc)
            
            # Check bounds
            if r < 0 or r >= self.size or c < 0 or c >= self.size:
                return False
            
            # Check if cell is empty or matches current letter
            if self.grid[r][c] != '' and self.grid[r][c] != char:
                return False
        
        return True
    
    def _write_word(self, word: str, row: int, col: int, 
                    direction: Tuple[int, int]):
        """Write a word to the grid.
        
        Args:
            word: Word to write
            row: Starting row
            col: Starting column
            direction: Direction tuple (dr, dc)
        """
        dr, dc = direction
        
        for i, char in enumerate(word):
            r = row + (i * dr)
            c = col + (i * dc)
            self.grid[r][c] = char
    
    def _fill_empty_spaces(self):
        """Fill empty spaces with random letters."""
        random_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        
        for i in range(self.size):
            for j in range(self.size):
                if self.grid[i][j] == '':
                    self.grid[i][j] = random.choice(random_letters)
    
    def get_printable_grid(self) -> str:
        """Get a printable version of the grid."""
        lines = []
        for row in self.grid:
            lines.append(' '.join(row))
        return '\n'.join(lines)
