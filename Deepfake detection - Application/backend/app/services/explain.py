import numpy as np
import tensorflow as tf
import cv2
import base64
from PIL import Image
import io
from app.services.inference import detector

def get_last_conv_layer_name(model):
    """
    Finds the name of the last Convolutional layer in the model.
    """
    for layer in reversed(model.layers):
        if 'conv' in layer.name.lower() or isinstance(layer, tf.keras.layers.Conv2D):
            return layer.name
    return None

def make_gradcam_heatmap(img_array, model, last_conv_layer_name, pred_index=None):
    """
    Generates Grad-CAM heatmap for a specific input image.
    """
    # Create a model that maps the input image to the activations of the last conv layer
    # and the output class predictions
    grad_model = tf.keras.models.Model(
        [model.inputs], [model.get_layer(last_conv_layer_name).output, model.output]
    )

    # Convert to eager tensor if not already
    img_tensor = tf.cast(img_array, tf.float32)

    with tf.GradientTape() as tape:
        last_conv_layer_output, preds = grad_model(img_tensor)
        if pred_index is None:
            pred_index = tf.argmax(preds[0])
        class_channel = preds[:, pred_index]

    # Compute the gradient of the output neuron (top predicted or chosen) 
    # with regard to the output feature map of the last conv layer
    grads = tape.gradient(class_channel, last_conv_layer_output)

    # Global average pooling of the gradients
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))

    # Multiply each channel in the feature map array
    # by "how important this channel is" with regard to the top predicted class
    last_conv_layer_output = last_conv_layer_output[0]
    heatmap = last_conv_layer_output @ pooled_grads[..., tf.newaxis]
    heatmap = tf.squeeze(heatmap)

    # ReLU to keep only positive influence
    heatmap = tf.maximum(heatmap, 0) / tf.math.reduce_max(heatmap)
    return heatmap.numpy()

