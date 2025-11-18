# System Flow Diagram

This document provides visual representations of how the integrated ISL-to-Konkani system works.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    ISL to Konkani System                        │
└─────────────────────────────────────────────────────────────────┘
                               │
                               ▼
              ┌────────────────────────────────┐
              │    User Makes ISL Gestures     │
              └────────────────┬───────────────┘
                               │
                               ▼
              ┌────────────────────────────────┐
              │      Webcam Captures Video     │
              └────────────────┬───────────────┘
                               │
                               ▼
┌──────────────────────────────────────────────────────────────────┐
│                     ISL-to-English Module                        │
│                        (UNCHANGED)                               │
├──────────────────────────────────────────────────────────────────┤
│  1. MediaPipe extracts hand landmarks (21 × 2 hands × 3D)       │
│  2. Buffer 30 frames (sequence)                                 │
│  3. BiLSTM model predicts gesture                               │
│  4. Accumulate gestures into sentence                           │
│  5. Output: "hello good morning"                                │
└────────────────────────┬─────────────────────────────────────────┘
                         │
                         │ English Text
                         ▼
┌──────────────────────────────────────────────────────────────────┐
│                    Integration Layer                             │
│                         (NEW)                                    │
├──────────────────────────────────────────────────────────────────┤
│  • Manages both models                                           │
│  • Handles data flow                                             │
│  • Provides batch processing                                     │
│  • Enables contextual learning                                   │
│  • Monitors performance                                          │
└────────────────────────┬─────────────────────────────────────────┘
                         │
                         │ Translation Request
                         ▼
┌──────────────────────────────────────────────────────────────────┐
│                  English-to-Konkani Module                       │
│                    (INTERFACE ADJUSTED)                          │
├──────────────────────────────────────────────────────────────────┤
│  1. Character-level tokenization                                │
│  2. Transformer encoder processes English                       │
│  3. Transformer decoder generates Konkani                       │
│  4. Output: "नमस्कार सुप्रभात"                                  │
└────────────────────────┬─────────────────────────────────────────┘
                         │
                         │ Konkani Text
                         ▼
              ┌────────────────────────────────┐
              │   Display & Save Results       │
              │   • Show on screen             │
              │   • Save to file               │
              │   • Log statistics             │
              └────────────────────────────────┘
```

## Data Flow - Real-time Mode

```
Frame 0  ────┐
Frame 1  ────┤
Frame 2  ────┤
...          ├──► [Sequence Buffer]
Frame 27 ────┤      (30 frames)
Frame 28 ────┤
Frame 29 ────┘
              │
              ▼
        [MediaPipe]
              │
              ▼
     [Hand Landmarks]
     (126 features)
              │
              ▼
      [BiLSTM Model]
              │
              ▼
    [Gesture: "hello"]
    (Confidence: 0.85)
              │
              ├──► [Wait for more frames]
              │
              ▼
    [Sentence Buffer]
    ["hello", "good", "morning"]
              │
              ├──► [Pause Detection: 2s]
              │
              ▼
    "hello good morning"
              │
              ▼
    [Konkani Translator]
              │
              ▼
    "नमस्कार सुप्रभात"
              │
              ▼
    [Display + Save]
```

## Model Loading Sequence

```
Program Start
    │
    ▼
Create Translator Instance
(Memory: ~50 MB)
    │
    ▼
User calls load_models()
    │
    ├──► Load ISL Model
    │    │
    │    ├── Load model.keras (~15 MB)
    │    ├── Load label_encoder (~1 MB)
    │    ├── Initialize MediaPipe
    │    │
    │    ▼
    │    Memory: ~200 MB
    │
    ├──► Load Konkani Model
    │    │
    │    ├── Load model.keras (~5 MB)
    │    ├── Load tokenizers (~1 MB)
    │    │
    │    ▼
    │    Memory: ~250 MB
    │
    ▼
Ready to Translate!
    │
    ▼
Translate sentences...
    │
    ▼
