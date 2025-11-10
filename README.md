# 🔬 LeukoScope — Dynamic Leukemia Activity Detection

**AI-Powered Blood Cell Cancer Detection with Visual Interpretability & Activity Scoring**

LeukoScope is a next-generation AI system that goes beyond traditional static image classification. By combining **EfficientNetB3 CNN** for morphological feature extraction with **Grad-CAM heatmaps** for visual interpretability and **activity scoring** for quantifying cell behavior, this system provides clinically meaningful insights into leukemia progression.

Unlike traditional models that simply classify "Cancer or Not," LeukoScope:
- ✅ **Detects abnormal cell patterns** with spatial attention
- ✅ **Generates interpretable heatmaps** showing where cancer activity is concentrated  
- ✅ **Calculates Activity Scores (0-100)** indicating aggressiveness
- ✅ **Provides risk-level assessments** with color-coded indicators
- ✅ **Offers transparent AI decisions** doctors can trust and understand

## 📋 Table of Contents
- [What Makes This Innovative](#what-makes-this-innovative)
- [Features](#features)
- [Model Information](#model-information)
- [Installation](#installation)
- [Usage](#usage)
- [Dataset Information](#dataset-information)
- [Project Structure](#project-structure)
- [Technical Workflow](#technical-workflow)
- [Clinical Impact](#clinical-impact)
- [Requirements](#requirements)
- [Results](#results)

## 🎯 What Makes This Innovative?

**Traditional Approach:**
- Examines only static microscopic images
- Focuses solely on cell shapes and colors
- Provides binary classification ("Cancer" or "Not Cancer")
- Lacks interpretability — doctors can't see *why* the model decided

**LeukoScope Approach:**
- **CNN Feature Extraction**: EfficientNetB3 extracts deep morphological features (shape, texture, nucleus patterns)
- **Grad-CAM Visualization**: Highlights suspicious regions with color-coded heatmaps
- **Activity Score**: Quantifies how "aggressive" or "suspicious" the detected cells are (0-100 scale)
- **Risk Assessment**: Automatic categorization into Low/Medium/High risk with clinical context
- **Explainable AI**: Doctors see *what* was detected and *where* in the image

> "LeukoScope transforms cancer detection from a simple classification task into a **dynamic, explainable, and clinically meaningful analysis** of cell behavior."

## ✨ Features

### 🎯 Core Capabilities
- **🔍 Four-Class Classification**: Accurately distinguishes between Benign, Early Pre-B, Pre-B, and Pro-B leukemia stages
- **🗺️ Grad-CAM Heatmaps**: Visual explanation showing which cell regions influenced the prediction
- **📊 Activity Score (0-100)**: Quantifies cancer cell aggressiveness based on spatial activation patterns
- **🚨 Risk Level Assessment**: Automatic categorization with color-coded badges:
  - � **Low Risk** - Normal cell activity
  - 🟠 **Medium Risk** - Moderate abnormalities detected
  - 🔴 **High Risk** - Aggressive cancer patterns identified

### 💻 User Experience
- **⚡ Real-Time Analysis**: Instant predictions on image upload
- **🎨 Interactive Visualization**: Adjustable heatmap opacity for comparing before/after views
- **📈 Confidence Metrics**: Probability distribution across all classes
- **💾 Export Functionality**: Download heatmaps and analysis reports
- **� Medical Dashboard UI**: Professional, clean interface designed for clinical environments

### 🧠 Technical Excellence
- **State-of-the-Art Architecture**: EfficientNetB3 pre-trained on ImageNet
- **Transfer Learning**: Fine-tuned on blood cell microscopy data
- **Explainable AI**: Grad-CAM ensures model decisions are transparent
- **Robust Performance**: Handles class imbalance with weighted loss
- **Production-Ready**: Lazy model loading for efficient resource usage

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
├── leuko_vision_ui.py          # 🚀 Enhanced UI with Grad-CAM & Activity Score
├── blood_cancer_ui.py          # 📱 Simple classification UI (legacy)
├── best_model_improved.keras   # 🧠 Fine-tuned EfficientNetB3 model
├── best_model(pre).keras       # 📦 Pre-trained model (download separately)
├── blood-cell-cancer-detection.ipynb  # 📓 Original training notebook
├── improved-cancer-detection.ipynb    # 📓 Enhanced training with Grad-CAM
├── requirements.txt            # 📋 Python dependencies
├── README.md                   # 📖 This file
├── .gitignore                  # 🚫 Git ignore rules
└── GIT_SETUP_GUIDE.md          # 📝 Git setup instructions

# Dataset folders (not included in repo - download separately):
├── train/                      # Training dataset (70%)
├── val/                        # Validation dataset (15%)
└── test/                       # Test dataset (15%)
```

## 🔄 Technical Workflow

### Step 1: Input
Upload blood smear microscopy images (single image or sequence of frames)

### Step 2: CNN Feature Extraction
- EfficientNetB3 processes the image at 224×224 resolution
- Extracts deep morphological features (cell shape, texture, nucleus visibility)
- ~12M trainable parameters capture fine-grained patterns

### Step 3: Classification
- Global Average Pooling aggregates spatial features
- Dense layer with softmax outputs probability distribution
- Four classes: Benign, Early Pre-B, Pre-B, Pro-B

### Step 4: Grad-CAM Heatmap Generation
- Identifies which regions activated the prediction
- Generates color-coded overlay (red = high activation, blue = low)
- Provides spatial interpretability

### Step 5: Activity Score Calculation
```python
activity_score = (mean_intensity × 40 + max_intensity × 30 + hotspot_concentration × 30) × 100
```
- **Mean Intensity**: Overall activation level
- **Max Intensity**: Peak suspicious regions  
- **Hotspot Concentration**: Percentage of highly activated pixels
- **Output**: 0-100 scale (higher = more aggressive)

### Step 6: Risk Assessment
Combines predicted class, confidence, and activity score:
- **Benign + Low Activity** → 🟢 Low Risk
- **Malignant + Medium Activity/Confidence** → 🟠 Medium Risk
- **Malignant + High Activity + High Confidence** → 🔴 High Risk

## 🏥 Clinical Impact

### Traditional ML Diagnosis vs. LeukoScope

| Traditional Approach | LeukoScope (Enhanced) |
|---------------------|----------------------|
| ❌ Only identifies cancer presence | ✅ Shows **where** cancer is forming |
| ❌ Uses only static images | ✅ Analyzes spatial patterns & cell distribution |
| ❌ Black-box predictions | ✅ Transparent with **heatmap visualization** |
| ❌ No severity measure | ✅ **Activity Score** predicts aggressiveness |
| ❌ Binary output | ✅ Multi-stage classification with risk levels |

### Model Outputs Explained

| Output | Clinical Meaning |
|--------|-----------------|
| **Predicted Cell Type** | Benign / Early Pre-B / Pre-B / Pro-B leukemia stage |
| **Confidence Score** | Model's certainty (0-100%) — aids clinical decision-making |
| **Activity Score** | Quantitative measure of cell aggressiveness (0-100) |
| **Heatmap Visualization** | Shows affected regions on microscope slide for pathologist review |
| **Risk Level** | Quick triage indicator for clinical priority |

### Real-World Application
1. **Screening**: Rapid triage of blood samples
2. **Diagnosis Support**: Second opinion for pathologists
3. **Monitoring**: Track disease progression over time
4. **Research**: Study spatial patterns in leukemia development
5. **Education**: Training tool with visual explanations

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
