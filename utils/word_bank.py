"""Spy-themed word banks for activities."""

SPY_WORDS = {
    "agents": [
        "AGENT", "SPY", "OPERATIVE", "HANDLER", "MOLE", "ASSET", 
        "CONTACT", "DOUBLE_AGENT", "SLEEPER", "DEFECTOR"
    ],
    "locations": [
        "HEADQUARTERS", "SAFEHOUSE", "EMBASSY", "CHECKPOINT", "BUNKER",
        "COMPOUND", "CHECKPOINT", "LABORATORY", "VAULT", "LAIR"
    ],
    "operations": [
        "INFILTRATE", "EXTRACT", "SURVEIL", "DECODE", "ENCRYPT",
        "INTERCEPT", "ESTABLISH", "CONFIRM", "ANALYZE", "RETRIEVE"
    ],
    "equipment": [
        "MICROFILM", "RADIO", "CAMERA", "PASSPORT", "BRIEFCASE",
        "GADGET", "DETECTOR", "SCRAMBLER", "BEACON", "DECODER"
    ],
    "actions": [
        "EVADE", "PURSUE", "CAPTURE", "ESCAPE", "INTERCEPT", "DECODE",
        "ENCRYPT", "TRACE", "MONITOR", "INVESTIGATE"
    ],
    "skills": [
        "STEALTH", "HACKING", "LANGUAGES", "LOCKPICKING", "DISGUISE",
        "PILOTING", "COMBAT", "ESPIONAGE", "DECEPTION", "ANALYSIS"
    ]
}

CRYPTOGRAPHY_WORDS = [
    "CIPHER", "CODE", "ENCRYPTED", "DECRYPTED", "MESSAGE", "SECRET",
    "ALGORITHM", "KEY", "PASSWORD", "STEGANOGRAPHY", "PLAINTEXT", "CIPHERTEXT"
]

INTELLIGENCE_WORDS = [
    "INTELLIGENCE", "CLASSIFIED", "CONFIDENTIAL", "SECURE", "COVERT",
    "CLASSIFIED", "MISSION", "BRIEFING", "DEBRIEF", "INTELLIGENCE"
]

def get_word_list(category="all", count=None):
    """Get a word list by category."""
    if category == "all":
        all_words = []
        for words in SPY_WORDS.values():
            all_words.extend(words)
        all_words.extend(CRYPTOGRAPHY_WORDS)
        all_words.extend(INTELLIGENCE_WORDS)
        words = list(set(all_words))
    else:
        words = SPY_WORDS.get(category, [])
    
    if count:
        return words[:count]
    return words
