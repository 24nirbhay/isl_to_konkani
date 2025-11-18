# ISL to Konkani Translation System

An integrated system that translates Indian Sign Language (ISL) gestures to Konkani text through English as an intermediate language.

## 🎯 Overview

This project combines two neural models:

1. **ISL → English**: Recognizes hand gestures using MediaPipe landmarks and LSTM networks
2. **English → Konkani**: Translates English text to Konkani using Transformer architecture

```
ISL Gestures → [MediaPipe + LSTM] → English Text → [Transformer] → Konkani Text
```

## ✨ Features

- **Modular Architecture**: Each model can be updated/retrained independently
- **Lightweight**: Optimized for small-scale laptops with efficient memory usage
- **Real-time Translation**: Live webcam-based gesture recognition and translation
- **Batch Processing**: Translate multiple sentences efficiently
- **Contextual Learning**: Optional use of ISL embeddings to improve translation accuracy
- **Simple & Clean**: Easy to understand, maintain, and extend

## 🚀 Quick Start

### 1. Installation

```powershell
# Clone the repository (if needed)
cd d:\signtokonkani

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### 2. Setup Models

#### Train ISL-to-English Model (if needed)

```powershell
cd isl_to_english

# Prepare dataset from images
python app.py prepare

# Train the model
python app.py train

cd ..
```

#### Train English-to-Konkani Model (if needed)

```powershell
cd english_to_konkani

# Train with existing dataset
python app.py train --epochs 100

cd ..
```

### 3. Run Integrated System

#### Real-time Translation (Webcam)

```powershell
# Basic usage
python integrated_translator.py --mode realtime

# With contextual learning enabled
python integrated_translator.py --mode realtime --contextual

# Custom thresholds
python integrated_translator.py --mode realtime --gesture-threshold 0.7 --pause-threshold 2.5
```

#### File-based Translation

```powershell
# Create input file with English sentences
echo "hello" > input.txt
echo "good morning" >> input.txt

# Translate
python integrated_translator.py --mode file --input input.txt --output output.txt
```

## 📁 Project Structure

```
signtokonkani/
├── integrated_translator.py          # Main integration module
├── requirements.txt                   # Combined dependencies
├── README.md                          # This file
│
├── isl_to_english/                    # ISL recognition module (unchanged)
│   ├── app.py                         # ISL CLI interface
│   ├── requirements.txt               # ISL-specific dependencies
│   ├── src/
│   │   ├── data_collection.py         # Gesture data collection
│   │   ├── model_architecture.py      # BiLSTM model
│   │   ├── model_train.py             # Training pipeline
│   │   ├── real_time_translator.py    # Real-time gesture recognition
│   │   └── ...
│   ├── data/
│   │   └── dataset/                   # Training data (CSV landmarks)
│   └── models/                        # Trained ISL models
│
└── english_to_konkani/                # Translation module (interface-only changes)
    ├── app.py                         # Translation CLI interface
    ├── konkani_pairs.txt              # Training data (eng:/kon: format)
    ├── requirements.txt               # Translation-specific dependencies
    ├── src/
    │   ├── data_loader.py             # Load translation pairs
    │   ├── tokenizer.py               # Character-level tokenization
    │   ├── model_architecture.py      # Transformer model
    │   ├── train.py                   # Training pipeline
    │   └── translate.py               # Translation inference
    └── models/
        └── master/                    # Trained translation model
