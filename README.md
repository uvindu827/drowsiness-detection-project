# 🚗 Driver Drowsiness Detection System

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org)
[![YOLO](https://img.shields.io/badge/Model-YOLO-00FFFF?style=flat)](https://ultralytics.com)
[![PyTorch](https://img.shields.io/badge/Framework-PyTorch-EE4C2C?style=flat&logo=pytorch)](https://pytorch.org)

An AI-powered real-time monitoring system designed to enhance road safety by detecting driver fatigue. Using a custom-trained **YOLO** model, the system analyzes facial states to identify signs of drowsiness, yawning, and alertness.

## 🌟 Key Features
* **Real-Time Inference:** Optimized for high-speed detection (approx. 2.8ms inference per frame).
* **Three-Class Detection:** Accurately classifies **Awake**, **Drowsy** (closed eyes), and **Yawning**.
* **High Precision:** Achieved a **93.7% mAP50** score on validation datasets.
* **Webcam Integration:** Ready-to-use script for live testing via local camera.

## 📊 Model Performance
The model was trained for 50 epochs on a dataset of 5,000+ images.

| Class | Precision | Recall | mAP50 | mAP50-95 |
| :--- | :--- | :--- | :--- | :--- |
| **All Classes** | **0.876** | **0.874** | **0.937** | **0.754** |
| Awake | 0.844 | 0.902 | 0.937 | 0.827 |
| Drowsy | 0.927 | 0.744 | 0.904 | 0.690 |
| Yawning | 0.857 | 0.977 | 0.971 | 0.744 |

## 🛠️ Tech Stack
* **Architecture:** Ultralytics YOLO (Task: Detection)
* **Training:** Google Colab (Tesla T4 GPU)
* **Dataset:** Roboflow (19 Versions of refinement)
* **Libraries:** `ultralytics`, `opencv-python`, `torch`

## 🚀 Getting Started

### 1. Installation
Clone the repository and install the required dependencies:
```bash
git clone [https://github.com/your-username/drowsiness-detection.git](https://github.com/your-username/drowsiness-detection.git)
cd drowsiness-detection
pip install -r requirements.txt
