"""
Utility functions for the integrated ISL-to-Konkani translation system.
Provides helper functions for model management, performance optimization, and debugging.
"""

import os
import json
import time
import psutil
import tensorflow as tf
from typing import Dict, Any


def check_system_requirements():
    """
    Check if the system meets requirements for running the integrated translator.
    
    Returns:
        Dict with system information and recommendations
    """
    info = {
        'cpu_count': psutil.cpu_count(),
        'ram_gb': round(psutil.virtual_memory().total / (1024**3), 2),
        'ram_available_gb': round(psutil.virtual_memory().available / (1024**3), 2),
        'gpu_available': len(tf.config.list_physical_devices('GPU')) > 0,
        'tensorflow_version': tf.__version__,
        'recommendations': []
    }
    
    # Add recommendations based on system
    if info['ram_gb'] < 4:
        info['recommendations'].append(
            "WARNING: Less than 4GB RAM detected. Consider using batch_size=1 and unloading models when not in use."
        )
    elif info['ram_gb'] < 8:
        info['recommendations'].append(
            "Moderate RAM detected. Recommended batch_size=1-2 for file translation."
        )
    else:
        info['recommendations'].append(
            "Sufficient RAM detected. Can use batch_size=4 or higher for better performance."
        )
    
    if info['gpu_available']:
        gpu_devices = tf.config.list_physical_devices('GPU')
        info['gpu_devices'] = [device.name for device in gpu_devices]
        info['recommendations'].append(
            f"GPU detected: {len(gpu_devices)} device(s). Models will run faster."
        )
    else:
        info['recommendations'].append(
            "No GPU detected. Models will run on CPU (slower but functional)."
        )
    
    return info


def print_system_info():
    """Print system information and recommendations."""
    info = check_system_requirements()
    
    print("\n" + "="*60)
    print("SYSTEM INFORMATION")
    print("="*60)
    print(f"CPU Cores:        {info['cpu_count']}")
    print(f"Total RAM:        {info['ram_gb']} GB")
    print(f"Available RAM:    {info['ram_available_gb']} GB")
    print(f"GPU Available:    {info['gpu_available']}")
    
    if info['gpu_available']:
        print(f"GPU Devices:      {', '.join(info['gpu_devices'])}")
    
    print(f"TensorFlow:       {info['tensorflow_version']}")
    print("\nRECOMMENDATIONS:")
    for rec in info['recommendations']:
        print(f"  • {rec}")
    print("="*60 + "\n")


def check_models_exist():
    """
    Check if required models exist.
    
    Returns:
        Dict with model existence status
    """
    models = {
        'isl_model': {
            'path': 'isl_to_english/models',
            'exists': False,
            'files': []
        },
        'konkani_model': {
            'path': 'english_to_konkani/models/master',
            'exists': False,
            'files': []
        }
    }
    
    # Check ISL model
    isl_model_dir = models['isl_model']['path']
    if os.path.isdir(isl_model_dir):
        model_dirs = [d for d in os.listdir(isl_model_dir) if d.startswith('model_')]
        if model_dirs:
            latest_model = max(model_dirs)
            model_path = os.path.join(isl_model_dir, latest_model, 'model.keras')
            if os.path.exists(model_path):
                models['isl_model']['exists'] = True
                models['isl_model']['latest'] = latest_model
                models['isl_model']['files'].append(model_path)
    
    # Check Konkani model
    konkani_model_dir = models['konkani_model']['path']
    if os.path.isdir(konkani_model_dir):
        model_path = os.path.join(konkani_model_dir, 'model.keras')
        tokenizer_eng_path = os.path.join(konkani_model_dir, 'tokenizer_eng.pkl')
        tokenizer_kon_path = os.path.join(konkani_model_dir, 'tokenizer_kon.pkl')
        
        if all(os.path.exists(p) for p in [model_path, tokenizer_eng_path, tokenizer_kon_path]):
            models['konkani_model']['exists'] = True
            models['konkani_model']['files'] = [model_path, tokenizer_eng_path, tokenizer_kon_path]
    
    return models


