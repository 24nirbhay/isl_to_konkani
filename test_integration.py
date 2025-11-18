"""
Simple test script to verify the integrated translation system is working correctly.
Run this after setup to ensure everything is configured properly.
"""

import sys
import os

# Add to path
sys.path.insert(0, os.path.dirname(__file__))


def test_imports():
    """Test that all required packages can be imported."""
    print("\n[TEST 1] Testing package imports...")
    
    try:
        import tensorflow as tf
        print(f"  ✓ TensorFlow {tf.__version__}")
    except ImportError as e:
        print(f"  ✗ TensorFlow: {e}")
        return False
    
    try:
        import cv2
        print(f"  ✓ OpenCV {cv2.__version__}")
    except ImportError as e:
        print(f"  ✗ OpenCV: {e}")
        return False
    
    try:
        import mediapipe as mp
        print(f"  ✓ MediaPipe {mp.__version__}")
    except ImportError as e:
        print(f"  ✗ MediaPipe: {e}")
        return False
    
    try:
        import numpy as np
        print(f"  ✓ NumPy {np.__version__}")
    except ImportError as e:
        print(f"  ✗ NumPy: {e}")
        return False
    
    try:
        import sklearn
        print(f"  ✓ scikit-learn {sklearn.__version__}")
    except ImportError as e:
        print(f"  ✗ scikit-learn: {e}")
        return False
    
    print("\n  ✓ All packages imported successfully\n")
    return True


def test_system_info():
    """Test system information utilities."""
    print("[TEST 2] Testing system information...")
    
    try:
        from utils import check_system_requirements, print_system_info
        
        info = check_system_requirements()
        print(f"  ✓ CPU Cores: {info['cpu_count']}")
        print(f"  ✓ RAM: {info['ram_gb']} GB")
        print(f"  ✓ GPU: {info['gpu_available']}")
        
        print("\n  ✓ System info retrieved successfully\n")
        return True
        
    except Exception as e:
        print(f"  ✗ Error: {e}\n")
        return False


def test_models_exist():
    """Test if models exist."""
    print("[TEST 3] Testing model availability...")
    
    try:
        from utils import check_models_exist
        
        models = check_models_exist()
        
        isl_exists = models['isl_model']['exists']
        konkani_exists = models['konkani_model']['exists']
        
        if isl_exists:
            print(f"  ✓ ISL model found")
        else:
            print(f"  ✗ ISL model not found")
            print(f"    Train with: cd isl_to_english && python app.py train")
        
        if konkani_exists:
            print(f"  ✓ Konkani model found")
        else:
            print(f"  ✗ Konkani model not found")
            print(f"    Train with: cd english_to_konkani && python app.py train")
        
        if isl_exists and konkani_exists:
            print("\n  ✓ All models available\n")
            return True
        else:
            print("\n  ⚠ Some models missing - train them first\n")
            return False
        
    except Exception as e:
        print(f"  ✗ Error: {e}\n")
        return False


def test_integration_import():
    """Test if integration module can be imported."""
    print("[TEST 4] Testing integration module...")
    
    try:
        from integrated_translator import ISLToKonkaniTranslator
        
        # Try to create instance (without loading models)
        translator = ISLToKonkaniTranslator()
        
        print(f"  ✓ Integration module imported")
        print(f"  ✓ Translator instance created")
        print("\n  ✓ Integration module working\n")
        return True
        
    except Exception as e:
        print(f"  ✗ Error: {e}\n")
        return False


def test_basic_translation():
    """Test basic translation (requires models)."""
    print("[TEST 5] Testing translation (requires trained models)...")
    
    try:
        from integrated_translator import ISLToKonkaniTranslator
        from utils import check_models_exist
        
        # Check if models exist first
        models = check_models_exist()
        if not (models['isl_model']['exists'] and models['konkani_model']['exists']):
            print("  ⚠ Skipping - models not trained yet\n")
            return None  # Not a failure, just skipped
        
        # Create and load translator
        print("  Loading models...")
        translator = ISLToKonkaniTranslator()
        translator.load_models()
        
        # Test translation
        print("  Testing translation...")
        test_sentence = "hello"
        result = translator.translate_english_to_konkani(test_sentence)
        
        print(f"  Input:  {test_sentence}")
        print(f"  Output: {result}")
        
        # Cleanup
        translator.unload_models()
        
        if result and len(result) > 0:
            print("\n  ✓ Translation successful\n")
            return True
        else:
            print("\n  ✗ Translation returned empty result\n")
            return False
        
    except Exception as e:
        print(f"  ✗ Error: {e}\n")
        import traceback
        traceback.print_exc()
        return False


def test_config():
    """Test configuration module."""
    print("[TEST 6] Testing configuration...")
    
    try:
        from config import get_model_config, print_config
        
        config = get_model_config()
        print(f"  ✓ Configuration loaded")
        print(f"  ✓ ISL Model: {config['isl_model_dir']}")
        print(f"  ✓ Konkani Model: {config['konkani_model_dir']}")
        
        print("\n  ✓ Configuration working\n")
        return True
        
    except Exception as e:
        print(f"  ✗ Error: {e}\n")
        return False


def run_all_tests():
    """Run all tests and report results."""
    print("\n" + "="*60)
    print("INTEGRATED TRANSLATOR TEST SUITE")
    print("="*60 + "\n")
    
    results = {
        'Package Imports': test_imports(),
        'System Info': test_system_info(),
        'Model Availability': test_models_exist(),
        'Integration Module': test_integration_import(),
        'Configuration': test_config(),
        'Translation': test_basic_translation()
    }
    
    # Summary
    print("="*60)
    print("TEST RESULTS")
    print("="*60 + "\n")
    
    passed = sum(1 for v in results.values() if v is True)
    failed = sum(1 for v in results.values() if v is False)
    skipped = sum(1 for v in results.values() if v is None)
    total = len(results)
    
    for test_name, result in results.items():
        if result is True:
            status = "✓ PASS"
        elif result is False:
            status = "✗ FAIL"
        else:
            status = "⚠ SKIP"
        
        print(f"{test_name:25s} {status}")
    
    print("\n" + "-"*60)
    print(f"Passed:  {passed}/{total}")
    print(f"Failed:  {failed}/{total}")
    print(f"Skipped: {skipped}/{total}")
    print("-"*60 + "\n")
    
    if failed == 0:
        print("✓ ALL TESTS PASSED (or skipped)")
        if skipped > 0:
            print("\nNote: Some tests were skipped because models are not trained.")
            print("Train models to run all tests:")
            print("  1. cd isl_to_english && python app.py train")
            print("  2. cd english_to_konkani && python app.py train")
        return True
    else:
        print("✗ SOME TESTS FAILED")
        print("\nPlease fix the errors above before using the system.")
        return False


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Test integrated translation system")
    parser.add_argument(
        '--test',
        type=int,
        choices=[1, 2, 3, 4, 5, 6],
        help='Run specific test (1-6)'
    )
    
    args = parser.parse_args()
    
    if args.test:
        test_funcs = [
            test_imports,
            test_system_info,
            test_models_exist,
            test_integration_import,
            test_basic_translation,
            test_config
        ]
        test_funcs[args.test - 1]()
    else:
        success = run_all_tests()
        sys.exit(0 if success else 1)