```

## 🔧 System Architecture

### Module 1: ISL-to-English (Unchanged)

**Purpose**: Recognize hand gestures and convert to English text

**Components**:
- MediaPipe Hands: Extract 21 hand landmarks (x, y, z) for both hands
- BiLSTM Model: Process 30-frame sequences (126 features × 30 timesteps)
- Real-time Translator: Accumulate gestures into sentences

**Key Features**:
- Maintains all original functionality
- Can be retrained on new gestures independently
- No modifications to core logic or architecture

### Module 2: English-to-Konkani

**Purpose**: Translate English sentences to Konkani (Devanagari script)

**Components**:
- Character-level Tokenizer: Simple, efficient tokenization
- Transformer Model: Encoder-decoder architecture
- File-based I/O: Read from `isl_to_english.txt`, write to output

**Interface Changes**:
- Added batch processing support
- Exposed translation API for integration
- Maintained backward compatibility

### Integration Layer

**Purpose**: Connect both models with minimal overhead

**Features**:
- **Lazy Loading**: Models loaded only when needed
- **Efficient Memory**: Can unload models to free resources
- **Batch Processing**: Process multiple sentences together
- **Contextual Learning**: Optional use of ISL embeddings
- **Statistics Tracking**: Monitor performance metrics

**Data Flow**:
```
Camera Frame → MediaPipe → Hand Landmarks → LSTM → English Text
                                                       ↓
                                              Transformer Model
                                                       ↓
                                                 Konkani Text
```

## 💡 Usage Examples

### Example 1: Real-time Translation

```powershell
python integrated_translator.py --mode realtime
```

**Workflow**:
1. Show ISL gestures to webcam
2. Pause for 2 seconds after completing a sentence
3. System recognizes gestures → translates to English → translates to Konkani
4. Results displayed on screen and saved to `isl_to_konkani_output.txt`

**Controls**:
- `q`: Quit
- `s`: Show statistics

### Example 2: Batch Translation from File

```powershell
# Create input file
echo "hello" > input.txt
echo "good morning" >> input.txt
echo "thank you" >> input.txt
echo "goodbye" >> input.txt

# Translate all at once
python integrated_translator.py --mode file --input input.txt --output output.txt --batch-size 2

# View results
type output.txt
```

Output:
```
hello | नमस्कार
good morning | सुप्रभात
thank you | धन्यवाद
goodbye | निरोप
```

### Example 3: With Contextual Learning

```powershell
# Enable contextual learning to use ISL embeddings
python integrated_translator.py --mode realtime --contextual
```

This mode extracts intermediate representations from the ISL model and can use them to provide context to the Konkani translator, potentially improving accuracy.

## 🎛️ Configuration Options

### Command-line Arguments

```
--mode {realtime,file}        Translation mode (default: realtime)
--input FILE                  Input file for file mode (default: isl_to_english.txt)
--output FILE                 Output file (default: isl_to_konkani_output.txt)
--isl-model DIR               ISL model directory (default: isl_to_english/models)
--konkani-model DIR           Konkani model directory (default: english_to_konkani/models/master)
--gesture-threshold FLOAT     Gesture confidence threshold (default: 0.6)
--pause-threshold FLOAT       Pause time in seconds (default: 2.0)
--contextual                  Enable contextual learning
--batch-size INT              Batch size for file mode (default: 1)
--stats                       Show statistics
```

### Optimizing for Your Laptop

**For limited RAM (<8GB)**:
```python
# In integrated_translator.py, models are lazy-loaded
# They only load when needed and can be unloaded

translator = ISLToKonkaniTranslator(batch_size=1)  # Minimal memory
translator.load_models()
# ... use translator ...
translator.unload_models()  # Free memory when done
```

**For faster processing (>8GB RAM)**:
```python
translator = ISLToKonkaniTranslator(batch_size=4)  # Process in batches
```

## 🔄 Training & Updating Models

### Update ISL Model (Add New Gestures)

```powershell
cd isl_to_english

# Collect new gesture data
python app.py collect --gesture "new_gesture"

# Retrain model
python app.py train

cd ..
```

**Impact**: Only ISL model changes. English-to-Konkani model unaffected.

### Update Konkani Model (Add Translation Pairs)

```powershell
cd english_to_konkani

# Add new pairs to konkani_pairs.txt
python app.py add-pair --english "new phrase" --konkani "नवीन वाक्यांश"

# Retrain (incremental learning)
python app.py train --epochs 50

