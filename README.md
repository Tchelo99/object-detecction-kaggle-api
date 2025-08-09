# YOLOv8 Object Detection - Kaggle GPU Training Pipeline

> **Launch GPU-accelerated YOLOv8 training jobs directly from your terminal using Kaggle's free GPU resources, with full version control and reproducibility.**

## 🎯 Project Overview

This project provides a streamlined workflow to:
- **Train YOLOv8 models** using Kaggle's free GPU (30+ hours/week)
- **Launch jobs from terminal** with a single command
- **Version control everything** - code, configurations, and results
- **Reproduce experiments** with consistent environments
- **Monitor training remotely** through Kaggle's web interface

## 🚀 Quick Start

### 1. Clone and Setup
```bash
git clone <your-repo-url>
cd object-detection-kaggle-api

# Copy example files and configure
cp kaggle.json.example kaggle.json
cp kernel-metadata.json.example kernel-metadata.json
cp dataset-metadata.json.example dataset/dataset-metadata.json

# Edit configuration files with your credentials and settings
```

### 2. One-Command Training Launch
```bash
# Upload dataset (first time only)
kaggle datasets create -p ./dataset --dir-mode zip

# Launch GPU training job
kaggle kernels push

# Monitor progress
kaggle kernels status oussamaaayad/object-detection-yolov8-train
```

### 3. Download Results
```bash
# Download trained model and logs
kaggle kernels output oussamaaayad/object-detection-yolov8-train -p ./results
```

## 💡 Key Benefits

### 🆓 **Free GPU Access**
- **30+ hours/week** of free GPU time (Tesla P100/T4)
- **No local GPU required** - train on any laptop
- **Automatic environment setup** - no dependency management

### 🖥️ **Terminal-Driven Workflow**
- **Single command deployment** - `kaggle kernels push`
- **Scriptable and automatable** - perfect for CI/CD
- **Remote monitoring** - check progress from anywhere

### 📊 **Version Control Everything**
- **Code versioning** - track training script changes
- **Configuration versioning** - reproduce exact experiments
- **Result tracking** - download and compare model versions

### 🔄 **Reproducible Science**
- **Consistent environments** - same dependencies every time
- **Deterministic training** - set random seeds
- **Experiment tracking** - version control + Kaggle logs

## 📁 Project Structure

```
object-detection-kaggle-api/
├── 🚀 CORE TRAINING FILES
│   ├── train.py                     # Main YOLOv8 training script
│   ├── kaggle.json                  # API credentials (gitignored)
│   └── kernel-metadata.json         # Kernel configuration (gitignored)
│
├── 📊 DATASET
│   ├── dataset/
│   │   ├── train/                   # Training images & labels
│   │   ├── valid/                   # Validation images & labels
│   │   ├── test/                    # Test images & labels
│   │   ├── data.yaml                # YOLOv8 dataset config
│   │   ├── dataset-metadata.json    # Dataset metadata (gitignored)
│   │   └── README.md                # Dataset documentation
│   │
├── 📝 CONFIGURATION TEMPLATES
│   ├── kaggle.json.example          # API credentials template
│   ├── kernel-metadata.json.example # Kernel config template
│   └── dataset-metadata.json.example# Dataset metadata template
│
├── 📋 DOCUMENTATION
│   ├── README.md                    # This file
│   ├── .gitignore                   # Privacy protection
│   └── docs/                        # Additional documentation
│
└── 📦 OUTPUTS (auto-created)
    └── results/                     # Downloaded training results
```

## ⚙️ Configuration

### 🔧 Training Parameters (train.py)
```python
# Model Configuration
model = YOLO("yolov8n.pt")  # n/s/m/l/x for speed vs accuracy

# Training Parameters
epochs = 50                 # Training duration
imgsz = 640                # Input image size
batch = 16                 # Batch size (adjust for GPU memory)
device = 0                 # GPU device (0 = first GPU)
```

### 🎯 Kernel Settings (kernel-metadata.json)
```json
{
  "enable_gpu": true,        # Essential for fast training
  "enable_internet": true,   # Download YOLOv8 weights
  "is_private": true,        # Keep experiments private
  "dataset_sources": [       # Link your dataset
    "yourusername/your-dataset-name"
  ]
}
```

## 🔄 Typical Workflow

### 🆕 Starting a New Experiment

```bash
# 1. Update training parameters
vim train.py

# 2. Version control your changes
git add train.py
git commit -m "Experiment: increase epochs to 100"
git push

# 3. Launch training job
kaggle kernels push
```

### 📊 Monitoring Training

```bash
# Check job status
kaggle kernels status yourusername/your-kernel-name

# View logs in real-time
kaggle kernels output yourusername/your-kernel-name --path /kaggle/working/models
```

### 💾 Retrieving Results

```bash
# Download all outputs
kaggle kernels output yourusername/your-kernel-name -p ./results/experiment-$(date +%Y%m%d)

# Download specific files
kaggle kernels output yourusername/your-kernel-name -f "models/custom_yolov8_model/weights/best.pt"
```

### 🔄 Iterating Experiments

```bash
# Update configuration
vim train.py  # Change batch_size = 32

# Version and deploy
git add . && git commit -m "Experiment: batch size 32"
kaggle kernels push

# Compare results
ls results/experiment-*/models/
```

## 🚀 Advanced Usage

### 🎛️ Experiment Management

Create different training configurations:
```bash
# Create experiment branches
git checkout -b experiment/yolov8s-large-batch
# Modify train.py for YOLOv8s with larger batch
vim train.py
git add . && git commit -m "YOLOv8s with batch_size=32"
kaggle kernels push
```

