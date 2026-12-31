# End-to-End Image Search using YOLO

This project is an end-to-end Computer Vision application that uses **YOLO (You Only Look Once)** for object detection and provides an interactive image-search experience through a **Streamlit web application**. Users can upload multiple images or load an existing metadata file, detect objects, and search for images based on detected object classes and object-count conditions.

The application demonstrates a practical computer vision workflow, including image input, object detection, detection metadata generation, metadata storage, class-based image retrieval, bounding-box visualization, and JSON export.

🔗 [Live WebApp](https://e2e-img-search-yolo-created-by-hal.streamlit.app/)  
🔗 [GitHub Repository](https://github.com/htetaunglynn94/E2E-Image-Search-YOLO/)  
🔗 [Sample Images Dataset – Kaggle](https://www.kaggle.com/datasets/kkhandekar/object-detection-sample-images?resource=download)

---

## Project Summary

The application uses a pretrained YOLO model to identify objects in images. For each detected object, the inference pipeline records its class name, confidence score, and bounding-box coordinates. It also calculates the number of detected instances for each class and stores the resulting information as structured metadata.

The generated metadata powers an image-search engine. Instead of manually browsing a large collection of images, users can select one or more object classes and retrieve images that contain those objects.

The application provides two main workflows:

- **Process New Images:** Upload multiple images, run YOLO object detection, and generate metadata for the uploaded images.
- **Load Existing Metadata:** Load the bundled default metadata or previously generated processed metadata to perform image searches without running inference again.

### Key Features

- **Object Detection:** Detect multiple objects in uploaded images using a pretrained YOLO model.
- **Detection Metadata:** Store detected class names, confidence scores, bounding-box coordinates, object counts, and image information.
- **Multi-Class Image Search:** Search images using one or more selected object classes.
- **OR Search:** Retrieve images containing at least one of the selected object classes.
- **AND Search:** Retrieve images containing all selected object classes.
- **Count Thresholds:** Apply maximum object-count conditions to refine search results for each selected class.
- **Bounding-Box Visualization:** Display detected objects with bounding boxes and confidence labels.
- **Search Result Highlighting:** Highlight selected classes while optionally displaying other detected classes.
- **Adjustable Image Grid:** Customize the number of image columns in the search results.
- **Metadata Export:** Download the filtered search results as a JSON file.

---

## Project Workflow

The application follows the workflow below:

1. **Image Input:** Upload multiple images or choose an existing metadata source.
2. **Object Detection:** Pass uploaded images through the pretrained YOLO model.
3. **Metadata Generation:** Extract object classes, confidence scores, bounding boxes, and class counts.
4. **Metadata Storage:** Save generated detection metadata in JSON format.
5. **Class Selection:** Select one or multiple object classes in the search interface.
6. **Search Filtering:** Apply OR/AND search logic and optional object-count thresholds.
7. **Result Visualization:** Display matching images with bounding boxes and class-count information.
8. **Export Results:** Download the search results as a JSON file.

### System Architecture

![Image Search YOLO Architecture](architecture/Image-Search-YOLO-architecture.jpg)

### Application UI Flow

**1. Process New Images**

![Process New Images UI Flow](architecture/UI%20Flow%201.jpg)

**2. Load Existing Metadata**

![Load Existing Metadata UI Flow](architecture/UI%20Flow%202.jpg)

**3. Search and Display Results**

![Search and Display Results UI Flow](architecture/UI%20Flow%203.jpg)

---

## Tools & Technologies

| Category | Tools / Libraries |
|---|---|
| Programming Language | Python |
| Object Detection | Ultralytics YOLO |
| Deep Learning Framework | PyTorch |
| Computer Vision | OpenCV |
| Image Processing | Pillow (PIL) |
| Web Application | Streamlit |
| Data Processing | NumPy, Pandas |
| Configuration Management | PyYAML |
| Metadata Storage | JSON |
| Deployment | Streamlit Community Cloud |
| Version Control | Git & GitHub |

---

## Project Structure

```text
E2E-Image-Search-YOLO/
│
├── app.py
├── app1.py
├── requirements.txt
├── README.md
├── yolo11m.pt
├── compatability_check.py
├── filter_test.py
├── func_test.py
├── instruction.txt
├── metadata.json
│
├── architecture/
│   ├── Image-Search-YOLO-architecture.jpg
│   ├── UI Flow 1.jpg
│   ├── UI Flow 2.jpg
│   └── UI Flow 3.jpg
│
├── configs/
│   └── default.yaml
│
├── data/
│   ├── default/
│   │   ├── raw/
│   │   │   └── coco-val-2017-500/
│   │   └── metadata/
│   │       └── metadata.json
│   └── processed/
│       └── metadata.json
│
├── src/
│   ├── config.py
│   ├── get_paths.py
│   ├── inference.py
│   └── utils.py
│
└── test/
    └── streamlit_basics.py
```

**Main components:**

- `app.py`: Streamlit frontend, session-state management, image upload, search controls, result visualization, and JSON download.
- `src/inference.py`: YOLO model initialization and object-detection processing for image files and uploaded images.
- `src/utils.py`: Metadata loading, metadata saving, and extraction of unique object classes and count options.
- `src/config.py`: Loads and saves YAML configuration.
- `src/get_paths.py`: Retrieves image paths, metadata paths, and supported image extensions from the configuration.
- `configs/default.yaml`: Stores model confidence threshold, image extensions, and default data paths.
- `data/default/raw/`: Contains the bundled sample image collection.
- `data/default/metadata/`: Contains the default detection metadata.
- `data/processed/`: Stores metadata generated by the image-processing workflow.
- `architecture/`: Contains the system architecture and application UI-flow diagrams.

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/htetaunglynn94/E2E-Image-Search-YOLO.git
cd E2E-Image-Search-YOLO
```

### 2. Create a Python Virtual Environment

This project uses Python 3.11 in the development environment.

**Ubuntu / Linux:**

```bash
python3.11 -m venv yolo_venv
source yolo_venv/bin/activate
```

**Windows:**

```bash
py -3.11 -m venv yolo_venv
yolo_venv\Scripts\activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The project requirements include Ultralytics, Streamlit, PyTorch, Torchvision, OpenCV (headless), Pillow, NumPy, Pandas, and PyYAML.

> **Note:** PyTorch and Torchvision installation can depend on the operating system and hardware. For GPU-enabled local inference, install a compatible PyTorch build by following the [official PyTorch installation guide](https://pytorch.org/get-started/locally/). The hosted Streamlit application should use dependencies compatible with its CPU environment rather than a local ROCm-specific build.

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## How to Use the Application

### 1. Process New Images

1. Select **Process new images**.
2. Upload one or multiple supported image files.
3. Provide the YOLO model weights path. The repository includes `yolo11m.pt`.
4. Click **Start Inference**.
5. The application runs object detection and generates metadata for the uploaded images.

### 2. Load Existing Metadata

1. Select **Load existing metadata**.
2. Choose **Load Default Metadata** to use the bundled sample-image metadata, or **Load Processed Metadata** to load the metadata file generated by the application.
3. Once the metadata is loaded, the Search Engine becomes available.

### 3. Search for Images

1. Select one or more object classes.
2. Choose a search mode:
   - **Any of selected classes (OR):** An image is returned when at least one selected class is detected.
   - **All selected classes (AND):** An image is returned only when every selected class is detected.
3. Optionally, set the maximum count threshold for each selected class.
4. Click **Search images** to retrieve matching images.

### 4. Customize Result Visualization

- Enable or disable bounding boxes.
- Adjust the number of columns in the image grid.
- Choose whether to highlight only the selected classes or display all detected classes.
- Review the detected class counts displayed on each image card.

### 5. Export Search Results

Open **Export Options** and click **Download Results (JSON)** to download the filtered metadata.

---

## Dataset

The sample images used for demonstrating object detection were obtained from Kaggle:

🔗 [Object Detection Sample Images – Kaggle](https://www.kaggle.com/datasets/kkhandekar/object-detection-sample-images?resource=download)

The repository also includes a default sample-image collection under `data/default/raw/coco-val-2017-500/`, together with its corresponding detection metadata under `data/default/metadata/`.

**Dataset attribution:** Sample images are sourced from the Kaggle dataset linked above. Please refer to the dataset page for its original description, license, and usage conditions.

---

## Metadata Format

The inference pipeline generates structured JSON metadata for each image.

For uploaded images, the metadata includes:

| Field | Description |
|---|---|
| `image_name` | Original uploaded image filename |
| `detections` | List of detected objects |
| `total_objects` | Total number of detected objects in the image |
| `unique_classes` | Object classes detected in the image |
| `class_counts` | Number of detections for each object class |

Each item in `detections` contains:

| Field | Description |
|---|---|
| `class` | Detected object class name |
| `confidence` | Model confidence score |
| `bbox` | Bounding-box coordinates in `[x1, y1, x2, y2]` format |
| `count` | Total number of detections belonging to that class in the image |

For images processed from a directory, the metadata uses `image_path` to identify the source image instead of `image_name`.

---

## Deployment

The application is deployed using **Streamlit Community Cloud**.

🔗 [Open the Live Application](https://e2e-img-search-yolo-created-by-hal.streamlit.app/)

The deployment installs dependencies from `requirements.txt` and runs the Streamlit entry point, `app.py`.

> **Storage note:** Uploaded image bytes are kept in Streamlit session state for displaying results during the active session. The application also writes generated metadata to `data/processed/metadata.json`. A local file write on Streamlit Community Cloud should not be treated as durable storage across restarts or redeployments. For persistent hosted image and metadata storage, an external storage service or database would be needed.

---

## Skills Demonstrated

- Computer Vision
- Object Detection using YOLO
- Pretrained Deep Learning Models
- PyTorch and Ultralytics
- Image Preprocessing and Handling
- Bounding-Box Coordinate Processing
- Detection Metadata Engineering
- Python Object-Oriented Programming
- Streamlit Application Development
- Session-State Management
- Search and Filtering Logic (OR / AND)
- JSON Data Serialization
- Application Deployment
- Git & GitHub

---

## Contact

If you have feedback, collaboration opportunities, or professional connections, feel free to reach out.

### 🔗 LinkedIn
[www.linkedin.com/in/htetaglynn](https://www.linkedin.com/in/htetaglynn)

### 🔗 GitHub
[https://github.com/htetaunglynn94](https://github.com/htetaunglynn94)
