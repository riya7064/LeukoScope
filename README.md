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

### Architecture: EfficientNetB3
This project uses **EfficientNetB3**, a state-of-the-art convolutional neural network that balances accuracy and efficiency through compound scaling. EfficientNetB3 is particularly well-suited for medical imaging tasks.

**Model Specifications:**
- **Architecture**: EfficientNetB3 (pre-trained on ImageNet)
- **Base Model**: Transfer learning with ImageNet weights
- **Input Size**: 224x224x3 pixels (RGB images)
- **Framework**: TensorFlow/Keras
- **Output**: 4 classes with softmax activation
- **Parameters**: ~12 million trainable parameters

**Training Strategy**: 
- **Phase 1**: Transfer learning with frozen EfficientNetB3 base model
  - Only train custom classification head
  - Learning rate: 1e-4
  - Epochs: ~25
- **Phase 2**: Fine-tuning with unfrozen layers
  - Unfreeze entire model for fine-tuning
  - Learning rate: 1e-5 (lower for stability)
  - Epochs: ~10
- **Data Augmentation**: Rotation, shifts, zoom, horizontal flip
- **Class Balancing**: Weighted loss for handling imbalanced data
- **Regularization**: Dropout (0.4) and early stopping

**Model Files:**
- `best_model(pre).keras` - After transfer learning (Phase 1)
- `best_model.keras` - After fine-tuning (Phase 2)

**Why EfficientNetB3?**
- ✅ Excellent performance on medical imaging tasks
- ✅ Balanced accuracy-to-computation ratio
- ✅ Pre-trained features transfer well to microscopy images
- ✅ Efficient inference for real-time predictions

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

### Prerequisites
Before running the application, you need:
1. **Trained Model**: Download `best_model(pre).keras` (see below)
2. **Python Environment**: Python 3.8+ with required packages

### Download Pre-trained Model

**⚠️ Important**: The trained EfficientNetB3 model file is not included in this repository due to file size limitations.

**Model File Details:**
- **Filename**: `best_model(pre).keras`
- **Size**: ~200 MB
- **Download Link**: [Add your Google Drive/Kaggle/Hugging Face link here]

**After downloading**, place the model file in the project root directory:
```
LeukoScope/
├── blood_cancer_ui.py
├── best_model(pre).keras  ← Place here
└── ...
```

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

**Note**: Dataset files are not included in this repository due to size constraints.

To test the system:
1. Download the dataset separately (see Dataset section below)
2. Use images from the dataset folders:
   - `train/Benign/`
   - `train/[Malignant] early Pre-B/`
   - `train/[Malignant] Pre-B/`
   - `train/[Malignant] Pro-B/`
3. Or use images from `test/` and `val/` folders

## 📁 Dataset Information

### Dataset Structure

The blood cell cancer dataset is organized into training, validation, and test sets:

```
BloodCellDataset/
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

### Dataset Download

**⚠️ Important**: The dataset is not included in this GitHub repository due to file size limitations.

**Dataset Details:**
- **Source**: Blood Cell Cancer [ALL] - 4 Class Dataset
- **Size**: ~500 MB - 1 GB
- **Image Format**: JPG/PNG microscopy images
- **Classes**: 4 (Benign, Early Pre-B, Pre-B, Pro-B)
- **Split**: 70% train, 15% validation, 15% test

**Download Options:**
1. **Kaggle**: [Add Kaggle dataset link here]
2. **Google Drive**: [Add Google Drive link here]

**After downloading:**
1. Extract the dataset to the project directory
2. Ensure folder structure matches the layout above
3. Run training notebook to retrain if needed

## 📁 Project Structure

```
LeukoScope/
├── blood_cancer_ui.py          # Main UI application (Gradio)
├── best_model(pre).keras       # Pre-trained EfficientNetB3 model (download separately)
├── blood-cell-cancer-detection.ipynb  # Training notebook
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── .gitignore                  # Git ignore rules
└── GIT_SETUP_GUIDE.md          # Git setup instructions

# Dataset folders (not included in repo - download separately):
├── train/                      # Training dataset (70%)
├── val/                        # Validation dataset (15%)
└── test/                       # Test dataset (15%)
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
