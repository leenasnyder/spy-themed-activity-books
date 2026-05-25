#!/usr/bin/env python3
"""CLI for generating spy-themed activity worksheets."""

import argparse
import sys
from generators import WorksheetBuilder, AnswerKeyGenerator


def create_sample_worksheet():
    """Create a sample worksheet with multiple activities."""
    builder = WorksheetBuilder("Spy Academy Challenge Pack")
    
    # Add word searches
    builder.add_word_search(size=15, category="agents", word_count=10)
    builder.add_word_search(size=15, category="operations", word_count=8)
    
    # Add cipher challenges
    builder.add_cipher_challenge(cipher_type="caesar")
    builder.add_cipher_challenge(cipher_type="substitution")
    builder.add_cipher_challenge(cipher_type="simple")
    
    return builder.build()


def save_worksheet_and_key(worksheet_data, output_prefix="worksheet"):
    """Save worksheet and answer key to files.
    
    Args:
        worksheet_data: Worksheet data from builder
        output_prefix: Prefix for output files
    """
    # Save worksheet summary
    builder = WorksheetBuilder(worksheet_data['title'])
    builder.activities = worksheet_data['activities']
    
    worksheet_file = f"{output_prefix}.txt"
    with open(worksheet_file, 'w') as f:
        f.write(builder.get_summary())
    
    print(f"✓ Worksheet saved to: {worksheet_file}")
    
    # Save answer key
    answer_gen = AnswerKeyGenerator(worksheet_data)
    answer_key_file = f"{output_prefix}_answer_key.txt"
    with open(answer_key_file, 'w') as f:
        f.write(answer_gen.generate_answer_key())
    
    print(f"✓ Answer key saved to: {answer_key_file}")
    
    # Print preview
    print("\n" + builder.get_summary())
    print("\n" + answer_gen.generate_answer_key())


def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(
        description="Generate spy-themed activity worksheets"
    )
    
    parser.add_argument(
        "--activity",
        choices=["word-search", "cipher"],
        help="Generate a single activity type"
    )
    parser.add_argument(
        "--difficulty",
        choices=["easy", "medium", "hard"],
        default="medium",
        help="Difficulty level"
    )
    parser.add_argument(
        "--output",
        default="worksheet",
        help="Output file prefix (default: worksheet)"
    )
    parser.add_argument(
        "--book",
        action="store_true",
        help="Generate a complete activity book with multiple activities"
    )
    
    args = parser.parse_args()
    
    if args.book:
        print("📚 Generating Spy Activity Book...")
        worksheet = create_sample_worksheet()
        save_worksheet_and_key(worksheet, args.output)
    elif args.activity == "word-search":
        print("🔍 Generating Word Search Puzzle...")
        builder = WorksheetBuilder("Word Search Challenge")
        builder.add_word_search()
        worksheet = builder.build()
        save_worksheet_and_key(worksheet, args.output)
    elif args.activity == "cipher":
        print("🔐 Generating Cipher Challenge...")
        builder = WorksheetBuilder("Cipher Challenge")
        builder.add_cipher_challenge()
        worksheet = builder.build()
        save_worksheet_and_key(worksheet, args.output)
    else:
        # Default: create a sample book
        print("📚 Generating Spy Activity Book (default)...")
        worksheet = create_sample_worksheet()
        save_worksheet_and_key(worksheet, args.output)
    
    print("\n✨ Generation complete!")


if __name__ == "__main__":
    main()
