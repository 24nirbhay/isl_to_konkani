"""
Configuration file for the integrated ISL-to-Konkani translation system.
Modify these settings to customize the behavior of the translator.
"""

# ============================================================================
# MODEL PATHS
# ============================================================================

# ISL-to-English model directory
ISL_MODEL_DIR = "isl_to_english/models"

# English-to-Konkani model directory
KONKANI_MODEL_DIR = "english_to_konkani/models/master"


# ============================================================================
# GESTURE RECOGNITION SETTINGS
# ============================================================================

# Confidence threshold for gesture recognition (0.0 - 1.0)
# Higher = more confident predictions required
# Lower = more gestures recognized but potentially less accurate
GESTURE_THRESHOLD = 0.6

# Pause threshold in seconds before translating a complete sentence
# Higher = more time to complete sentences
# Lower = faster translation but may cut off sentences early
PAUSE_THRESHOLD = 2.0

# Number of consecutive frames required for gesture confirmation
# Higher = more stable recognition but slower response
# Lower = faster response but potentially noisier
CONSECUTIVE_FRAMES_REQUIRED = 5

# Sequence length for LSTM model (number of frames)
SEQUENCE_LENGTH = 30


# ============================================================================
# TRANSLATION SETTINGS
# ============================================================================

# Maximum English sequence length (characters)
MAX_ENG_LENGTH = 100

# Maximum Konkani sequence length (characters)
MAX_KON_LENGTH = 100

# Batch size for file-based translation
# Higher = faster batch processing but more memory
# Lower = slower but less memory usage
BATCH_SIZE = 1


# ============================================================================
# PERFORMANCE OPTIMIZATION
# ============================================================================

# Enable contextual learning (use ISL embeddings for translation)
# True = better accuracy for ambiguous phrases
# False = faster, lower memory usage
ENABLE_CONTEXTUAL_LEARNING = False

# Enable GPU acceleration (if available)
# True = use GPU for faster inference
# False = force CPU usage
ENABLE_GPU = True

# TensorFlow memory growth (prevents OOM on small GPUs)
# True = allocate memory as needed
# False = allocate all GPU memory at once
GPU_MEMORY_GROWTH = True

# Number of CPU threads for TensorFlow
# Set to 0 for automatic configuration
# Higher = faster on multi-core CPUs
CPU_THREADS = 2


# ============================================================================
# INPUT/OUTPUT FILES
# ============================================================================

# Default input file for English sentences (from ISL model)
DEFAULT_INPUT_FILE = "isl_to_english.txt"

# Default output file for Konkani translations
DEFAULT_OUTPUT_FILE = "isl_to_konkani_output.txt"

# Log file for translation history
LOG_FILE = "translation_log.txt"


# ============================================================================
# UI SETTINGS (for real-time translation)
# ============================================================================

# Display width for video window
VIDEO_WIDTH = 640

# Display height for video window
VIDEO_HEIGHT = 480

# Font size for on-screen text
FONT_SCALE = 1.0

# Font thickness for on-screen text
FONT_THICKNESS = 2

# Color for gesture text (B, G, R)
GESTURE_COLOR = (0, 255, 0)  # Green

# Color for sentence text (B, G, R)
SENTENCE_COLOR = (255, 255, 255)  # White

# Color for progress bar (B, G, R)
PROGRESS_COLOR = (0, 0, 255)  # Red


# ============================================================================
# LOGGING SETTINGS
# ============================================================================

# Enable detailed logging
VERBOSE_LOGGING = False

# Log translation statistics
LOG_STATISTICS = True

# Save translation history to file
SAVE_HISTORY = True

# Maximum number of translations to keep in memory
MAX_HISTORY_SIZE = 100


# ============================================================================
# ADVANCED SETTINGS
# ============================================================================

# Minimum gesture confidence to save in history
MIN_CONFIDENCE_TO_LOG = 0.5

# Maximum time (seconds) to keep translation in queue
QUEUE_TIMEOUT = 30.0

# Enable auto-retry on translation failure
AUTO_RETRY = True

# Maximum number of retries
MAX_RETRIES = 3


# ============================================================================
# MEDIAPIPE SETTINGS
# ============================================================================

# MediaPipe hand detection confidence
MP_MIN_DETECTION_CONFIDENCE = 0.5

# MediaPipe hand tracking confidence
MP_MIN_TRACKING_CONFIDENCE = 0.5

# Maximum number of hands to detect
MP_MAX_NUM_HANDS = 2

# Static image mode (False for video)
MP_STATIC_IMAGE_MODE = False


# ============================================================================
# TENSORFLOW OPTIMIZATION
# ============================================================================

# TensorFlow logging level
# 0 = all logs, 1 = filter INFO, 2 = filter WARNING, 3 = filter ERROR
TF_LOG_LEVEL = 2

# Enable XLA compilation (experimental)
# Can improve performance but may cause compatibility issues
ENABLE_XLA = False

# Enable mixed precision training (for supported GPUs)
ENABLE_MIXED_PRECISION = False


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def get_model_config():
    """Get model configuration as dictionary."""
    return {
        'isl_model_dir': ISL_MODEL_DIR,
        'konkani_model_dir': KONKANI_MODEL_DIR,
        'gesture_threshold': GESTURE_THRESHOLD,
        'pause_threshold': PAUSE_THRESHOLD,
        'enable_contextual_learning': ENABLE_CONTEXTUAL_LEARNING,
        'batch_size': BATCH_SIZE
    }


def get_tf_config():
    """Get TensorFlow configuration as dictionary."""
    return {
        'enable_gpu': ENABLE_GPU,
        'gpu_memory_growth': GPU_MEMORY_GROWTH,
        'cpu_threads': CPU_THREADS,
        'log_level': TF_LOG_LEVEL,
        'enable_xla': ENABLE_XLA,
        'enable_mixed_precision': ENABLE_MIXED_PRECISION
    }


def get_ui_config():
    """Get UI configuration as dictionary."""
    return {
        'video_width': VIDEO_WIDTH,
        'video_height': VIDEO_HEIGHT,
        'font_scale': FONT_SCALE,
        'font_thickness': FONT_THICKNESS,
        'gesture_color': GESTURE_COLOR,
        'sentence_color': SENTENCE_COLOR,
        'progress_color': PROGRESS_COLOR
    }


def print_config():
    """Print current configuration."""
    print("\n" + "="*60)
    print("CONFIGURATION SETTINGS")
    print("="*60)
    
    print("\nModel Settings:")
    print(f"  ISL Model:              {ISL_MODEL_DIR}")
    print(f"  Konkani Model:          {KONKANI_MODEL_DIR}")
    print(f"  Gesture Threshold:      {GESTURE_THRESHOLD}")
    print(f"  Pause Threshold:        {PAUSE_THRESHOLD}s")
    print(f"  Contextual Learning:    {ENABLE_CONTEXTUAL_LEARNING}")
    print(f"  Batch Size:             {BATCH_SIZE}")
    
    print("\nPerformance Settings:")
    print(f"  Enable GPU:             {ENABLE_GPU}")
    print(f"  GPU Memory Growth:      {GPU_MEMORY_GROWTH}")
    print(f"  CPU Threads:            {CPU_THREADS}")
    
    print("\nInput/Output:")
    print(f"  Input File:             {DEFAULT_INPUT_FILE}")
    print(f"  Output File:            {DEFAULT_OUTPUT_FILE}")
    print(f"  Log File:               {LOG_FILE}")
    
    print("="*60 + "\n")


if __name__ == "__main__":
    print_config()
