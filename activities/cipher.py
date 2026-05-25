"""Cipher and code challenge generator."""

import random
import string
from typing import Dict, Tuple


class CipherChallenge:
    """Generate cipher and code-breaking challenges."""
    
    def __init__(self, challenge_type: str = "substitution"):
        """Initialize cipher challenge.
        
        Args:
            challenge_type: Type of cipher (substitution, caesar, simple)
        """
        self.challenge_type = challenge_type
    
    def caesar_cipher(self, text: str, shift: int = None) -> Dict:
        """Generate a Caesar cipher challenge.
        
        Args:
            text: Message to encode
            shift: Shift amount (randomly chosen if None)
            
        Returns:
            Dictionary with challenge and answer
        """
        if shift is None:
            shift = random.randint(1, 25)
        
        encrypted = ""
        for char in text.upper():
            if char.isalpha():
                shifted = (ord(char) - ord('A') + shift) % 26
                encrypted += chr(shifted + ord('A'))
            else:
                encrypted += char
        
        return {
            "type": "Caesar Cipher",
            "challenge": encrypted,
            "hint": f"Shift: {shift} positions",
            "answer": text.upper(),
            "shift": shift
        }
    
    def substitution_cipher(self, text: str, key: str = None) -> Dict:
        """Generate a substitution cipher challenge.
        
        Args:
            text: Message to encode
            key: Substitution key (randomly generated if None)
            
        Returns:
            Dictionary with challenge and answer
        """
        alphabet = string.ascii_uppercase
        
        if key is None:
            key_list = list(alphabet)
            random.shuffle(key_list)
            key = ''.join(key_list)
        
        # Create mapping
        mapping = {alphabet[i]: key[i] for i in range(26)}
        
        encrypted = ""
        for char in text.upper():
            if char.isalpha():
                encrypted += mapping[char]
            else:
                encrypted += char
        
        return {
            "type": "Substitution Cipher",
            "challenge": encrypted,
            "hint": "Each letter is replaced with another consistently",
            "answer": text.upper(),
            "key": key
        }
    
    def simple_code(self, text: str) -> Dict:
        """Generate a simple number code challenge.
        
        Args:
            text: Message to encode
            
        Returns:
            Dictionary with challenge and answer
        """
        # A=01, B=02, etc.
        code_mapping = {chr(65 + i): f"{i+1:02d}" for i in range(26)}
        
        encrypted = ""
        for char in text.upper():
            if char.isalpha():
                encrypted += code_mapping[char] + " "
            elif char == ' ':
                encrypted += "| "
            else:
                encrypted += char + " "
        
        return {
            "type": "Number Code",
            "challenge": encrypted.strip(),
            "hint": "A=01, B=02, C=03, etc.",
            "answer": text.upper(),
            "mapping": code_mapping
        }
    
    def generate(self, text: str) -> Dict:
        """Generate a cipher challenge based on type.
        
        Args:
            text: Message to encode
            
        Returns:
            Dictionary with challenge and answer
        """
        if self.challenge_type == "caesar":
            return self.caesar_cipher(text)
        elif self.challenge_type == "substitution":
            return self.substitution_cipher(text)
        elif self.challenge_type == "simple":
            return self.simple_code(text)
        else:
            return self.simple_code(text)


class EspionageMessages:
    """Pre-made spy-themed messages for challenges."""
    
    MESSAGES = [
        "AGENT INFILTRATED ENEMY HEADQUARTERS",
        "CLASSIFIED INTELLIGENCE RECOVERED",
        "MISSION ACCOMPLISHED SAFELY EXTRACTED",
        "DECODE THIS MESSAGE URGENTLY",
        "ENCRYPTED FILES DISCOVERED",
        "SPY NETWORK COMPROMISED",
        "RENDEZVOUS AT CHECKPOINT ALPHA",
        "ENEMY DETECTED RETREAT IMMEDIATELY",
        "SECRET PASSWORD IS CONFIDENTIAL"
    ]
    
    @staticmethod
    def get_random_message() -> str:
        """Get a random spy-themed message."""
        return random.choice(EspionageMessages.MESSAGES)
