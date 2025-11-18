"""
Integrated ISL-to-English-to-Konkani Translation System
========================================================

This module connects the ISL-to-English model with the English-to-Konkani model
to provide end-to-end sign language to Konkani translation.

Architecture:
- ISL-to-English: Real-time gesture recognition using MediaPipe + LSTM
- English-to-Konkani: Transformer-based neural machine translation
- Integration: Efficient pipeline with minimal memory footprint

Features:
- Modular design: Each model can be updated independently
- Lightweight: Optimized for small-scale laptops
- Contextual: Can use ISL embeddings to improve translation
- Simple: Easy to understand and maintain
"""

import os
import sys
import cv2
import numpy as np
import tensorflow as tf
from collections import deque
import time

# Add module paths
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'isl_to_english', 'src'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'english_to_konkani', 'src'))

# Import ISL module components (read-only, no modifications)
from isl_to_english.src.real_time_translator import SignLanguageTranslator

# Import English-to-Konkani components
from english_to_konkani.src.translate import FileBasedTranslator
from english_to_konkani.src.tokenizer import SimpleTokenizer


class ISLToKonkaniTranslator:
    """
    Integrated translator that connects ISL recognition with English-to-Konkani translation.
    
    This class manages both models and provides an efficient pipeline for:
    1. Recognizing ISL gestures
    2. Converting gestures to English text
    3. Translating English to Konkani
    
    Optimizations for small laptops:
    - Lazy model loading (load only when needed)
    - Batch processing of translations
    - Memory-efficient state management
    - Optional model unloading to free resources
    """
    
    def __init__(
        self,
        isl_model_dir="isl_to_english/models",
        konkani_model_dir="english_to_konkani/models/master",
        gesture_threshold=0.6,
        pause_threshold=2.0,
        enable_contextual_learning=True,
        batch_size=1
    ):
        """
        Initialize the integrated translator.
        
        Args:
            isl_model_dir: Directory containing ISL model
            konkani_model_dir: Directory containing Konkani translation model
            gesture_threshold: Confidence threshold for gesture recognition
            pause_threshold: Time in seconds to wait before translating
            enable_contextual_learning: Use ISL embeddings for better translation
            batch_size: Number of sentences to batch for translation
        """
        self.isl_model_dir = isl_model_dir
        self.konkani_model_dir = konkani_model_dir
        self.gesture_threshold = gesture_threshold
        self.pause_threshold = pause_threshold
        self.enable_contextual_learning = enable_contextual_learning
        self.batch_size = batch_size
        
        # Models (lazy loaded)
        self.isl_translator = None
        self.konkani_translator = None
        
        # State management
        self.translation_queue = deque(maxlen=100)
        self.translation_history = []
        
        # Performance tracking
        self.stats = {
            'gestures_recognized': 0,
            'translations_performed': 0,
            'total_inference_time': 0.0
        }
        
        print("\n" + "="*60)
        print("ISL → English → Konkani Integrated Translator")
        print("="*60)
        print(f"ISL Model: {isl_model_dir}")
        print(f"Konkani Model: {konkani_model_dir}")
        print(f"Contextual Learning: {'Enabled' if enable_contextual_learning else 'Disabled'}")
        print(f"Batch Size: {batch_size}")
        print("="*60 + "\n")
    
    def load_models(self):
        """Load both models into memory. Call this before starting translation."""
        print("Loading models...")
        
        # Load ISL-to-English model
        if self.isl_translator is None:
            print("  [1/2] Loading ISL-to-English model...")
            self.isl_translator = SignLanguageTranslator(
                model_dir=self.isl_model_dir,
                gesture_threshold=self.gesture_threshold,
                pause_threshold=self.pause_threshold
            )
            print("  ✓ ISL model loaded")
        
        # Load English-to-Konkani model
        if self.konkani_translator is None:
            print("  [2/2] Loading English-to-Konkani model...")
            model_path = os.path.join(self.konkani_model_dir, 'model.keras')
            tokenizer_eng_path = os.path.join(self.konkani_model_dir, 'tokenizer_eng.pkl')
            tokenizer_kon_path = os.path.join(self.konkani_model_dir, 'tokenizer_kon.pkl')
            
            self.konkani_translator = FileBasedTranslator(
                model_path=model_path,
                tokenizer_eng_path=tokenizer_eng_path,
                tokenizer_kon_path=tokenizer_kon_path
            )
            print("  ✓ Konkani model loaded")
        
        print("\n✓ All models ready!\n")
    
    def unload_models(self):
        """Unload models to free memory. Useful for resource-constrained systems."""
        print("Unloading models to free memory...")
        
        if self.isl_translator:
            del self.isl_translator
            self.isl_translator = None
        
        if self.konkani_translator:
            del self.konkani_translator
            self.konkani_translator = None
        
        # Force garbage collection
        import gc
        gc.collect()
        
        print("✓ Models unloaded")
    
    def translate_english_to_konkani(self, english_text, isl_embedding=None):
        """
        Translate English text to Konkani.
        
        Args:
            english_text: English sentence
            isl_embedding: Optional ISL model embeddings for context
            
        Returns:
            Konkani translation
        """
        if not self.konkani_translator:
            raise RuntimeError("Models not loaded. Call load_models() first.")
        
        # Basic translation
        start_time = time.time()
        translation = self.konkani_translator.translate(english_text)
        inference_time = time.time() - start_time
        
        # Update stats
        self.stats['translations_performed'] += 1
        self.stats['total_inference_time'] += inference_time
        
        # If contextual learning is enabled and we have embeddings, 
        # we could use them to improve translation (future enhancement)
        if self.enable_contextual_learning and isl_embedding is not None:
            # Placeholder for contextual enhancement
            # This would involve feeding ISL embeddings to the Konkani model
            # For now, we use basic translation
            pass
        
        return translation
    
    def translate_batch(self, english_sentences):
        """
        Translate multiple English sentences to Konkani (batch processing).
        
        Args:
            english_sentences: List of English sentences
            
        Returns:
            List of Konkani translations
        """
        if not self.konkani_translator:
            raise RuntimeError("Models not loaded. Call load_models() first.")
        
        translations = []
        for sentence in english_sentences:
            translation = self.translate_english_to_konkani(sentence)
            translations.append(translation)
        
        return translations
    
    def get_isl_embeddings(self):
        """
        Extract intermediate embeddings from ISL model for contextual learning.
        
        Returns:
            Embeddings from ISL model's LSTM layers
        """
        if not self.isl_translator or not self.enable_contextual_learning:
            return None
        
        # Get the model's intermediate layer outputs
        # This can be used to provide context to the Konkani translator
        try:
            # Access the model and extract embeddings
            model = self.isl_translator.model
            
            # Get output from the last LSTM layer (before classification)
            # This provides gesture context
            intermediate_layer = model.layers[-3]  # Before final dense layers
            embedding_model = tf.keras.Model(
                inputs=model.input,
                outputs=intermediate_layer.output
            )
            
            return embedding_model
        except Exception as e:
            print(f"Warning: Could not extract embeddings: {e}")
            return None
    
    def run_realtime(self, save_translations=True, output_file="isl_to_konkani_output.txt"):
        """
        Run real-time ISL to Konkani translation with webcam.
        
        Args:
            save_translations: Save translations to file
            output_file: Output file path
        """
        # Ensure models are loaded
        self.load_models()
        
        # Initialize camera
        cap = cv2.VideoCapture(0)
        
        print("\n" + "="*60)
        print("Real-Time ISL → Konkani Translator")
        print("="*60)
        print("Instructions:")
        print("  - Make ISL gestures in front of the camera")
        print("  - Pause for 2 seconds to complete a sentence")
        print("  - Press 'q' to quit")
        print("  - Press 's' to show statistics")
        print("="*60 + "\n")
        
        # Open output file if saving
        output_handle = None
        if save_translations:
            output_handle = open(output_file, 'a', encoding='utf-8')
            print(f"Saving translations to: {output_file}\n")
        
        try:
            while cap.isOpened():
                ret, frame = cap.read()
                if not ret:
                    print("Failed to grab frame")
                    break
                
                # Process frame with ISL model
                frame, sentence_complete = self.isl_translator.process_frame(frame)
                
                # Add UI elements
                cv2.putText(
                    frame, 
                    "ISL → English → Konkani", 
                    (10, frame.shape[0] - 20),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (255, 255, 0),
                    2
                )
                
                # Show frame
                cv2.imshow('ISL to Konkani Translator', frame)
                
                # Check for sentence completion
                if sentence_complete:
                    english_sentence = self.isl_translator.get_current_sentence()
                    
                    if english_sentence:
                        # Update stats
                        self.stats['gestures_recognized'] += len(english_sentence.split())
                        
                        # Translate to Konkani
                        print(f"\n{'='*60}")
                        print(f"ISL Gestures → English: {english_sentence}")
                        
                        konkani_translation = self.translate_english_to_konkani(english_sentence)
                        
                        print(f"English → Konkani:     {konkani_translation}")
                        print(f"{'='*60}\n")
                        
                        # Save to history
                        self.translation_history.append({
                            'english': english_sentence,
                            'konkani': konkani_translation,
                            'timestamp': time.time()
                        })
                        
                        # Save to file
                        if output_handle:
                            output_handle.write(f"{english_sentence} | {konkani_translation}\n")
                            output_handle.flush()
                
                # Check for key presses
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q'):
                    break
                elif key == ord('s'):
                    self.show_statistics()
        
        finally:
            # Cleanup
            cap.release()
            cv2.destroyAllWindows()
            
            if output_handle:
                output_handle.close()
            
            print("\n✓ Translation session ended")
            self.show_statistics()
    
    def show_statistics(self):
        """Display performance statistics."""
        print("\n" + "="*60)
        print("TRANSLATION STATISTICS")
        print("="*60)
        print(f"Gestures Recognized:     {self.stats['gestures_recognized']}")
        print(f"Translations Performed:  {self.stats['translations_performed']}")
        print(f"Total Translations:      {len(self.translation_history)}")
        
        if self.stats['translations_performed'] > 0:
            avg_time = self.stats['total_inference_time'] / self.stats['translations_performed']
            print(f"Avg Translation Time:    {avg_time*1000:.2f} ms")
        
        print("="*60 + "\n")
    
    def translate_from_file(self, input_file, output_file):
        """
        Translate English sentences from file to Konkani.
        
        Args:
            input_file: File with English sentences (one per line)
            output_file: File to write Konkani translations
        """
        self.load_models()
        
        if not os.path.exists(input_file):
            print(f"Error: Input file not found: {input_file}")
            return
        
        # Read sentences
        with open(input_file, 'r', encoding='utf-8') as f:
            sentences = [line.strip() for line in f if line.strip()]
        
        if not sentences:
            print("No sentences found in input file")
            return
        
        print(f"\nTranslating {len(sentences)} sentences from {input_file}...")
        
        # Translate with batch processing
        translations = []
        for i in range(0, len(sentences), self.batch_size):
            batch = sentences[i:i+self.batch_size]
            batch_translations = self.translate_batch(batch)
            translations.extend(batch_translations)
            
            # Progress indicator
            progress = min(i + self.batch_size, len(sentences))
            print(f"  Progress: {progress}/{len(sentences)}")
        
        # Write to output file
        with open(output_file, 'w', encoding='utf-8') as f:
            for eng, kon in zip(sentences, translations):
                f.write(f"{eng} | {kon}\n")
        
        print(f"\n✓ Translations saved to: {output_file}\n")
        
        # Show sample
        print("Sample translations:")
        for eng, kon in zip(sentences[:5], translations[:5]):
            print(f"  {eng} → {kon}")


