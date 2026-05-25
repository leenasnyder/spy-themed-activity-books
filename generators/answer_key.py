"""Answer key generator for worksheets."""

from typing import Dict, List


class AnswerKeyGenerator:
    """Generate answer keys for worksheets."""
    
    def __init__(self, worksheet_data: Dict):
        """Initialize answer key generator.
        
        Args:
            worksheet_data: Worksheet data from WorksheetBuilder
        """
        self.worksheet_data = worksheet_data
    
    def generate_answer_key(self) -> str:
        """Generate complete answer key.
        
        Returns:
            Formatted answer key text
        """
        key = f"\n{'='*60}\n"
        key += f"ANSWER KEY: {self.worksheet_data['title']}\n"
        key += f"{'='*60}\n\n"
        
        for i, activity in enumerate(self.worksheet_data['activities'], 1):
            key += self._format_activity_answer(i, activity)
            key += "\n" + "-"*60 + "\n\n"
        
        return key
    
    def _format_activity_answer(self, number: int, activity: Dict) -> str:
        """Format answer for a single activity.
        
        Args:
            number: Activity number
            activity: Activity data
            
        Returns:
            Formatted answer
        """
        answer = f"ANSWER {number}: {activity['title']}\n\n"
        
        if activity['type'] == 'word_search':
            answer += self._format_word_search_answer(activity['data'])
        elif activity['type'] == 'cipher':
            answer += self._format_cipher_answer(activity['data'])
        
        return answer
    
    def _format_word_search_answer(self, data: Dict) -> str:
        """Format word search answer.
        
        Args:
            data: Word search puzzle data
            
        Returns:
            Formatted answer
        """
        answer = "Words found:\n"
        for word, info in sorted(data['answer_key'].items()):
            direction_name = self._get_direction_name(info['direction'])
            answer += f"  • {word} (Row {info['row']}, Col {info['col']}, {direction_name})\n"
        
        return answer
    
    def _format_cipher_answer(self, data: Dict) -> str:
        """Format cipher answer.
        
        Args:
            data: Cipher challenge data
            
        Returns:
            Formatted answer
        """
        answer = f"Encrypted: {data['challenge']}\n"
        answer += f"Decrypted: {data['answer']}\n"
        
        if 'shift' in data:
            answer += f"Shift: {data['shift']}\n"
        elif 'key' in data:
            answer += f"Key: {data['key']}\n"
        elif 'mapping' in data:
            answer += f"Code Mapping: A=01, B=02, C=03, etc.\n"
        
        return answer
    
    @staticmethod
    def _get_direction_name(direction: tuple) -> str:
        """Convert direction tuple to name.
        
        Args:
            direction: Direction tuple (dr, dc)
            
        Returns:
            Direction name
        """
        directions = {
            (0, 1): "Right",
            (1, 0): "Down",
            (1, 1): "Diagonal ↘",
            (0, -1): "Left",
            (-1, 0): "Up",
            (-1, -1): "Diagonal ↖",
            (1, -1): "Diagonal ↙",
            (-1, 1): "Diagonal ↗",
        }
        return directions.get(direction, "Unknown")
    
    def get_answer_key_dict(self) -> Dict:
        """Get answer key as structured dictionary.
        
        Returns:
            Dictionary with answer information
        """
        answers = {
            "title": f"Answer Key: {self.worksheet_data['title']}",
            "answers": []
        }
        
        for i, activity in enumerate(self.worksheet_data['activities'], 1):
            if activity['type'] == 'word_search':
                answers['answers'].append({
                    "number": i,
                    "type": "word_search",
                    "title": activity['title'],
                    "answer": activity['data']['answer_key']
                })
            elif activity['type'] == 'cipher':
                answers['answers'].append({
                    "number": i,
                    "type": "cipher",
                    "title": activity['title'],
                    "challenge": activity['data']['challenge'],
                    "answer": activity['data']['answer']
                })
        
        return answers
