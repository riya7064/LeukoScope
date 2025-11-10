"""
LeukoVision Analyzer - Enhanced Blood Cell Cancer Detection UI
Features: Grad-CAM heatmaps, Activity Score, Risk Assessment, Medical Dashboard
"""

import gradio as gr
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
from PIL import Image
import cv2
import matplotlib.pyplot as plt
from matplotlib.backends.backend_agg import FigureCanvasAgg
import io
from datetime import datetime
import os

# Model configuration
MODEL_PATH = r"C:\Users\riyar\Desktop\Josline\best_model_improved.keras"
IMG_SIZE = (224, 224)
CLASS_LABELS = ['Benign', 'Early', 'Pre', 'Pro']

# Global model variable
model = None

def load_tf_model():
    """Lazy load the EfficientNetB3 model"""
    global model
    if model is None:
        model = load_model(MODEL_PATH)
    return model

def get_gradcam_heatmap(model, img_array, last_conv_layer_name="top_conv", pred_index=None):
    """
    Generate Grad-CAM heatmap for interpretability
    """
    # Create gradient model
    grad_model = tf.keras.models.Model(
        [model.inputs],
        [model.get_layer(last_conv_layer_name).output, model.output]
    )
    
    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(img_array)
        if pred_index is None:
            pred_index = tf.argmax(predictions[0])
        class_channel = predictions[:, pred_index]
    
    # Compute gradients
    grads = tape.gradient(class_channel, conv_outputs)
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))
    conv_outputs = conv_outputs[0]
    heatmap = conv_outputs @ pooled_grads[..., tf.newaxis]
    heatmap = tf.squeeze(heatmap)
    heatmap = tf.maximum(heatmap, 0) / (tf.math.reduce_max(heatmap) + 1e-10)
    
    return heatmap.numpy()

def create_heatmap_overlay(original_img, heatmap, opacity=0.4):
    """
    Create heatmap overlay on original image
    """
    # Resize heatmap to match image
    heatmap_resized = cv2.resize(heatmap, (original_img.shape[1], original_img.shape[0]))
    heatmap_colored = cv2.applyColorMap(np.uint8(255 * heatmap_resized), cv2.COLORMAP_JET)
    
    # Overlay
    superimposed = cv2.addWeighted(original_img, 1-opacity, heatmap_colored, opacity, 0)
    return superimposed

def calculate_activity_score(heatmap):
    """
    Calculate activity score from heatmap (0-100 scale)
    Higher score = more suspicious/active regions
    """
    # Activity score based on mean and max intensity
    mean_intensity = np.mean(heatmap)
    max_intensity = np.max(heatmap)
    concentration = np.sum(heatmap > 0.7) / heatmap.size  # Hot spots
    
    # Weighted score
    activity = (mean_intensity * 40 + max_intensity * 30 + concentration * 30) * 100
    return min(100, activity)

def get_risk_level(activity_score, confidence, predicted_class):
    """
    Determine risk level based on activity score, confidence, and class
    """
    if predicted_class == 'Benign':
        if activity_score < 30:
            return "🟢 Low Risk", "success"
        elif activity_score < 60:
            return "🟠 Medium Risk", "warning"
        else:
            return "🟠 Medium Risk", "warning"
    else:  # Malignant classes
        if activity_score >= 70 and confidence >= 0.8:
            return "🔴 High Risk", "error"
        elif activity_score >= 50 or confidence >= 0.7:
            return "🟠 Medium Risk", "warning"
        else:
            return "🟠 Medium Risk", "warning"

