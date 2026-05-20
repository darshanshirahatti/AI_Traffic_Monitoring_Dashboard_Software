import fiftyone as fo
import fiftyone.zoo as foz
import os
import shutil

print("[SYS INIT]: Connecting to Google Open Images V7 Dataset repository...")

# Define the precise vehicle types required for your project objectives
target_classes = ["Car", "Ambulance", "Motorcycle"]

# 1. Download the dataset via the FiftyOne ML Zoo wrapper
# We limit the max_samples to 20 images per class to keep download speeds fast.
dataset = foz.load_zoo_dataset(
    "open-images-v7",
    split="validation",             # Using validation split for fast, highly curated evaluation images
    classes=target_classes,
    max_samples=60,                 # Fetch 60 images total
    drop_existing=False,
    shuffle=True
)

# 2. Establish our project output folder tree
output_root = "lane_images"
os.makedirs(output_root, exist_ok=True)
for i in range(1, 5):
    os.makedirs(os.path.join(output_root, f"lane{i}"), exist_ok=True)

print("\n[ML PROCESSING]: Sorting downloaded frames into project lanes...")

# Track distribution indexes
lane_index = 1

# Iterate through the downloaded sample objects to export them as raw JPEGs
for sample in dataset.iter_samples():
    source_img_path = sample.filepath
    
    # Safely categorize images into our specific lanes for your dashboard loop
    # Lane 1: Cars, Lane 2: Motorcycles, Lane 3: Emergency Ambulances, Lane 4: Mixed Flow
    labels = sample.open_images_v7.detections.detections
    detected_classes = [label.label for label in labels]
    
    assigned_lane = 4  # Default mixed lane fallback
    if "Ambulance" in detected_classes:
        assigned_lane = 3
    elif "Motorcycle" in detected_classes:
        assigned_lane = 2
    elif "Car" in detected_classes:
        assigned_lane = 1
        
    destination_dir = os.path.join(output_root, f"lane{assigned_lane}")
    filename = os.path.basename(source_img_path)
    
    # Copy file to labeled segment folder
    shutil.copy(source_img_path, os.path.join(destination_dir, filename))

print(f"\n[SUCCESS]: Automated download finished. Labeled assets stored inside: ./{output_root}/")