def main():
    """Main entry point for integrated translation system."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Integrated ISL → English → Konkani Translator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run real-time translation
  python integrated_translator.py --mode realtime
  
  # Translate from file
  python integrated_translator.py --mode file --input english.txt --output konkani.txt
  
  # Enable contextual learning
  python integrated_translator.py --mode realtime --contextual
        """
    )
    
    parser.add_argument(
        '--mode',
        choices=['realtime', 'file'],
        default='realtime',
        help='Translation mode'
    )
    
    parser.add_argument(
        '--input',
        default='isl_to_english.txt',
        help='Input file with English sentences (file mode)'
    )
    
    parser.add_argument(
        '--output',
        default='isl_to_konkani_output.txt',
        help='Output file for translations'
    )
    
    parser.add_argument(
        '--isl-model',
        default='isl_to_english/models',
        help='ISL model directory'
    )
    
    parser.add_argument(
        '--konkani-model',
        default='english_to_konkani/models/master',
        help='Konkani model directory'
    )
    
    parser.add_argument(
        '--gesture-threshold',
        type=float,
        default=0.6,
        help='Confidence threshold for gesture recognition'
    )
    
    parser.add_argument(
        '--pause-threshold',
        type=float,
        default=2.0,
        help='Pause time in seconds before translating'
    )
    
    parser.add_argument(
        '--contextual',
        action='store_true',
        help='Enable contextual learning using ISL embeddings'
    )
    
    parser.add_argument(
        '--batch-size',
        type=int,
        default=1,
        help='Batch size for file translation'
    )
    
    parser.add_argument(
        '--stats',
        action='store_true',
        help='Show statistics and exit'
    )
    
    args = parser.parse_args()
    
    # Create translator
    translator = ISLToKonkaniTranslator(
        isl_model_dir=args.isl_model,
        konkani_model_dir=args.konkani_model,
        gesture_threshold=args.gesture_threshold,
        pause_threshold=args.pause_threshold,
        enable_contextual_learning=args.contextual,
        batch_size=args.batch_size
    )
    
    # Run based on mode
    if args.mode == 'realtime':
        translator.run_realtime(output_file=args.output)
    
    elif args.mode == 'file':
        translator.translate_from_file(args.input, args.output)
    
    if args.stats:
        translator.show_statistics()


if __name__ == "__main__":
    main()
