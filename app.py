
import streamlit as st
import sys
import io
import json
import time
from PIL import Image, ImageDraw, ImageFont
import base64
from pathlib import Path
from src.inference import YOLOv11Inference
from src.utils import save_metadata, load_metadata, get_unique_classes_counts, save_metadata1
from src.get_paths import load_paths, load_extensions

# streamlit run app.py
# The above code runs the application in port: 8501 (default)
# To run custom server port,
# streamlit run app.py --server.port 8080

# Add project root to the system path
sys.path.append(str(Path(__file__).parent))

st.set_page_config(page_title="Image Search App",
                   layout="wide") # page width adapted to the users' application

def img_to_base64(img: Image.Image) -> str:
    # The input is expected to be PIL image and the ouput is base64 encoded string.

    # Create a temporary storage area in RAM instead of saving a physical file.
    buffered = io.BytesIO()
    img.save(buffered, format="PNG") # saves the image into the memory buffer in PNG format.
    return base64.b64encode(buffered.getvalue()).decode()
    # NOTE:
    # buffered.getvalue() -> retrieves all the binary data stored in the buffer.
    # base64.b64encode() -> converts binary data into Base64-encoded bytes.
    # .decode("utf-8") -> converts those bytes into a string,

# Create session state for Streamlit Web
def init_session_state():
    session_state = {
        "metadata": None,
        "unique_classes": [],
        "count_options": {},
        "search_results": [],
        "show_results": False,
        "uploaded_imgs": {},
        "search_params": {
            "search_mode": "Any of selected classes (OR)",
            "selected_classes": [],
            "thresholds": {}
        },
        "show_boxes": True,
        "grid_columns": 3,
        "highlight_matches": True
    }

    for key, val in session_state.items():
        if key not in st.session_state:
            st.session_state[key] = val

init_session_state()

st.title("Image Search App powered by Computer Vision") # add title

# Main options
main_options = st.radio(label="**Choose an option:**",
                       options=("Process new images", "Load existing metadata"),
                       horizontal=True)

img_file_types = load_extensions()
if main_options == "Process new images":
    # Create an expander window
    with st.expander(label="**Process New Images**", expanded=True):
        col1, col2 = st.columns(2) # create 2 columns first
        with col1:
            imgs_list = st.file_uploader("**Upload images:**", type=img_file_types, accept_multiple_files=True)
        with col2:
            model_path = st.text_input(label="**Model weights path:**", value="yolo11m.pt")

        if st.button("Start Inference"):
            if imgs_list:
                try:
                    with st.spinner("Running object detection..."):
                        # Store uploaded images in session state
                        st.session_state.uploaded_imgs = {
                            img.name: img.getvalue()
                            for img in imgs_list
                            }

                        inference = YOLOv11Inference(model_path)
                        metadata = inference.process_uploaded_imgs(imgs_list)
                        metadata_path = save_metadata1(metadata)
                        st.success(f"Processed {len(metadata)} images and saved metadata.")
                        # st.code(str(metadata_path)) # show directory that can be copied
                        st.session_state.metadata = metadata # session_state['metadata'] = metadata
                        # Store unique_classes and count_options in session_state elements
                        st.session_state.unique_classes, st.session_state.count_options = get_unique_classes_counts(metadata)

                except Exception as e:
                    st.error(f"Error during inference: {str(e)}.")

            else:
                st.warning(f"Please enter an image directory path.")

