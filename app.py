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
        "count_opions": {}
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
                        inference = YOLOv11Inference(model_path, device='cuda')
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
