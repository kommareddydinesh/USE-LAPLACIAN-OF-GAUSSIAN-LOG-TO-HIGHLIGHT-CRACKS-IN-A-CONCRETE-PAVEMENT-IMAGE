import streamlit as st
import cv2
import numpy as np
import time
from io import BytesIO
from PIL import Image

st.set_page_config(page_title=" Crack Detection System", layout="wide", initial_sidebar_state="expanded")

# Enhanced Custom CSS with modern design
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 0;
    }
    
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        background: white;
        border-radius: 20px;
        margin: 20px;
        box-shadow: 0 20px 60px rgba(0,0,0,0.3);
    }
    
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 20px 0;
        margin-bottom: 10px;
        animation: fadeInDown 0.8s ease-out;
    }
    
    .subtitle {
        text-align: center;
        padding: 15px 30px;
        background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
        border-radius: 15px;
        margin-bottom: 30px;
        border-left: 5px solid #667eea;
        animation: fadeIn 1s ease-out;
    }
    
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 12px 24px;
        border-radius: 10px;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }
    
    .stButton>button:active {
        transform: translateY(0px);
    }
    
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
        color: #667eea;
    }
    
    [data-testid="stMetricLabel"] {
        font-weight: 600;
        color: #333;
    }
    
    .metric-container {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        transition: transform 0.3s ease;
    }
    
    .metric-container:hover {
        transform: translateY(-5px);
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    .stDownloadButton>button {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        border: none;
        padding: 12px 24px;
        border-radius: 10px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(17, 153, 142, 0.4);
    }
    
    .stDownloadButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(17, 153, 142, 0.6);
    }
    
    h1, h2, h3 {
        color: #2d3748;
        font-weight: 700;
    }
    
    .upload-section {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 30px;
        border-radius: 20px;
        margin: 20px 0;
        box-shadow: 0 10px 30px rgba(240, 147, 251, 0.3);
    }
    
    .upload-section h2 {
        color: white;
        margin-bottom: 20px;
    }
    
    .success-box {
        background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
        padding: 20px;
        border-radius: 15px;
        border-left: 5px solid #38ef7d;
        margin: 20px 0;
    }
    
    .stage-card {
        background: white;
        padding: 15px;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
    }
    
    .stage-card:hover {
        transform: scale(1.05);
        box-shadow: 0 8px 25px rgba(0,0,0,0.2);
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeIn {
        from {
            opacity: 0;
        }
        to {
            opacity: 1;
        }
    }
    
    .stAlert {
        border-radius: 10px;
        border: none;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    hr {
        margin: 30px 0;
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #667eea, transparent);
    }
    
    .footer {
        text-align: center;
        padding: 30px;
        background: linear-gradient(135deg, #667eea10 0%, #764ba210 100%);
        border-radius: 15px;
        margin-top: 40px;
    }
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: white;
    }
    
    [data-testid="stSidebar"] .stSlider {
        color: white;
    }
    
    section[data-testid="stFileUploadDropzone"] {
        background: white;
        border: 3px dashed #667eea;
        border-radius: 15px;
        padding: 30px;
        transition: all 0.3s ease;
    }
    
    section[data-testid="stFileUploadDropzone"]:hover {
        border-color: #764ba2;
        background: #f8f9ff;
    }
    </style>
""", unsafe_allow_html=True)

# Animated Header
st.markdown('<p class="main-header">🔍Crack Detection System</p>', unsafe_allow_html=True)
st.markdown("""
<div class='subtitle'>
    <b>🚀 Advanced Surface Analysis Platform</b><br>
    Utilizing <b>Enhanced LoG Filtering</b>, <b>CLAHE Contrast Enhancement</b>, 
    and <b>Multi-Threshold Analysis</b> for precision defect identification
</div>
""", unsafe_allow_html=True)

# --- Enhanced Sidebar ---
st.sidebar.markdown("<h2 style='color: white; text-align: center;'>⚙️ Control Panel</h2>", unsafe_allow_html=True)
st.sidebar.markdown("---")

st.sidebar.markdown("<h3 style='color: white;'>🎛️ Detection Parameters</h3>", unsafe_allow_html=True)
threshold_value = st.sidebar.slider("Manual Threshold", 5, 150, 35, help="Lower values = more sensitive detection")
blur_size = st.sidebar.slider("Gaussian Blur Kernel", 1, 15, 5, step=2, help="Higher values = smoother image")
clahe_clip = st.sidebar.slider("CLAHE Clip Limit", 1.0, 5.0, 3.0, 0.5, help="Contrast enhancement strength")
adaptive_block = st.sidebar.slider("Adaptive Block Size", 3, 21, 11, step=2, help="Local threshold window size")

st.sidebar.markdown("---")
st.sidebar.markdown("<h3 style='color: white;'>🎥 Camera Options</h3>", unsafe_allow_html=True)
use_camera = st.sidebar.checkbox("Enable Webcam Detection", value=False)
show_stages = st.sidebar.checkbox("Show Processing Stages", value=True)

st.sidebar.markdown("---")
st.sidebar.markdown("""
<div style='background: rgba(255,255,255,0.1); padding: 15px; border-radius: 10px; color: white;'>
    <b>💡 Pro Tip:</b><br>
    Adjust threshold values for different surface types and lighting conditions for optimal results.
</div>
""", unsafe_allow_html=True)

# --- Enhanced Crack Detection Function ---
def enhanced_crack_detection(image, blur_k=5, thresh_val=35, clahe_limit=3.0, adapt_block=11):
    """
    Advanced crack detection using multiple image processing techniques.
    """
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=clahe_limit, tileGridSize=(8, 8))
    enhanced = clahe.apply(gray)
    blur = cv2.GaussianBlur(enhanced, (blur_k, blur_k), 0)
    log = cv2.Laplacian(blur, cv2.CV_64F)
    log = np.uint8(np.absolute(log))
    log_enhanced = cv2.normalize(log, None, 0, 255, cv2.NORM_MINMAX)
    
    adaptive_thresh = cv2.adaptiveThreshold(
        log_enhanced, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
        cv2.THRESH_BINARY, adapt_block, 2
    )
    
    _, manual_thresh = cv2.threshold(log_enhanced, thresh_val, 255, cv2.THRESH_BINARY)
    combined = cv2.bitwise_and(adaptive_thresh, manual_thresh)
    kernel = np.ones((2, 2), np.uint8)
    combined = cv2.morphologyEx(combined, cv2.MORPH_OPEN, kernel, iterations=1)
    
    overlay = image.copy()
    overlay[combined == 255] = [0, 0, 255]
    blended = cv2.addWeighted(image, 0.6, overlay, 0.4, 0)
    kernel_dilate = np.ones((3, 3), np.uint8)
    combined_thick = cv2.dilate(combined, kernel_dilate, iterations=1)
    blended[combined_thick == 255] = [0, 0, 255]
    
    crack_pixels = np.sum(combined == 255)
    total_pixels = combined.size
    crack_percentage = (crack_pixels / total_pixels) * 100
    
    return enhanced, log_enhanced, adaptive_thresh, manual_thresh, combined, blended, crack_percentage

# --- File Upload Section ---
st.markdown("<div class='upload-section'>", unsafe_allow_html=True)
st.markdown("<h2>📤 Upload Image for Analysis</h2>", unsafe_allow_html=True)
uploaded_file = st.file_uploader("Choose a surface image (JPG, JPEG, PNG)", type=["jpg", "jpeg", "png"], label_visibility="collapsed")
st.markdown("</div>", unsafe_allow_html=True)

if uploaded_file is not None:
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    image = cv2.imdecode(file_bytes, 1)

    if image is None:
        st.error("❌ Failed to load image. Please upload a valid image file.")
    else:
        with st.spinner("🔍 Analyzing image for cracks..."):
            time.sleep(0.5)  # Visual feedback
            enhanced, log_enhanced, adaptive_thresh, manual_thresh, combined, blended, crack_pct = enhanced_crack_detection(
                image, blur_size, threshold_value, clahe_clip, adaptive_block
            )

        st.markdown("<div class='success-box'>", unsafe_allow_html=True)
        st.success("✅ Analysis Complete!")
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Enhanced Metrics with custom styling
        col_m1, col_m2, col_m3 = st.columns(3)
        with col_m1:
            st.markdown("<div class='metric-container'>", unsafe_allow_html=True)
            st.metric("📐 Image Size", f"{image.shape[1]} × {image.shape[0]} px")
            st.markdown("</div>", unsafe_allow_html=True)
        with col_m2:
            st.markdown("<div class='metric-container'>", unsafe_allow_html=True)
            st.metric("🔴 Crack Coverage", f"{crack_pct:.3f}%")
            st.markdown("</div>", unsafe_allow_html=True)
        with col_m3:
            st.markdown("<div class='metric-container'>", unsafe_allow_html=True)
            status = "⚠️ Defects Detected" if crack_pct > 0.1 else "✅ Minimal Defects"
            st.metric("📊 Status", status)
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("---")

        if show_stages:
            st.subheader("🧩 Processing Pipeline Stages")
            col1, col2, col3, col4 = st.columns(4)
            
            stages = [
                (cv2.cvtColor(image, cv2.COLOR_BGR2RGB), "1️⃣ Original Image"),
                (enhanced, "2️⃣ CLAHE Enhanced"),
                (log_enhanced, "3️⃣ LoG Filtered"),
                (combined, "4️⃣ Binary Mask")
            ]
            
            for col, (img, caption) in zip([col1, col2, col3, col4], stages):
                with col:
                    st.markdown("<div class='stage-card'>", unsafe_allow_html=True)
                    st.image(img, caption=caption, use_container_width=True)
                    st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("---")

        # Final Results
        st.subheader("🎯 Final Detection Result")
        col_a, col_b = st.columns(2)
        
        with col_a:
            st.markdown("<div class='stage-card'>", unsafe_allow_html=True)
            st.image(cv2.cvtColor(image, cv2.COLOR_BGR2RGB), caption="Original Image", use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)
        with col_b:
            st.markdown("<div class='stage-card'>", unsafe_allow_html=True)
            st.image(cv2.cvtColor(blended, cv2.COLOR_BGR2RGB), caption="Crack Detection Overlay (Red)", use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

        # Download Section
        st.markdown("---")
        st.subheader("💾 Download Results")
        col_d1, col_d2 = st.columns(2)
        
        with col_d1:
            result_pil = Image.fromarray(cv2.cvtColor(blended, cv2.COLOR_BGR2RGB))
            buf = BytesIO()
            result_pil.save(buf, format="PNG")
            st.download_button(
                label="📥 Download Detection Overlay",
                data=buf.getvalue(),
                file_name="crack_detection_overlay.png",
                mime="image/png",
                use_container_width=True
            )
        
        with col_d2:
            mask_pil = Image.fromarray(combined)
            buf2 = BytesIO()
            mask_pil.save(buf2, format="PNG")
            st.download_button(
                label="📥 Download Binary Mask",
                data=buf2.getvalue(),
                file_name="crack_binary_mask.png",
                mime="image/png",
                use_container_width=True
            )

# --- Webcam Section ---
if use_camera:
    st.markdown("---")
    st.markdown("<h2 style='text-align: center;'>🎥 Real-Time Webcam Detection</h2>", unsafe_allow_html=True)

    if "run_camera" not in st.session_state:
        st.session_state.run_camera = False

    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        if st.button("▶️ Start Camera", use_container_width=True):
            st.session_state.run_camera = True
    with col_btn2:
        if st.button("⏹ Stop Camera", use_container_width=True):
            st.session_state.run_camera = False

    FRAME_WINDOW = st.empty()
    metric_col1, metric_col2 = st.columns(2)
    fps_metric = metric_col1.empty()
    crack_metric = metric_col2.empty()

    stage_title = st.empty()
    stage_col1, stage_col2, stage_col3 = st.columns(3)
    stage_img1 = stage_col1.empty()
    stage_img2 = stage_col2.empty()
    stage_img3 = stage_col3.empty()

    if st.session_state.run_camera:
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            st.error("❌ Camera not accessible. Please check permissions.")
            st.session_state.run_camera = False
        else:
            fps_start_time = time.time()
            frame_count = 0
            fps = 0

            while st.session_state.run_camera:
                ret, frame = cap.read()
                if not ret:
                    st.warning("⚠️ Failed to capture frame.")
                    break

                enhanced, log_enhanced, adaptive_thresh, manual_thresh, combined, blended, crack_pct = enhanced_crack_detection(
                    frame, blur_size, threshold_value, clahe_clip, adaptive_block
                )

                frame_count += 1
                if frame_count % 10 == 0:
                    fps = 10 / (time.time() - fps_start_time)
                    fps_start_time = time.time()

                FRAME_WINDOW.image(cv2.cvtColor(blended, cv2.COLOR_BGR2RGB), channels="RGB", use_container_width=True)
                fps_metric.metric("🎬 FPS", f"{fps:.1f}")
                crack_metric.metric("🔴 Crack Coverage", f"{crack_pct:.3f}%")

                if show_stages:
                    stage_title.markdown("#### 🔍 Live Processing Stages")
                    stage_img1.image(enhanced, caption="CLAHE", use_container_width=True)
                    stage_img2.image(log_enhanced, caption="LoG", use_container_width=True)
                    stage_img3.image(combined, caption="Binary", use_container_width=True)

                time.sleep(0.03)

            cap.release()
            st.info("📷 Camera stopped.")

# Footer
st.markdown("<div class='footer'>", unsafe_allow_html=True)
st.markdown("""
<h4>🏗️ Built with Cutting-Edge Technology</h4>
<p><b>Powered by:</b> Streamlit • OpenCV • NumPy • Advanced Computer Vision</p>
<p style='color: #666; font-size: 0.9rem;'></p>
""", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)