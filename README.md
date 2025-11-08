# 🔬 Blood Cell Cancer Detection System

A deep learning-based web application for detecting and classifying blood cell cancer using microscopy images. This system uses EfficientNetB3 architecture to classify blood cells into four categories: Benign, Early Pre-B, Pre-B, and Pro-B stages.

## 📋 Table of Contents
- [Features](#features)
- [Model Information](#model-information)
- [Installation](#installation)
- [Usage](#usage)
- [Dataset Structure](#dataset-structure)
- [Requirements](#requirements)
- [Results](#results)

## ✨ Features

- 🎯 **High Accuracy**: Achieves excellent classification performance on blood cell images
- 🖼️ **Easy-to-Use Interface**: Simple drag-and-drop web interface powered by Gradio
- ⚡ **Real-Time Predictions**: Instant analysis of uploaded images
- 📊 **Confidence Scores**: Shows probability percentages for all cancer types
- 🔍 **Four-Class Classification**:
  - **Benign**: Non-cancerous cells
  - **Early**: Early stage Pre-B cancer ([Malignant] early Pre-B)
  - **Pre**: Pre-B stage cancer ([Malignant] Pre-B)
  - **Pro**: Pro-B stage cancer ([Malignant] Pro-B)

## 🧠 Model Information

- **Architecture**: EfficientNetB3 (pre-trained on ImageNet)
- **Input Size**: 224x224 pixels
- **Framework**: TensorFlow/Keras
- **Training Strategy**: 
  - Transfer learning with frozen base model
  - Fine-tuning with unfrozen layers
  - Data augmentation for improved generalization
  - Class weights for handling imbalanced data
- **Model File**: `best_model(pre).keras`

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- Anaconda (recommended) or pip

### Step 1: Clone or Download the Project
```bash
cd C:\Users\riyar\Desktop\Josline
```

### Step 2: Install Required Packages
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install tensorflow==2.15.0
pip install gradio==3.50.2
pip install pillow==10.1.0
pip install numpy==1.24.3
```

## 💻 Usage

### Running the Web Interface

1. **Start the Application**:
   ```bash
   python blood_cancer_ui.py
   ```

2. **Access the Interface**:
   - Open your web browser
   - Navigate to: `http://127.0.0.1:7861`

3. **Upload and Analyze**:
   - Click the upload area or drag & drop a blood cell image
   - View instant predictions with confidence percentages
   - Results are automatically displayed

### Using Sample Images

Test the system with images from the dataset folders:
- `train/Benign/`
- `train/[Malignant] early Pre-B/`
- `train/[Malignant] Pre-B/`
- `train/[Malignant] Pro-B/`

Or use images from `test/` and `val/` folders.

## 📁 Dataset Structure

```
Josline/
├── blood_cancer_ui.py          # Main UI application
├── best_model(pre).keras       # Pre-trained model (transfer learning)
├── best_model.keras            # Fine-tuned model
├── blood-cell-cancer-detection.ipynb  # Training notebook
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── train/                      # Training dataset (70%)
│   ├── Benign/
│   ├── [Malignant] early Pre-B/
│   ├── [Malignant] Pre-B/
│   └── [Malignant] Pro-B/
├── val/                        # Validation dataset (15%)
│   ├── Benign/
│   ├── [Malignant] early Pre-B/
│   ├── [Malignant] Pre-B/
│   └── [Malignant] Pro-B/
└── test/                       # Test dataset (15%)
    ├── Benign/
    ├── [Malignant] early Pre-B/
    ├── [Malignant] Pre-B/
    └── [Malignant] Pro-B/
```

## 📦 Requirements

```
gradio==3.50.2
tensorflow==2.15.0
pillow==10.1.0
numpy==1.24.3
```

## 📊 Results

The model demonstrates strong performance across all classes:

- **Training**: Uses data augmentation and class weights for balanced learning
- **Validation**: Monitored during training for early stopping
- **Test Set**: Final evaluation on unseen data

### Model Performance
- High accuracy in distinguishing benign from malignant cells
- Effective classification of different cancer stages
- Normalized confusion matrix available in training notebook

## 🎨 Interface Features

### Prediction Results Display
- **Visual Progress Bars**: Color-coded confidence levels
- **Sorted Results**: Highest confidence predictions shown first
- **Clear Labels**: Easy-to-understand class names
- **Instant Feedback**: Results appear immediately after upload

### User-Friendly Design
- 🖼️ Large image preview area
- 🔍 Single-click analysis
- 🗑️ Clear button to reset
- 📱 Responsive layout

## ⚠️ Important Disclaimer

**This is an AI research tool for educational and research purposes only.**

- Not intended for clinical diagnosis
- Always consult qualified healthcare professionals for medical decisions
- Results should be verified by medical experts
- Not a replacement for professional medical testing

## 🔧 Troubleshooting

### Port Already in Use
If you see "Cannot find empty port in range: 7861-7861":
- The previous instance is still running
- Close it and restart, or
- Change the port in `blood_cancer_ui.py` (line 167)

### TensorFlow Loading Issues
If TensorFlow takes long to load:
- The model loads on first prediction (not at startup)
- First prediction may take 10-15 seconds
- Subsequent predictions are instant

### Model Not Found
Ensure `best_model(pre).keras` is in the same directory as `blood_cancer_ui.py`

## 📝 Training Your Own Model

See `blood-cell-cancer-detection.ipynb` for:
- Complete training pipeline
- Data preprocessing steps
- Model architecture details
- Evaluation metrics
- Visualization of results

## 🤝 Contributing

This is a research project. Feel free to:
- Report issues
- Suggest improvements
- Extend functionality
- Use for educational purposes

## 📄 License

This project is for educational and research purposes.

## 👨‍💻 Technical Details

### Data Preprocessing
- Image rescaling (0-1 normalization)
- Data augmentation (rotation, shifts, flips)
- Target size: 224x224x3

### Model Architecture
- Base: EfficientNetB3 (ImageNet weights)
- Global Average Pooling
- Dropout (0.4)
- Dense layer (4 classes, softmax activation)

### Training Configuration
- Optimizer: Adam (1e-4 learning rate for transfer learning, 1e-5 for fine-tuning)
- Loss: Categorical Crossentropy
- Metrics: Accuracy
- Callbacks: Early Stopping, Model Checkpoint

## 🌟 Future Improvements

Potential enhancements:
- [ ] Batch image processing
- [ ] Export results to PDF/CSV
- [ ] Model performance visualization
- [ ] Additional cancer types
- [ ] Grad-CAM visualization for explainability
- [ ] Mobile app version

---

**Built with ❤️ using TensorFlow, Keras, and Gradio**

For questions or support, please refer to the training notebook or documentation.