### 📈 Hyperparameter Sweeps

```bash
# Script to launch multiple experiments
for lr in 0.001 0.01 0.1; do
  sed -i "s/lr=.*/lr=$lr/" train.py
  git add . && git commit -m "Experiment: lr=$lr"
  kaggle kernels push
  sleep 300  # Wait 5 minutes between submissions
done
```

### 🤖 Automated Training Pipeline

```bash
#!/bin/bash
# launch_training.sh - Automated experiment launcher

experiment_name="$1"
echo "🚀 Launching experiment: $experiment_name"

# Update kernel metadata with experiment name
sed -i "s/\"title\": \".*\"/\"title\": \"$experiment_name\"/" kernel-metadata.json

# Deploy to Kaggle
kaggle kernels push

echo "✅ Experiment launched! Monitor at: https://kaggle.com/code/yourusername/your-kernel"
```

## 🛠️ Setup Instructions

### 1. 🔑 Kaggle API Setup
```bash
# Get API credentials from https://kaggle.com/account
# Download kaggle.json to ~/.kaggle/kaggle.json

# Or set environment variables
export KAGGLE_USERNAME=yourusername
export KAGGLE_KEY=your-api-key
```

### 2. 📊 Dataset Preparation
```bash
# Organize your dataset in YOLOv8 format
dataset/
├── train/images/    # Training images
├── train/labels/    # Training labels (.txt)
├── valid/images/    # Validation images
├── valid/labels/    # Validation labels
└── data.yaml        # Dataset configuration
```

### 3. 🚀 First Deployment
```bash
# Upload dataset (one-time)
kaggle datasets create -p ./dataset --dir-mode zip

# Configure kernel metadata
cp kernel-metadata.json.example kernel-metadata.json
# Edit: update dataset_sources with your dataset name

# Launch first training job
kaggle kernels push
```

## 📊 Monitoring & Results

### 🔍 Real-time Monitoring
- **Kaggle Web Interface**: Live logs and resource usage
- **Terminal Status**: `kaggle kernels status your-kernel`
- **Output Fetching**: `kaggle kernels output your-kernel`

### 📈 Training Metrics
YOLOv8 automatically generates:
- **Loss curves** (train/validation)
- **mAP metrics** (mean Average Precision)
- **Precision/Recall** curves
- **Confusion matrices**
- **Model weights** (best.pt, last.pt)

### 💾 Result Organization
```bash
results/
├── experiment-20250109-yolov8n/
│   ├── models/weights/best.pt
│   ├── runs/detect/train/
│   └── training_logs.txt
├── experiment-20250110-yolov8s/
└── experiment-20250111-large-batch/
```

## 🎯 Tips & Best Practices

### ⚡ **Optimization Tips**
- **Batch Size**: Start with 16, increase if GPU memory allows
- **Model Size**: YOLOv8n for speed, YOLOv8x for accuracy
- **Image Size**: 640 is standard, 1280 for high-precision needs
- **Mixed Precision**: Enabled by default in YOLOv8

### 🔄 **Workflow Best Practices**
- **Version everything**: Code, configs, and results
- **Meaningful commits**: `"Experiment: lr=0.01, batch=32"`
- **Branch experiments**: Use git branches for major changes
- **Document results**: Keep notes on what worked

### 💰 **Resource Management**
- **Monitor GPU usage**: Stay within 30h/week limit
- **Efficient training**: Use early stopping, smaller models for testing
- **Parallel experiments**: Queue multiple jobs strategically

## 🐛 Troubleshooting

### Common Issues

**🚫 Authentication Error**
```bash
# Solution: Check API credentials
kaggle competitions list  # Test auth
# Regenerate token at https://kaggle.com/account
```

**📊 Dataset Not Found**
```bash
# Solution: Verify dataset name
kaggle datasets list -m
# Update dataset_sources in kernel-metadata.json
```

**💾 GPU Out of Memory**
```bash
# Solution: Reduce batch size in train.py
batch = 8  # Instead of 16
```

**⏱️ Job Timeout**
```bash
# Solution: Enable GPU and reduce epochs for testing
"enable_gpu": true,
epochs = 10  # For quick testing
```

### Debug Commands
```bash
# Check kernel status
kaggle kernels status yourusername/kernel-name

# Download logs for debugging
kaggle kernels output yourusername/kernel-name -f "*.log"

# List your datasets
kaggle datasets list -m

# Check API authentication
kaggle competitions list
```

## 🤝 Contributing

1. Fork the repository
2. Create experiment branch: `git checkout -b experiment/your-feature`
3. Make changes and test locally
4. Commit: `git commit -m "Add feature: automated hyperparameter tuning"`
5. Push: `git push origin experiment/your-feature`
6. Create Pull Request

## 📄 License

This project is open source. Check your dataset license in `dataset/dataset-metadata.json`.

## 🔗 Useful Links

- **Kaggle Kernels**: https://kaggle.com/code
- **YOLOv8 Documentation**: https://docs.ultralytics.com
- **Kaggle API Docs**: https://github.com/Kaggle/kaggle-api
- **Free GPU Resources**: https://kaggle.com/discussions/product-feedback/369139

---

## 🎉 Ready to Train?

```bash
# 🚀 Launch your first GPU training job now!
git clone <your-repo>
cd object-detection-kaggle-api
cp kaggle.json.example kaggle.json  # Add your credentials
kaggle kernels push                  # Deploy and train!
```

**Happy Training! 🎯🚀**