else:
    with st.expander(label="**Load Metadata and Show Results**", expanded=True):
        btn1 = st.button("Load Default Metadata")
        btn2 = st.button("Load Procesed Metadata")

        if btn1:
            metadata_path = load_paths()["default_metadata_path"]
            if metadata_path:
                try:
                    with st.spinner("Loading metadata..."):
                        metadata = load_metadata(metadata_path)
                        st.session_state.metadata = metadata # session_state['metadata'] = metadata
                        # Store unique_classes and count_options in session_state elements
                        st.session_state.unique_classes, st.session_state.count_options = get_unique_classes_counts(metadata)
                        st.success(f"Successfully, loaded metadata included {len(metadata)} images.")

                except Exception as e:
                    st.error(f"Error loading metadata: {str(e)}.")

        if btn2:
            metadata_path = load_paths()["processed_metadata_path"]
            if metadata_path:
                try:
                    with st.spinner("Loading metadata..."):
                        metadata = load_metadata(metadata_path)
                        st.session_state.metadata = metadata # session_state['metadata'] = metadata
                        # Store unique_classes and count_options in session_state elements
                        st.session_state.unique_classes, st.session_state.count_options = get_unique_classes_counts(metadata)
                        st.success(f"Successfully, loaded metadata included {len(metadata)} images.")

                except Exception as e:
                    st.error(f"Error loading metadata: {str(e)}.")
    

search_params = st.session_state.search_params

