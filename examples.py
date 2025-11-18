"""
Example usage of the integrated ISL-to-Konkani translation system.

This script demonstrates various ways to use the integration programmatically.
You can use these examples as templates for your own applications.
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from integrated_translator import ISLToKonkaniTranslator
from utils import print_system_info, print_model_status, optimize_for_inference


def example_1_basic_usage():
    """
    Example 1: Basic usage - translate a single sentence.
    """
    print("\n" + "="*60)
    print("EXAMPLE 1: Basic Usage")
    print("="*60 + "\n")
    
    # Create translator
    translator = ISLToKonkaniTranslator()
    
    # Load models
    translator.load_models()
    
    # Translate a single sentence
    english_text = "hello"
    konkani_text = translator.translate_english_to_konkani(english_text)
    
    print(f"English:  {english_text}")
    print(f"Konkani:  {konkani_text}")
    
    # Cleanup
    translator.unload_models()
    
    print("\n✓ Example 1 complete\n")


def example_2_batch_translation():
    """
    Example 2: Batch translation - process multiple sentences.
    """
    print("\n" + "="*60)
    print("EXAMPLE 2: Batch Translation")
    print("="*60 + "\n")
    
    # Create translator with batch processing
    translator = ISLToKonkaniTranslator(batch_size=4)
    translator.load_models()
    
    # List of English sentences
    english_sentences = [
        "hello",
        "good morning",
        "thank you",
        "goodbye",
        "how are you"
    ]
    
    print(f"Translating {len(english_sentences)} sentences...\n")
    
    # Translate batch
    konkani_translations = translator.translate_batch(english_sentences)
    
    # Display results
    print("Results:")
    print("-" * 60)
    for eng, kon in zip(english_sentences, konkani_translations):
        print(f"{eng:20s} → {kon}")
    print("-" * 60)
    
    # Cleanup
    translator.unload_models()
    
    print("\n✓ Example 2 complete\n")


def example_3_file_translation():
    """
    Example 3: File-based translation.
    """
    print("\n" + "="*60)
    print("EXAMPLE 3: File Translation")
    print("="*60 + "\n")
    
    # Create sample input file
    input_file = "example_input.txt"
    output_file = "example_output.txt"
    
    print(f"Creating sample input file: {input_file}")
    with open(input_file, 'w', encoding='utf-8') as f:
        f.write("hello\n")
        f.write("good morning\n")
        f.write("thank you\n")
    
    # Create translator
    translator = ISLToKonkaniTranslator()
    
    # Translate file
    print(f"Translating from {input_file} to {output_file}...\n")
    translator.translate_from_file(input_file, output_file)
    
    # Show results
    print("\nOutput file contents:")
    print("-" * 60)
    with open(output_file, 'r', encoding='utf-8') as f:
        print(f.read())
    print("-" * 60)
    
    print("\n✓ Example 3 complete\n")
    
    # Cleanup files (optional)
    # os.remove(input_file)
    # os.remove(output_file)


def example_4_contextual_learning():
    """
    Example 4: Using contextual learning with ISL embeddings.
    """
    print("\n" + "="*60)
    print("EXAMPLE 4: Contextual Learning")
    print("="*60 + "\n")
    
    # Create translator with contextual learning enabled
    translator = ISLToKonkaniTranslator(enable_contextual_learning=True)
    translator.load_models()
    
    # Get ISL embeddings model
    embedding_model = translator.get_isl_embeddings()
    
    if embedding_model:
        print("✓ ISL embedding model extracted")
        print(f"  Model inputs:  {embedding_model.input.shape}")
        print(f"  Model outputs: {embedding_model.output.shape}")
    else:
        print("✗ Could not extract ISL embeddings")
    
    # Translate with context (basic for now)
    english_text = "good morning"
    konkani_text = translator.translate_english_to_konkani(english_text)
    
    print(f"\nTranslation with context:")
    print(f"  English:  {english_text}")
    print(f"  Konkani:  {konkani_text}")
    
    # Cleanup
    translator.unload_models()
    
    print("\n✓ Example 4 complete\n")


def example_5_performance_monitoring():
    """
    Example 5: Monitor translation performance and statistics.
    """
    print("\n" + "="*60)
    print("EXAMPLE 5: Performance Monitoring")
    print("="*60 + "\n")
    
    # Create translator
    translator = ISLToKonkaniTranslator()
    translator.load_models()
    
    # Perform several translations
    test_sentences = [
        "hello",
        "good morning",
        "thank you",
        "goodbye",
        "how are you"
    ]
    
    print("Performing translations and monitoring performance...\n")
    
    for sentence in test_sentences:
        translation = translator.translate_english_to_konkani(sentence)
        print(f"  {sentence} → {translation}")
    
    # Show statistics
    print()
    translator.show_statistics()
    
    # Show memory usage
    from utils import print_memory_usage
    print_memory_usage()
    
    # Cleanup
    translator.unload_models()
    
    print("\n✓ Example 5 complete\n")


def example_6_custom_configuration():
    """
    Example 6: Custom configuration for specific use cases.
    """
    print("\n" + "="*60)
    print("EXAMPLE 6: Custom Configuration")
    print("="*60 + "\n")
    
    # Configuration for high-accuracy mode
    print("High-Accuracy Mode (stricter thresholds):")
    translator_accurate = ISLToKonkaniTranslator(
        gesture_threshold=0.8,  # Higher threshold
        pause_threshold=3.0      # Longer pause
    )
    print(f"  Gesture Threshold: {translator_accurate.gesture_threshold}")
    print(f"  Pause Threshold:   {translator_accurate.pause_threshold}")
    
    print()
    
    # Configuration for fast mode
    print("Fast Mode (more permissive):")
    translator_fast = ISLToKonkaniTranslator(
        gesture_threshold=0.5,  # Lower threshold
        pause_threshold=1.0     # Shorter pause
    )
    print(f"  Gesture Threshold: {translator_fast.gesture_threshold}")
    print(f"  Pause Threshold:   {translator_fast.pause_threshold}")
    
    print()
    
    # Configuration for memory-constrained systems
    print("Memory-Efficient Mode:")
    translator_efficient = ISLToKonkaniTranslator(
        batch_size=1,                      # Process one at a time
        enable_contextual_learning=False   # Disable extra features
    )
    print(f"  Batch Size:        {translator_efficient.batch_size}")
    print(f"  Contextual:        {translator_efficient.enable_contextual_learning}")
    
    print("\n✓ Example 6 complete\n")


def run_all_examples():
    """Run all examples in sequence."""
    print("\n" + "="*60)
    print("RUNNING ALL EXAMPLES")
    print("="*60)
    
    # First, optimize TensorFlow
    print("\nOptimizing TensorFlow settings...")
    optimize_for_inference()
    
    # Show system info
    print_system_info()
    
    # Check models
    if not print_model_status():
        print("\n✗ Models not found. Please train them first.")
        print("  ISL Model:     cd isl_to_english && python app.py train")
        print("  Konkani Model: cd english_to_konkani && python app.py train")
        return
    
    # Run examples
    try:
        example_1_basic_usage()
        example_2_batch_translation()
        example_3_file_translation()
        example_4_contextual_learning()
        example_5_performance_monitoring()
        example_6_custom_configuration()
        
        print("\n" + "="*60)
        print("✓ ALL EXAMPLES COMPLETED SUCCESSFULLY")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n✗ Error running examples: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Examples for ISL-to-Konkani Integrated Translator"
    )
    
    parser.add_argument(
        '--example',
        type=int,
        choices=[1, 2, 3, 4, 5, 6],
        help='Run a specific example (1-6)'
    )
    
    parser.add_argument(
        '--all',
        action='store_true',
        help='Run all examples'
    )
    
    args = parser.parse_args()
    
    if args.all or (not args.example):
        run_all_examples()
    elif args.example == 1:
        example_1_basic_usage()
    elif args.example == 2:
        example_2_batch_translation()
    elif args.example == 3:
        example_3_file_translation()
    elif args.example == 4:
        example_4_contextual_learning()
    elif args.example == 5:
        example_5_performance_monitoring()
    elif args.example == 6:
        example_6_custom_configuration()