def print_model_status():
    """Print status of required models."""
    models = check_models_exist()
    
    print("\n" + "="*60)
    print("MODEL STATUS")
    print("="*60)
    
    # ISL Model
    isl_status = "✓ Found" if models['isl_model']['exists'] else "✗ Not Found"
    print(f"ISL-to-English Model:       {isl_status}")
    if models['isl_model']['exists']:
        print(f"  Location: {models['isl_model']['path']}")
        print(f"  Latest:   {models['isl_model'].get('latest', 'N/A')}")
    else:
        print(f"  Location: {models['isl_model']['path']}")
        print(f"  Action:   Run 'cd isl_to_english && python app.py train'")
    
    print()
    
    # Konkani Model
    konkani_status = "✓ Found" if models['konkani_model']['exists'] else "✗ Not Found"
    print(f"English-to-Konkani Model:   {konkani_status}")
    if models['konkani_model']['exists']:
        print(f"  Location: {models['konkani_model']['path']}")
        print(f"  Files:    {len(models['konkani_model']['files'])} files")
    else:
        print(f"  Location: {models['konkani_model']['path']}")
        print(f"  Action:   Run 'cd english_to_konkani && python app.py train'")
    
    print("="*60 + "\n")
    
    return models['isl_model']['exists'] and models['konkani_model']['exists']


def optimize_for_inference():
    """
    Optimize TensorFlow settings for inference on laptops.
    Reduces memory usage and improves performance.
    """
    # Limit GPU memory growth (prevents OOM on small GPUs)
    gpus = tf.config.list_physical_devices('GPU')
    if gpus:
        try:
            for gpu in gpus:
                tf.config.experimental.set_memory_growth(gpu, True)
            print(f"✓ Enabled memory growth for {len(gpus)} GPU(s)")
        except RuntimeError as e:
            print(f"Warning: Could not set memory growth: {e}")
    
    # Set thread configuration for CPU
    tf.config.threading.set_intra_op_parallelism_threads(2)
    tf.config.threading.set_inter_op_parallelism_threads(2)
    
    # Disable unnecessary logging
    os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'


def measure_inference_time(func):
    """
    Decorator to measure inference time of functions.
    
    Usage:
        @measure_inference_time
        def translate(text):
            return model.translate(text)
    """
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        
        elapsed = end_time - start_time
        print(f"⏱ {func.__name__} took {elapsed*1000:.2f} ms")
        
        return result
    return wrapper


def get_memory_usage():
    """
    Get current memory usage of the process.
    
    Returns:
        Dict with memory information in MB
    """
    process = psutil.Process()
    mem_info = process.memory_info()
    
    return {
        'rss_mb': round(mem_info.rss / (1024**2), 2),
        'vms_mb': round(mem_info.vms / (1024**2), 2),
        'percent': round(process.memory_percent(), 2)
    }


def print_memory_usage():
    """Print current memory usage."""
    mem = get_memory_usage()
    print(f"Memory Usage: {mem['rss_mb']} MB ({mem['percent']}%)")


def create_empty_input_file(filepath="isl_to_english.txt"):
    """Create an empty input file if it doesn't exist."""
    if not os.path.exists(filepath):
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("")
        print(f"✓ Created empty input file: {filepath}")


def validate_installation():
    """
    Validate that all required packages are installed.
    
    Returns:
        True if all packages are available, False otherwise
    """
    required_packages = {
        'tensorflow': 'TensorFlow',
        'cv2': 'OpenCV',
        'mediapipe': 'MediaPipe',
        'numpy': 'NumPy',
        'sklearn': 'scikit-learn',
        'joblib': 'joblib'
    }
    
    missing = []
    
    print("\nValidating installation...")
    for package, name in required_packages.items():
        try:
            __import__(package)
            print(f"  ✓ {name}")
        except ImportError:
            print(f"  ✗ {name} - Not found")
            missing.append(name)
    
    if missing:
        print(f"\n✗ Missing packages: {', '.join(missing)}")
        print("  Run: pip install -r requirements.txt")
        return False
    
    print("\n✓ All required packages installed")
    return True


def setup_check():
    """
    Complete setup check - validates installation, system, and models.
    
    Returns:
        True if everything is ready, False otherwise
    """
    print("\n" + "="*60)
    print("INTEGRATED TRANSLATOR SETUP CHECK")
    print("="*60 + "\n")
    
    # 1. Validate installation
    if not validate_installation():
        return False
    
    # 2. Check system
    print_system_info()
    
    # 3. Check models
    models_ready = print_model_status()
    
    # 4. Optimize TensorFlow
    print("Optimizing TensorFlow settings...")
    optimize_for_inference()
    print("✓ TensorFlow optimized for inference\n")
    
    if models_ready:
        print("="*60)
        print("✓ SETUP COMPLETE - Ready to translate!")
        print("="*60 + "\n")
        print("Run: python integrated_translator.py --mode realtime")
        return True
    else:
        print("="*60)
        print("✗ SETUP INCOMPLETE - Models need training")
        print("="*60 + "\n")
        print("Please train the missing models first.")
        return False


if __name__ == "__main__":
    # Run setup check
    setup_check()