# Search functionality
if main_options == "Load existing metadata" and st.session_state.metadata:
    st.header("**🔍︎ Search Engine**")

    with st.container():
        search_params["search_mode"] = st.radio(label="**Search mode:**",
                                                options=("Any of selected classes (OR)", "All selected classes (AND)"),
                                                horizontal=True)

        search_params["selected_classes"] = st.multiselect(label="**Classes to search for:**",
                                                           options=st.session_state.unique_classes)

        if search_params["selected_classes"]:
            st.subheader("Count Thresholds (optional)")
            cols = st.columns(len(search_params["selected_classes"]))

            for i, cls in enumerate(search_params["selected_classes"]):
                with cols[i]:
                    search_params["thresholds"][cls] = st.selectbox(
                        label=f"Max count for {cls}:",
                        options=["None"] + st.session_state.count_options[cls]
                    )

        if st.button(label="Search images", type="primary"):

            if not search_params["selected_classes"]:
                st.warning("Please select at least one class.")

            else:
                results = []

                for item in st.session_state.metadata:
                    class_matches = {}

                    for cls in search_params["selected_classes"]:
                        # If the manual selected class is equal to the class in a metadata:
                        class_detections = [d for d in item["detections"] if d["class"] == cls]
                        class_counts = len(class_detections) # detected class counts
                        class_matches[cls] = False # default to False
                        threshold = search_params["thresholds"].get(cls, "None")

                        # Match the existance of classes in metadata and manual selection
                        if threshold == "None":
                            # Get all counts; assigning True, unless False
                            class_matches[cls] = (class_counts >= 1)
                        else:
                            # Get specific counts; assigning True, unless False
                            class_matches[cls] = (class_counts >= 1 and class_counts <= int(threshold))

                    if search_params["search_mode"] == "Any of selected classes (OR)":
                        # Work only one of them existed (True).
                        matches = any(class_matches.values())

                    # Any of selected classes (AND) mode
                    else:
                        # Work only all of them existed (True).
                        matches = all(class_matches.values())

                    if matches:
                        # If matches have value, append the current item
                        results.append(item)

                # Save search results
                st.session_state.search_results = results

                # Enable results display
                st.session_state.show_results = True


    # Display results
    # IMPORTANT: This section must remain outside the Search images button condition.

    # search_params = st.session_state.search_params

    if st.session_state.show_results:
        results = st.session_state.search_results
        if not results:
             st.info("No matching images found.")
        else:
            st.subheader(f"🖼️ Results: {len(results)} matching images")

            # Display control
            with st.expander(label="**Display Options**", expanded=True):
                cols = st.columns(3)

                # Check box for bounding boxes
                with cols[0]:
                    st.checkbox(
                        label="Show bounding boxes",
                        key="show_boxes",
                        value=st.session_state.show_boxes
                    )

                # Slider to adjust grid columns
                with cols[1]:
                    st.slider(
                        label="Grid columns",
                        min_value=1,
                        max_value=6,
                        key="grid_columns",
                        value=st.session_state.grid_columns
                    )

                # Check box for highlight matching classes
                with cols[2]:
                    st.checkbox(
                        label="Highlight matching classes only",
                        key="highlight_matches",
                        value=st.session_state.highlight_matches
                    )

            # Create the grid using streamlit columns
            grid_cols = st.columns(st.session_state.grid_columns)

            for i, result in enumerate(results):
                with grid_cols[i % len(grid_cols)]:
                    # try:
                    # Get image name from metadata
                    # img_name = result["image_name"]

                    # st.write("Metadata image name:", img_name)
                    # st.write("Uploaded image names:", list(st.session_state.uploaded_imgs.keys()))
                    if "image_path" in result:
                        img = Image.open(result["image_path"]).convert("RGB")
                        img_name = Path(result["image_path"]).name

                    else:
                        img_name = result["image_name"]
                        img = Image.open(
                            io.BytesIO(st.session_state.uploaded_imgs[img_name])
                        ).convert("RGB")

                    # img = Image.open(result["image_path"]).convert("RGB")
                    draw = ImageDraw.Draw(img)

                    # Configure for font
                    if st.session_state.show_boxes:
                        try:
                            font = ImageFont.truetype(font="arial.ttf", size=12)
                        except:
                            font = ImageFont.load_default()

                        # Draw bounding boxes and labels for each detection
                        for detect in result["detections"]:
                            cls, bbox = detect['class'], detect['bbox']

                            if cls in search_params["selected_classes"]:
                                color, thickness = "#504DF5", 3
                            elif not st.session_state.highlight_matches:
                                color, thickness = "#5E6161", 1
                            else:
                                continue

                            # NOTE:
                            # Draw puple bounding boxes for the selected classes.
                            # Draw grey bounding boxes for non-selected classes when
                            # highlight marching classes is disabled.

                            # Draw bounding box
                            draw.rectangle(xy=bbox, outline=color, width=thickness)

                            if cls in search_params["selected_classes"] or not st.session_state.highlight_matches:
                                label = f"{cls} (conf:{detect['confidence']:.2f})"
                                # Calculate text size for the label -> (left, top, right, bottom)
                                txt_bbox = draw.textbbox(xy=(0,0), text=label, font=font)
                                txt_width = txt_bbox[2] - txt_bbox[0] # x2 - x1
                                txt_height = txt_bbox[3] - txt_bbox[1] # y2 - y1

                                # Draw text background
                                draw.rectangle(xy=[bbox[0], # x1
                                                bbox[1], # y1
                                                bbox[0] + txt_width + 4, # x2
                                                bbox[1] + txt_height + 8], # y2
                                                fill=color)

                                # Draw text on the background
                                draw.text(xy=(bbox[0]+4, bbox[1]+2),
                                            text=label,
                                            fill='white',
                                            font=font)

                    # Display class counts for the selected classes
                    meta_items = [
                        f"{k}: {v}"
                        for k, v in result["class_counts"].items()
                        if k in search_params["selected_classes"]
                    ]

                    # Create display card (HTML elements)
                    st.markdown(f"""
                    <div class="image-card">
                        <div class="image-container">
                            <img src="data:image/png;base64,{img_to_base64(img)}">
                        </div>
                        <div class="meta-overlay">
                            <strong>{img_name}</strong>
                            {", ".join(meta_items) if meta_items else "No matches"}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                    # except Exception as e:
                    #     st.error(f"Error displaying {result['image_path']}: {str(e)}")

            with st.expander("Export Options"):
                st.download_button(
                    label="Download Results (JSON)",
                    data=json.dumps(results, indent=2), # json with 2 identation spaces
                    file_name="search_results.json",
                    mime="application/json" # Multipurpose Internet Mail Extensions.
                )

                            # <strong>{Path(result['image_path']).name}</strong><br>