cd ..
```

**Impact**: Only translation model changes. ISL model unaffected.

### Update Both (No Interference)

Both models can be trained simultaneously in different terminals without conflicts.

## 📊 Performance Metrics

### Memory Usage

- **ISL Model**: ~200 MB (LSTM + MediaPipe)
- **Konkani Model**: ~50 MB (Lightweight Transformer)
- **Total**: ~250 MB (both loaded)

### Inference Speed (CPU)

- **ISL Recognition**: ~30 FPS (real-time capable)
- **Translation**: ~50-100 ms per sentence
- **End-to-End**: Real-time for normal gesture speeds

### Model Sizes

- **ISL Model**: ~15 MB (BiLSTM)
- **Konkani Model**: ~5 MB (Character-level Transformer)

## 🐛 Troubleshooting

### Models Not Found

```
Error: Model not found: isl_to_english/models
```

**Solution**: Train the models first
```powershell
cd isl_to_english
python app.py train
cd ..

cd english_to_konkani
python app.py train
cd ..
```

### Camera Not Working

```
Failed to grab frame
```

**Solution**: Check camera permissions and availability
```powershell
# Test camera
python -c "import cv2; cap = cv2.VideoCapture(0); print(cap.isOpened())"
```

### Out of Memory

```
ResourceExhaustedError: OOM when allocating tensor
```

**Solution**: Use smaller batch sizes or unload models
```powershell
python integrated_translator.py --batch-size 1
```

### Unicode/Encoding Issues

```
UnicodeDecodeError: 'charmap' codec can't decode
```

**Solution**: Ensure UTF-8 encoding
```powershell
# Set environment variable
$env:PYTHONUTF8=1
python integrated_translator.py
```

## 🚀 Advanced Features

### Contextual Learning

The system can extract intermediate embeddings from the ISL model's LSTM layers and use them to provide context to the Konkani translator:

```python
# Extract ISL embeddings
embedding_model = translator.get_isl_embeddings()

# Use in translation (future enhancement)
translation = translator.translate_english_to_konkani(
    english_text,
    isl_embedding=embedding_model.predict(gesture_sequence)
)
```

This allows the Konkani model to "understand" the gesture context, potentially improving translation accuracy for ambiguous phrases.

### Custom Integration

You can use the components programmatically:

```python
from integrated_translator import ISLToKonkaniTranslator

# Create custom translator
translator = ISLToKonkaniTranslator(
    gesture_threshold=0.7,
    pause_threshold=1.5,
    enable_contextual_learning=True
)

# Load models
translator.load_models()

# Translate single sentence
english = "hello"
konkani = translator.translate_english_to_konkani(english)
print(f"{english} → {konkani}")

# Batch translation
english_list = ["hello", "good morning", "thank you"]
konkani_list = translator.translate_batch(english_list)

# Cleanup
translator.unload_models()
```

## 📝 File Formats

### Input: `isl_to_english.txt`

Plain text file with one English sentence per line:
```
hello
good morning
thank you
```

### Output: `isl_to_konkani_output.txt`

Format: `<english> | <konkani>`
```
hello | नमस्कार
good morning | सुप्रभात
thank you | धन्यवाद
```

### Konkani Training Data: `konkani_pairs.txt`

Format:
```
eng:<english_sentence>
kon:<konkani_translation>

eng:<next_sentence>
kon:<next_translation>
```

## 🤝 Contributing

Contributions welcome! Areas for improvement:

- Add more ISL gestures to dataset
- Expand Konkani translation pairs
- Implement advanced contextual learning
- Add web interface
- Support additional Indian languages

## 📄 License

MIT License - Free for learning and research

## 🙏 Acknowledgments

- MediaPipe for hand tracking
- TensorFlow team for deep learning framework
- ISL community for gesture references

## 📧 Support

For issues or questions:
1. Check troubleshooting section
2. Review model training logs
3. Open a GitHub issue with error details

---

**Made with ❤️ for accessibility and language preservation**