def create_metrics_html(predicted_class, confidence, activity_score, risk_level, risk_color):
    """
    Create HTML for metrics display
    """
    return f"""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 20px; border-radius: 10px; color: white; margin: 10px 0;">
        <h2 style="margin: 0 0 15px 0; font-family: 'Segoe UI', sans-serif;">
            🔬 Analysis Results
        </h2>
    </div>
    
    <div style="background: white; padding: 20px; border-radius: 10px; 
                box-shadow: 0 2px 10px rgba(0,0,0,0.1); margin: 10px 0;">
        <table style="width: 100%; border-collapse: collapse; font-family: 'Segoe UI', sans-serif;">
            <tr style="border-bottom: 2px solid #f0f0f0;">
                <td style="padding: 15px; font-weight: 600; color: #666;">Predicted Class</td>
                <td style="padding: 15px; font-size: 18px; font-weight: bold; color: #333;">
                    {predicted_class}
                </td>
            </tr>
            <tr style="border-bottom: 2px solid #f0f0f0;">
                <td style="padding: 15px; font-weight: 600; color: #666;">Confidence Score</td>
                <td style="padding: 15px; font-size: 18px; font-weight: bold; color: #333;">
                    {confidence:.1%}
                </td>
            </tr>
            <tr style="border-bottom: 2px solid #f0f0f0;">
                <td style="padding: 15px; font-weight: 600; color: #666;">Activity Score</td>
                <td style="padding: 15px; font-size: 18px; font-weight: bold; color: #667eea;">
                    {activity_score:.2f} / 100
                </td>
            </tr>
            <tr>
                <td style="padding: 15px; font-weight: 600; color: #666;">Risk Level</td>
                <td style="padding: 15px; font-size: 20px; font-weight: bold;">
                    {risk_level}
                </td>
            </tr>
        </table>
    </div>
    
    <div style="background: #f8f9fa; padding: 15px; border-radius: 10px; 
                margin: 10px 0; border-left: 4px solid #667eea;">
        <p style="margin: 0; color: #666; font-size: 14px;">
            <strong>Interpretation:</strong> 
            {"Abnormal cell activity detected. Recommend further clinical evaluation." 
             if activity_score > 60 else "Cell activity within normal range."}
        </p>
    </div>
    """

def analyze_image(input_image, opacity=0.4):
    """
    Main analysis function
    """
    if input_image is None:
        return None, None, "Please upload an image first.", None, None
    
    # Load model
    model = load_tf_model()
    
    # Preprocess image
    img = Image.fromarray(input_image).convert('RGB')
    img_resized = img.resize(IMG_SIZE)
    img_array = image.img_to_array(img_resized) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    
    # Get predictions
    predictions = model.predict(img_array, verbose=0)
    pred_class_idx = np.argmax(predictions[0])
    predicted_class = CLASS_LABELS[pred_class_idx]
    confidence = float(predictions[0][pred_class_idx])
    
    # Generate Grad-CAM heatmap
    try:
        heatmap = get_gradcam_heatmap(model, img_array, pred_index=pred_class_idx)
        
        # Calculate activity score
        activity_score = calculate_activity_score(heatmap)
        
        # Create heatmap overlay
        img_cv = cv2.cvtColor(np.array(img_resized), cv2.COLOR_RGB2BGR)
        heatmap_overlay = create_heatmap_overlay(img_cv, heatmap, opacity)
        heatmap_overlay_rgb = cv2.cvtColor(heatmap_overlay, cv2.COLOR_BGR2RGB)
        
        # Get risk level
        risk_level, risk_color = get_risk_level(activity_score, confidence, predicted_class)
        
        # Create metrics HTML
        metrics_html = create_metrics_html(predicted_class, confidence, activity_score, risk_level, risk_color)
        
        # Create probability chart
        prob_chart = create_probability_chart(predictions[0])
        
        return (
            np.array(img_resized),  # Original image
            heatmap_overlay_rgb,     # Heatmap overlay
            metrics_html,            # Metrics HTML
            prob_chart,              # Probability chart
            heatmap_overlay_rgb      # For download
        )
    
    except Exception as e:
        error_msg = f"Error during analysis: {str(e)}"
        return np.array(img_resized), None, error_msg, None, None

