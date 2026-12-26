import streamlit as st
import sys
import time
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
        "count_opions": {},
        "search_params": {
            "search_mode": "Any of selected classes (OR)",
            "selected_classes": [],
            "thresholds": {}
        }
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

# Search functionality
if st.session_state.metadata:
    st.header("**🔍︎Search Engine**")

# {
#         "metadata": None,
#         "unique_classes": [],
#         "count_opions": {},
#         "search_params": {
#             "search_mode": "Any of selected classes (OR)",
#             "selected_classes": [],
#             "thresholds": {}
#         }

    with st.container():
        st.session_state.search_params["search_mode"] = st.radio(
            label="**Search mode:**",
            options=("Any of selected classes (OR)", "All selected classes (AND)"),
            horizontal=True)
        st.session_state.search_params["selected_classes"] = st.multiselect(
            label="**Classes to search for:**",
            options=st.session_state.unique_classes)

        if st.session_state.search_params["selected_classes"]:
            st.subheader("**Count Thresholds (optional)**")
            cols = st.columns(len(st.session_state.search_params["selected_classes"]))
            for i, cls in enumerate(st.session_state.search_params["selected_classes"]):
                with cols[i]:
                    st.session_state.search_params["thresholds"][cls] = st.selectbox(
                        label=f"Max count for {cls}:",
                        options=["None"] + st.session_state.count_options[cls],
                        )

        if st.button(label="Search images", type="primary"):
            
            search_params = st.session_state.search_params # apple & backpack
            for item in st.session_state.metadata:
               matches = False
               class_matches = {} 
               for cls in search_params["selected_classes"]:
                    class_detections = [d for d in item["detections"] if d["class"] == cls]
                    class_counts = len(class_detections) # 2 detections (apple & backpack)
                    class_matches[cls] = False # default to False
                    threshold = search_params["thresholds"].get(cls, "None")
                    
                    if threshold == "None":
                        class_matches[cls] = (class_counts >= 1) # assign all values to True
                    else:
                        class_matches[cls] = (class_counts >= 1 and class_counts <= int(threshold))