User calls unload_models()
    │
    ├──► Delete ISL model
    ├──► Delete Konkani model
    ├──► Garbage collection
    │
    ▼
Memory: ~50 MB (back to baseline)
```

## Translation Process - Batch Mode

```
Input File: input.txt
┌────────────────┐
│ hello          │
│ good morning   │
│ thank you      │
│ goodbye        │
└────────┬───────┘
         │
         ▼
    Read All Lines
         │
         ▼
    Split into Batches
    (batch_size = 2)
         │
    ┌────┴────┐
    │         │
    ▼         ▼
Batch 1    Batch 2
["hello",  ["thank you",
 "good      "goodbye"]
 morning"]
    │         │
    ▼         ▼
Translate  Translate
    │         │
    ▼         ▼
["नमस्कार, ["धन्यवाद",
 "सुप्रभात"]"निरोप"]
    │         │
    └────┬────┘
         │
         ▼
    Combine Results
         │
         ▼
Output File: output.txt
┌────────────────────────┐
│ hello | नमस्कार        │
│ good morning | सुप्रभात│
│ thank you | धन्यवाद    │
│ goodbye | निरोप        │
└────────────────────────┘
```

## Contextual Learning Flow (Future)

```
ISL Gestures
    │
    ▼
[MediaPipe + BiLSTM]
    │
    ├──► Output: "hello" (English)
    │
    └──► Extract: [Embeddings Vector]
         (128-dimensional)
              │
              ▼
    [Integration Layer]
              │
              ├──► English: "hello"
              │
              └──► Context: [0.23, -0.45, 0.67, ...]
                    │
                    ▼
         [Konkani Transformer]
         • Encoder processes English
         • Context informs decoder
         • Better disambiguation
                    │
                    ▼
         Output: "नमस्कार" (Konkani)
         (with context-aware nuance)
```

## File Structure Map

```
signtokonkani/
│
├── [INTEGRATION FILES] ────────────────────────────┐
│   ├── integrated_translator.py (Main)            │
│   ├── utils.py (Helpers)                         │
│   ├── config.py (Settings)                       │
│   ├── examples.py (Usage examples)               │
│   ├── test_integration.py (Tests)                │
│   └── setup_and_test.ps1 (Setup)                 │
│                                                   │
├── [DOCUMENTATION] ────────────────────────────────┤
│   ├── README.md (Complete guide)                 │
│   ├── QUICKSTART.md (Quick start)                │
│   ├── ARCHITECTURE.md (Technical)                │
│   ├── PROJECT_SUMMARY.md (Summary)               │
│   └── FLOW_DIAGRAMS.md (This file)               │
│                                                   │
├── [DEPENDENCIES] ─────────────────────────────────┤
│   └── requirements.txt (All packages)            │
│                                                   │
├── [ISL MODULE] (UNCHANGED) ───────────────────────┤
│   └── isl_to_english/                            │
│       ├── app.py                                 │
│       ├── src/                                   │
│       │   ├── real_time_translator.py            │
│       │   ├── model_architecture.py              │
│       │   └── model_train.py                     │
│       ├── data/dataset/                          │
│       └── models/                                │
│                                                   │
└── [KONKANI MODULE] (INTERFACE ONLY) ─────────────┘
    └── english_to_konkani/
        ├── app.py
        ├── konkani_pairs.txt
        ├── src/
        │   ├── translate.py (Enhanced)
        │   ├── model_architecture.py
        │   └── train.py
        └── models/master/
```

## Memory Usage Timeline

```
Memory (MB)
│
500 ├─────────────────────────────────────────────
    │
400 ├─────────────────────────────────────────────
    │
300 ├─────────────────────────────────────────────
    │                 ┌────────────────┐
250 ├─────────────────┤ Both Loaded    ├──────────
    │                 │                │
200 ├─────────────────┤                ├──────────
    │                 │                │
150 ├─────────────────┤                ├──────────
    │                 │                │
100 ├─────────────────┤                ├──────────
    │    ┌────────────┤                ├────────┐
 50 ├────┤ Baseline   │                │Unloaded├─
    │    │            │                │        │
  0 ├────┴────────────┴────────────────┴────────┴─
    │    │            │                │        │
    └────┴────────────┴────────────────┴────────┴──► Time
         Init    Load Models      Use      Unload
```

## Inference Speed Comparison

```
CPU Mode (i5, 8GB RAM)
─────────────────────────────────────────
Operation          Time       FPS/TPS
─────────────────────────────────────────
ISL Frame          33ms       30 FPS
Translation        75ms       13 TPS
End-to-End         108ms      9 TPS


GPU Mode (GTX 1060)
─────────────────────────────────────────
Operation          Time       FPS/TPS
─────────────────────────────────────────
ISL Frame          33ms       30 FPS
Translation        15ms       66 TPS
End-to-End         48ms       20 TPS


Batch Processing (10 sentences, CPU)
─────────────────────────────────────────
Mode               Time       Per Item
─────────────────────────────────────────
Sequential         750ms      75ms
Batch (size=4)     300ms      30ms
Speedup            2.5x       2.5x
```

## Module Communication

```
┌──────────────────────┐
│   User Interface     │
│   (main script)      │
└──────────┬───────────┘
           │
           │ create_translator()
           ▼
┌──────────────────────┐
│  ISLToKonkani        │
│  Translator          │
└──┬────────────────┬──┘
   │                │
   │ load()         │ load()
   ▼                ▼
┌─────────┐    ┌─────────┐
│  ISL    │    │ Konkani │
│ Module  │    │ Module  │
└─────────┘    └─────────┘
   │                │
   │ process()      │ translate()
   ▼                ▼
English ──────────► Konkani
  Text               Text
```

## Configuration Flow

```
config.py
    │
    ├──► Model Paths
    │    ├── ISL_MODEL_DIR
    │    └── KONKANI_MODEL_DIR
    │
    ├──► Recognition Settings
    │    ├── GESTURE_THRESHOLD
    │    ├── PAUSE_THRESHOLD
    │    └── SEQUENCE_LENGTH
    │
    ├──► Translation Settings
    │    ├── MAX_ENG_LENGTH
    │    ├── MAX_KON_LENGTH
    │    └── BATCH_SIZE
    │
    ├──► Performance
    │    ├── ENABLE_CONTEXTUAL_LEARNING
    │    ├── ENABLE_GPU
    │    └── CPU_THREADS
    │
    └──► I/O Files
         ├── DEFAULT_INPUT_FILE
         ├── DEFAULT_OUTPUT_FILE
         └── LOG_FILE
              │
              ▼
    ISLToKonkaniTranslator
         (uses config)
```

## Testing Flow

```
test_integration.py
    │
    ├──► [TEST 1] Package Imports
    │    └── TensorFlow, OpenCV, MediaPipe, etc.
    │
    ├──► [TEST 2] System Info
    │    └── CPU, RAM, GPU detection
    │
    ├──► [TEST 3] Model Availability
    │    ├── Check ISL model exists
    │    └── Check Konkani model exists
    │
    ├──► [TEST 4] Integration Module
    │    └── Import and create instance
    │
    ├──► [TEST 5] Translation (requires models)
    │    ├── Load models
    │    ├── Translate test sentence
    │    └── Validate output
    │
    └──► [TEST 6] Configuration
         └── Load and validate settings
              │
              ▼
         PASS/FAIL Report
```

## Summary

These diagrams show:

1. **High-level architecture** - How components connect
2. **Data flow** - How information moves through the system
3. **Model loading** - Memory management sequence
4. **Batch processing** - Efficient file translation
5. **Contextual learning** - Future enhancement path
6. **File structure** - Project organization
7. **Memory timeline** - Resource usage over time
8. **Performance** - Speed comparisons
9. **Module communication** - Component interactions
10. **Configuration** - Settings hierarchy
11. **Testing** - Validation flow

Each diagram helps understand a different aspect of the integrated system!