def create_probability_chart(predictions):
    """
    Create bar chart of class probabilities
    """
    fig, ax = plt.subplots(figsize=(8, 4))
    colors = ['#2ecc71' if i == np.argmax(predictions) else '#3498db' for i in range(len(CLASS_LABELS))]
    bars = ax.barh(CLASS_LABELS, predictions * 100, color=colors)
    
    ax.set_xlabel('Confidence (%)', fontsize=12, fontweight='bold')
    ax.set_title('Class Probabilities', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlim(0, 100)
    
    # Add percentage labels
    for i, (bar, prob) in enumerate(zip(bars, predictions)):
        width = bar.get_width()
        ax.text(width + 2, bar.get_y() + bar.get_height()/2, 
                f'{prob*100:.1f}%', 
                ha='left', va='center', fontweight='bold')
    
    plt.tight_layout()
    
    # Convert to image
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
    buf.seek(0)
    plt.close()
    
    return Image.open(buf)

def create_ui():
    """
    Create Gradio interface with enhanced medical dashboard design
    """
    
    # Custom CSS
    custom_css = """
    .gradio-container {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif !important;
        background: linear-gradient(to bottom, #f8f9fa 0%, #ffffff 100%);
    }
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        text-align: center;
        border-radius: 15px;
        margin-bottom: 30px;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
    }
    .main-header h1 {
        color: white;
        margin: 0;
        font-size: 2.5em;
        font-weight: 700;
    }
    .main-header p {
        color: rgba(255,255,255,0.9);
        margin: 10px 0 0 0;
        font-size: 1.1em;
    }
    .download-btn {
        background: #667eea !important;
        color: white !important;
        border: none !important;
        padding: 10px 20px !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        cursor: pointer !important;
    }
    .download-btn:hover {
        background: #5568d3 !important;
    }
    """
    
    with gr.Blocks(css=custom_css, title="LeukoVision Analyzer") as interface:
        
        # Header
        gr.HTML("""
            <div class="main-header">
                <h1>🔬 LeukoVision Analyzer</h1>
                <p>AI-Powered Blood Cell Cancer Detection with Grad-CAM Heatmap Analysis</p>
            </div>
        """)
        
        gr.Markdown("""
        ### 📤 Upload Blood Cell Image
        Upload a microscopy image of blood cells for AI-powered analysis. 
        The system will provide cancer classification, activity score, and interpretable heatmap visualization.
        """)
        
        with gr.Row():
            with gr.Column(scale=1):
                input_image = gr.Image(
                    label="📷 Upload Image",
                    type="numpy",
                    height=400
                )
                
                opacity_slider = gr.Slider(
                    minimum=0,
                    maximum=1,
                    value=0.4,
                    step=0.1,
                    label="🎨 Heatmap Opacity",
                    info="Adjust overlay transparency"
                )
                
                analyze_btn = gr.Button(
                    "🔍 Analyze Image",
                    variant="primary",
                    size="lg"
                )
            
            with gr.Column(scale=1):
                gr.Markdown("### 🖼️ Visual Analysis")
                
                with gr.Tabs():
                    with gr.Tab("Original Image"):
                        output_original = gr.Image(label="Original", height=400)
                    
                    with gr.Tab("Heatmap Overlay"):
                        output_heatmap = gr.Image(label="Grad-CAM Heatmap", height=400)
        
        # Metrics section
        gr.Markdown("### 📊 Analysis Metrics")
        metrics_output = gr.HTML()
        
        # Probability chart
        gr.Markdown("### 📈 Class Probabilities")
        prob_chart_output = gr.Image(label="Confidence Distribution")
        
        # Hidden output for download
        heatmap_for_download = gr.State()
        
        # Download section
        gr.Markdown("### 💾 Export Results")
        with gr.Row():
            download_heatmap_btn = gr.Button("⬇️ Download Heatmap", elem_classes="download-btn")
            download_report_btn = gr.Button("⬇️ Download Report (PDF)", elem_classes="download-btn")
        
        # Disclaimer
        gr.Markdown("""
        ---
        ⚠️ **Medical Disclaimer**: This tool is for research and educational purposes only. 
        Always consult qualified healthcare professionals for medical diagnosis and treatment decisions.
        """)
        
        # Event handlers
        analyze_btn.click(
            fn=analyze_image,
            inputs=[input_image, opacity_slider],
            outputs=[output_original, output_heatmap, metrics_output, prob_chart_output, heatmap_for_download]
        )
        
        opacity_slider.change(
            fn=analyze_image,
            inputs=[input_image, opacity_slider],
            outputs=[output_original, output_heatmap, metrics_output, prob_chart_output, heatmap_for_download]
        )
        
        # Auto-analyze on upload
        input_image.change(
            fn=analyze_image,
            inputs=[input_image, opacity_slider],
            outputs=[output_original, output_heatmap, metrics_output, prob_chart_output, heatmap_for_download]
        )
    
    return interface

if __name__ == "__main__":
    print("🚀 Starting LeukoVision Analyzer...")
    print(f"📁 Model: {MODEL_PATH}")
    print("⏳ Model will load on first analysis\n")
    print("="*60)
    print("Launching Gradio Interface...")
    print("="*60 + "\n")
    
    # Create and launch
    interface = create_ui()
    interface.launch(
        server_name="127.0.0.1",
        server_port=7862,
        share=False,
        show_error=True
    )
