import streamlit as st

# Basic element
st.title("Streamlit Intro ...")
st.write("This is where we will learn streamlit.")

# Get user input
name = st.text_input(label="What is your name?")
if name:
    st.write(f"Welcome, {name}! Ready to build something amazing?")

# Add interactive elements
age = st.slider(label="Your age:", min_value=0, max_value=100)
gender = st.radio(label="Gender", options=("Male","Female","Others"))
interest = st.selectbox(label="Interested in", options=("CV","ML","Both"))

# Initialize session state
if "all_profiles" not in st.session_state:
    st.session_state.all_profiles = []
    
# Create a new profile
new_profile = {"Name": name,
               "Age": age, 
               "Gender": gender, 
               "Interest": interest}

if st.button("Create a profile"):
    if name:
        st.session_state.all_profiles.append(new_profile)
        st.success("Profile created successfully!")
    else:
        st.warning("Please enter your name.")

# Show profiles
if st.button("Show all profiles"):
    for profile in st.session_state.all_profiles:            
        st.write(" | ".join(f"{k}: {v}" for k, v in profile.items()))

# NOTE: When we interact any components on the streamlit, it reruns 
# the whole webpage from top to bottom, while all the variables
# initialized again, because streamlit retails value of widgets,
# We can only see the previous values. 
# Instead of python native variables, "session_state" should be used.
# "session_state" is like a dictionary.

# streamlit run test/streamlit_basics.py
