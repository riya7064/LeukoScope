import gradio as gr
import numpy as np
from PIL import Image
import os

# Lazy load TensorFlow and model to avoid compatibility issues
model = None
MODEL_PATH = r"C:\Users\riyar\Desktop\Josline\best_model(pre).keras"

def load_tf_model():
    """Lazy load TensorFlow and the model"""
    global model
    if model is None:
        import tensorflow as tf
        from tensorflow.keras.models import load_model as keras_load_model
        model = keras_load_model(MODEL_PATH)
    return model

# Define class labels (adjust these based on your actual classes)
class_labels = ['Benign', 'Early', 'Pre', 'Pro']

def predict_blood_cell(img):
    """
    Predict blood cell cancer type from uploaded image
    
    Args:
        img: PIL Image object
    
    Returns:
        dict: Dictionary with class labels and their probabilities
    """
    from tensorflow.keras.preprocessing import image
    
    # Load model if not already loaded
    model = load_tf_model()
    
    # Resize image to model input size
    img = img.resize((224, 224))
    
    # Convert to array and normalize
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    
    # Make prediction
    predictions = model.predict(img_array)
    
    # Create results dictionary
    # Gradio Label expects values between 0 and 1 (not percentages)
    results = {}
    for i, label in enumerate(class_labels):
        probability = float(predictions[0][i])  # Keep as 0-1 range
        results[label] = probability
    
    # Sort by probability (highest first)
    results = dict(sorted(results.items(), key=lambda x: x[1], reverse=True))
    
    return results

def create_ui():
    """Create Gradio interface"""
    
    # Custom CSS for better styling
    custom_css = """
    .gradio-container {
        font-family: 'Arial', sans-serif;
    }
    .title {
        text-align: center;
        color: #2c3e50;
    }
    .description {
        text-align: center;
        color: #7f8c8d;
    }
    """
    
    with gr.Blocks(css=custom_css, title="Blood Cell Cancer Detection") as interface:
        gr.Markdown(
            """
            # 🔬 Blood Cell Cancer Detection System
            ### Upload a blood cell image to detect cancer type
            
            This AI model classifies blood cells into 4 categories:
            - **Benign**: Non-cancerous cells
            - **Early**: Early stage cancer
            - **Pre**: Pre-cancer stage
            - **Pro**: Progressive cancer
            """,
            elem_classes="title"
        )
        
        with gr.Row():
            with gr.Column(scale=1):
                # Input image
                input_image = gr.Image(
                    label="Upload Blood Cell Image",
                    type="pil",
                    height=400
                )
                
                # Predict button
                predict_btn = gr.Button(
                    "🔍 Analyze Image",
                    variant="primary",
                    size="lg"
                )
                
                # Clear button
                clear_btn = gr.Button("🗑️ Clear", variant="secondary")
            
            with gr.Column(scale=1):
                # Output label
                output_label = gr.Label(
                    label="Prediction Results",
                    num_top_classes=4
                )
                
                gr.Markdown(
                    """
                    ### 📊 How to interpret results:
                    - The percentages show the model's confidence for each class
                    - Higher percentage = Higher confidence
                    - **Benign** means no cancer detected
                    - Consult a medical professional for diagnosis
                    
                    ⚠️ **Disclaimer**: This is an AI tool for research purposes only. 
                    Always consult healthcare professionals for medical diagnosis.
                    """
                )
        
        # Example images section (optional)
        gr.Markdown("### 📁 Example Images")
        gr.Markdown("Upload your own blood cell microscopy images (PNG, JPG, JPEG formats)")
        
        # Set up button actions
        predict_btn.click(
            fn=predict_blood_cell,
            inputs=input_image,
            outputs=output_label
        )
        
        clear_btn.click(
            fn=lambda: (None, None),
            inputs=None,
            outputs=[input_image, output_label]
        )
        
        # Also predict on image upload
        input_image.change(
            fn=predict_blood_cell,
            inputs=input_image,
            outputs=output_label
        )
    
    return interface

if __name__ == "__main__":
    print("🚀 Starting Blood Cell Cancer Detection UI...")
    print(f"📁 Model path: {MODEL_PATH}")
    print("⏳ Model will load on first prediction")
    print("\n" + "="*60)
    print("Starting Gradio Interface...")
    print("="*60 + "\n")
    
    # Create and launch the interface
    interface = create_ui()
    interface.launch(
        share=False,  # Set to True if you want a public link
        server_name="127.0.0.1",
        server_port=7861,
        show_error=True
    )