def generate_explanation(image_bytes: bytes) -> dict:
    model = detector._model
    if not model:
        raise ValueError("Model not loaded yet")
        
    last_conv_layer_name = get_last_conv_layer_name(model)
    if not last_conv_layer_name:
         # Fallback or error if no conv layer found (unlikely for CNN)
        raise ValueError("No convolutional layer found for Grad-CAM explanation")

    # Reuse preprocessing from detector
    # Need to convert bytes to Image first
    pil_image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
    
    # Preprocess returns (1, 224, 224, 3) normalized [-1, 1]
    img_array = detector.preprocess_image(pil_image)
    
    # Get raw prediction to confirm label
    preds = model.predict(img_array)
    confidence = float(preds[0][0])
    label = "deepfake" if confidence > 0.5 else "real"
    
    # For Grad-CAM, if the output is single sigmoid neuron:
    # 0 -> Real, 1 -> Fake.
    # If prediction is < 0.5 (Real), we might want to explain "Why Real?" -> minimize output?
    # Or explain "Why Fake?" -> maximize output.
    # Typically Grad-CAM explains the target class.
    # If result is Real, we explain class 0. Since it's 1 neuron, explaining class 0 is tricky with simple gradients 
    # on the output node directly if it's just `output`. 
    # For Sigmoid: output is P(Fake). 
    # To explain "Real", we can explain (1 - output). 
    # For simplicity, if we want to see what parts contribute to "Fake" score, just gradient of output.
    # If score is low (Real), the heatmap might be cold. 
    # Let's try attempting to explain the *predicted class*.
    # If predicted Real (score low), we want gradients of (1-y).
    # If predicted Fake (score high), we want gradients of y.
    
    # We will handle this in make_gradcam_heatmap slightly differently or wrapper.
    # Actually `make_gradcam_heatmap` above takes `pred_index`. 
    # But our model has 1 output node. 
    # We will modify `make_gradcam_heatmap` logic slightly inside here or specialized version.
    
    # Specialized Grad-CAM for 1-output Sigmoid
    grad_model = tf.keras.models.Model(
        [model.inputs], [model.get_layer(last_conv_layer_name).output, model.output]
    )
    
    with tf.GradientTape() as tape:
        last_conv_layer_output, preds = grad_model(img_array)
        score = preds[0][0]
        if label == "real":
            # Explain why it thinks it is Real (drive score towards 0 -> minimize score -> maximize -score or 1-score)
            loss = 1 - score 
        else:
            # Explain why it thinks it is Fake (drive score towards 1)
            loss = score
            
    grads = tape.gradient(loss, last_conv_layer_output)
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))
    last_conv_layer_output = last_conv_layer_output[0]
    heatmap = last_conv_layer_output @ pooled_grads[..., tf.newaxis]
    heatmap = tf.squeeze(heatmap)
    heatmap = tf.maximum(heatmap, 0) 
    
    # Normalize
    if tf.math.reduce_max(heatmap) == 0:
        heatmap = heatmap # All zeros
    else:
        heatmap = heatmap / tf.math.reduce_max(heatmap)
        
    heatmap_np = heatmap.numpy()
    
    # Resize heatmap to original image size (or 224x224 to match input)
    # We used 224x224 for input.
    heatmap_resized = cv2.resize(heatmap_np, (224, 224))
    
    # Create overlay
    # Convert heatmap to uint8 [0, 255]
    heatmap_uint8 = np.uint8(255 * heatmap_resized)
    
    # Colorize
    heatmap_color = cv2.applyColorMap(heatmap_uint8, cv2.COLORMAP_JET)
    
    # Convert original image (normalized -1 to 1) back to 0-255 for visualization
    # The input `img_array` is float32.
    original_img_norm = img_array[0] # (224, 224, 3)
    original_img_uint8 = np.uint8((original_img_norm * 127.5 + 127.5))
    original_img_uint8 = cv2.cvtColor(original_img_uint8, cv2.COLOR_RGB2BGR) # OpenCV uses BGR
    
    # Overlay: 0.4 * heatmap + 0.6 * original
    superimposed_img = cv2.addWeighted(original_img_uint8, 0.6, heatmap_color, 0.4, 0)
    
    # Convert to RGB for encoding
    superimposed_img_rgb = cv2.cvtColor(superimposed_img, cv2.COLOR_BGR2RGB)
    
    # Encode to Base64
    pil_img_overlay = Image.fromarray(superimposed_img_rgb)
    buff = io.BytesIO()
    pil_img_overlay.save(buff, format="PNG")
    heatmap_base64 = "data:image/png;base64," + base64.b64encode(buff.getvalue()).decode("utf-8")
    
    # --- Generate Natural Language Explanation ---
    
    # Analyze heatmap concentration
    # Divide into 3x3 grid
    h, w = heatmap_resized.shape
    h_step = h // 3
    w_step = w // 3
    
    grid_scores = []
    regions = ["Trên-Trái", "Trên-Giữa", "Trên-Phải", 
               "Giữa-Trái", "Trung tâm", "Giữa-Phải", 
               "Dưới-Trái", "Dưới-Giữa", "Dưới-Phải"]
               
    human_regions = {
        "Trên-Giữa": "vùng trán/tóc",
        "Trung tâm": "vùng mũi/trung tâm mặt",
        "Giữa-Trái": "vùng mắt/má trái",
        "Giữa-Phải": "vùng mắt/má phải",
        "Dưới-Giữa": "vùng miệng/cằm"
    }
    
    max_score = -1
    max_region_idx = 4 # default center
    
    for i in range(3):
        for j in range(3):
            y_start, y_end = i*h_step, (i+1)*h_step
            x_start, x_end = j*w_step, (j+1)*w_step
            score = np.sum(heatmap_resized[y_start:y_end, x_start:x_end])
            grid_scores.append(score)
            idx = i*3 + j
            if score > max_score:
                max_score = score
                max_region_idx = idx
                
    top_region_name = regions[max_region_idx]
    friendly_region_name = human_regions.get(top_region_name, "các vùng biên hoặc chi tiết nền")
    
    explanation_text = ""
    display_confidence = confidence if label == "deepfake" else 1.0 - confidence
    
    if label == "deepfake":
        if display_confidence > 0.85:
             explanation_text = (
                 f"Mô hình phát hiện dấu hiệu bất thường mạnh (độ tin cậy {display_confidence:.1%}). "
                 f"Sự chú ý tập trung nhiều vào {friendly_region_name}. "
                 "Đây thường là nơi xuất hiện các lỗi ghép nối (artifacts) hoặc bất đồng nhất về ánh sáng trong ảnh Deepfake. "
             )
        else:
             explanation_text = (
                 f"Mô hình nghi ngờ đây là ảnh giả với độ tin cậy trung bình ({display_confidence:.1%}). "
                 f"Khu vực {friendly_region_name} có một số đặc điểm không tự nhiên. "
                 "Tuy nhiên, kết quả chưa hoàn toàn chắc chắn do nhiễu hoặc chất lượng ảnh."
             )
    else:
        # Real
        if display_confidence > 0.85:
             explanation_text = (
                 f"Mô hình đánh giá đây là ảnh thật (độ tin cậy {display_confidence:.1%}). "
                 f"Các chi tiết tại {friendly_region_name} và cấu trúc khuôn mặt trông tự nhiên, liền mạch. "
             )
        else:
             explanation_text = (
                 f"Dự đoán nghiêng về ảnh thật ({display_confidence:.1%}), nhưng độ tin cậy không cao. "
                 "Có thể do điều kiện ánh sáng hoặc góc chụp lạ khiến mô hình phân vân. "
             )

    return {
        "label": label,
        "confidence": display_confidence,
        "explanation_text": explanation_text,
        "heatmap_base64": heatmap_base64,
        "metadata": {
            "top_region": top_region_name,
            "focus_area": friendly_region_name
        }
    }
