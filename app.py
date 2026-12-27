import streamlit as st
import sys
import time
from PIL import Image, ImageDraw, ImageFont
import base64
from pathlib import Path
from src.inference import YOLOv11Inference
from src.utils import save_metadata, load_metadata, get_unique_classes_counts

# streamlit run app.py
# The above code runs the application in port: 8501 (default)
# To run custom server port,
# streamlit run app.py --server.port 8080

# Add project root to the system path
sys.path.append(str(Path(__file__).parent)) 

# Create session state for Streamlit Web
def init_session_state():
    session_state = {
        "metadata": None,
        "unique_classes": [],
        "count_options": {},
        "search_results": [],
        "show_results": False,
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

st.set_page_config(page_title="Image Search App", 
                   layout="wide") # page width adapted to the users' application
st.title("Image Search App powered by Computer Vision") # add title

# Main options
main_options = st.radio(label="**Choose an option:**", 
                       options=("Process new images", "Load existing metadata"),
                       horizontal=True)

if main_options == "Process new images":
    # Create an expander window
    with st.expander(label="**Process New Images**", expanded=True):
        col1, col2 = st.columns(2) # create 2 columns first
        with col1:
            imgs_path = st.text_input(label="**Image directory path:**", placeholder="path/to/images")
        with col2:
            model_path = st.text_input(label="**Model weights path:**", value="yolo11m.pt")

        if st.button("Start Inference"):
            if imgs_path:
                try:
                    with st.spinner("Running object detection..."):
                        inference = YOLOv11Inference(model_path)
                        metadata = inference.process_directory(imgs_path)
                        metadata_path = save_metadata(metadata, imgs_path)
                        st.success(f"Processed {len(metadata)} images. Metadata saved to:")
                        st.code(str(metadata_path)) # show directory that can be copied
                        st.session_state.metadata = metadata # session_state['metadata'] = metadata
                        # Store unique_classes and count_options in session_state elements
                        st.session_state.unique_classes, st.session_state.count_options =  get_unique_classes_counts(metadata)

                except Exception as e:
                    st.error(f"Error during inference: {str(e)}.")

            else:
                st.warning(f"Please enter an image directory path.")
else:
    with st.expander(label="**Load Existing Metadata**", expanded=True):
        metadata_path = st.text_input(label="**Metadata file path:**", placeholder="path/to/metada.json")
        if st.button("Load Metadata"):
            if metadata_path:
                try:
                    with st.spinner("Loading metadata..."):
                        metadata = load_metadata(metadata_path)
                        st.session_state.metadata = metadata # session_state['metadata'] = metadata
                        # Store unique_classes and count_options in session_state elements
                        st.session_state.unique_classes, st.session_state.count_options =  get_unique_classes_counts(metadata)
                        st.success(f"Successfully, loaded metadata included {len(metadata)} images.")

                except Exception as e:
                    st.error(f"Error loading metadata: {str(e)}.")

            else:
                st.warning(f"Please enter a metadata file path.")

search_params = st.session_state.search_params
# Search functionality
if st.session_state.metadata:
    st.header("**🔍︎ Search Engine**")

    with st.container():
        search_params["search_mode"] = st.radio(label="**Search mode:**",
                                                options=("Any of selected classes (OR)", "All selected classes (AND)"),
                                                horizontal=True)
        search_params["selected_classes"] = st.multiselect(label="**Classes to search for:**",
                                                           options=st.session_state.unique_classes)
        # Not allow results to be displayed
        st.session_state.show_results = False

        if search_params["selected_classes"]:
            st.subheader("Count Thresholds (optional)")
            cols = st.columns(len(search_params["selected_classes"]))
            for i, cls in enumerate(search_params["selected_classes"]):
                with cols[i]:
                    search_params["thresholds"][cls] = st.selectbox(
                        label=f"Max count for {cls}:",
                        options=["None"] + st.session_state.count_options[cls])

        if st.button(label="Search images", type="primary"):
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

            st.session_state.search_results = results

            # Allow results to be displayed
            st.session_state.show_results = True


    # st.write(st.session_state.search_results)

            # Display results
            if st.session_state.show_results and st.session_state.search_results:
                results = st.session_state.search_results
                
                st.subheader(f"🖼️ Results: {len(results)} matching images")
                
                # Display control
                with st.expander(label="**Display Options**", expanded=True):
                    cols = st.columns(3)

                    # Check box for bounding boxes
                    with cols[0]:
                        st.session_state_show_boxes = st.checkbox(
                            label="Show bounding boxes", 
                            value=st.session_state.show_boxes
                            )

                    # Slider to adjust grid columns
                    with cols[1]:
                        st.session_state.grid_columns = st.slider(
                            label="Grid columns", 
                            min_value=1,
                            max_value=6,
                            value=st.session_state.grid_columns
                            )
                        
                    # Check box for highlight matching classes
                    with cols[2]:
                        st.session_state.highlight_matches = st.checkbox(
                            label="Highlight matching classes", 
                            value=st.session_state.highlight_matches
                            )

                # Create the grid using streamlit columns
                grid_cols = st.columns(st.session_state.grid_columns)
                col_index = 0

                for i, result in enumerate(results):
                    with grid_cols[i % len(grid_cols)]:
                        try:
                            img = Image.open(result["image_path"])
                            draw = ImageDraw.Draw(img)

                            # Configure for font
                            if st.session_state.show_boxes:
                                try:
                                    font = ImageFont.truetype(font="arial.ttf", size=12)
                                except:
                                    font = ImageFont.load_default()

                            # 
                            for detect in result["detections"]:
                                cls, bbox = detect['class'], detect['bbox']

                                if cls in search_params["selected_classes"]:
                                    color, thickness = "#504DF5", 3
                                elif not st.session_state.highlight_matches:
                                    color, thickness = "#5E6161", 1
                                else:
                                    continue

                                # Draw bounding box
                                draw.rectangle(xy=bbox, outline=color, width=thickness)

                                if cls in search_params["selected_classes"] or not st.session_state.highlight_matches:
                                    label = f"{cls} (conf:{detect['confidence']:.2f})"
                                    txt_bbox = draw.textbbox(xy=(0,0), text=label, font=font)
                                    txt_width = txt_bbox[2] - txt_bbox[0] # x2 - x1
                                    txt_height = txt_bbox[3] - txt_bbox[1] # y2 - y1

                                    # Draw text background
                                    draw.rectangle(xy=[bbox[0],
                                                    bbox[1],
                                                    bbox[0] + txt_width + 4, 
                                                    bbox[1] + txt_height + 8], 
                                                    fill=color)

                                    # Draw text on the background
                                    draw.text(xy = (bbox[0]+4, bbox[1]+2),
                                            text=label,
                                            fill='white',
                                            font=font)

                            # Display image
                            st.image(image=img,
                                caption=Path(result["image_path"]).name,
                                use_container_width=True)


                        except Exception as e:
                            st.error(f"Error displaying {result['image_path']}: {str(e)}")


            


