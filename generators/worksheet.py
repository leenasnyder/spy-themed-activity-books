"""Worksheet builder for combining activities."""

from typing import List, Dict
from activities import WordSearch, CipherChallenge, EspionageMessages


class WorksheetBuilder:
    """Build complete worksheets with multiple activities."""
    
    def __init__(self, title: str = "Spy Activity Worksheet"):
        """Initialize worksheet builder.
        
        Args:
            title: Worksheet title
        """
        self.title = title
        self.activities = []
    
    def add_word_search(self, size: int = 15, category: str = "agents", 
                        word_count: int = 10) -> "WorksheetBuilder":
        """Add a word search activity.
        
        Args:
            size: Grid size
            category: Word category
            word_count: Number of words
            
        Returns:
            Self for method chaining
        """
        ws = WordSearch(size, category)
        puzzle = ws.generate(word_count)
        
        self.activities.append({
            "type": "word_search",
            "title": f"Word Search: {category.title()}",
            "data": puzzle,
            "instructions": "Find and circle all the words hidden in the grid. Words can go horizontally, vertically, or diagonally."
        })
        
        return self
    
    def add_cipher_challenge(self, cipher_type: str = "caesar", 
                            message: str = None) -> "WorksheetBuilder":
        """Add a cipher challenge.
        
        Args:
            cipher_type: Type of cipher (caesar, substitution, simple)
            message: Message to encode (random if None)
            
        Returns:
            Self for method chaining
        """
        if message is None:
            message = EspionageMessages.get_random_message()
        
        cipher = CipherChallenge(cipher_type)
        challenge = cipher.generate(message)
        
        self.activities.append({
            "type": "cipher",
            "title": challenge["type"],
            "data": challenge,
            "instructions": f"Decode this message. {challenge['hint']}"
        })
        
        return self
    
    def build(self) -> Dict:
        """Build the complete worksheet.
        
        Returns:
            Dictionary with worksheet data
        """
        return {
            "title": self.title,
            "activities": self.activities,
            "total_activities": len(self.activities)
        }
    
    def get_summary(self) -> str:
        """Get a text summary of the worksheet.
        
        Returns:
            Formatted summary
        """
        summary = f"\n{'='*50}\n"
        summary += f"{self.title}\n"
        summary += f"{'='*50}\n\n"
        
        for i, activity in enumerate(self.activities, 1):
            summary += f"{i}. {activity['title']}\n"
            summary += f"   {activity['instructions']}\n\n"
        
        return summary
