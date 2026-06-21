import streamlit as st

st.set_page_config(
    page_title="Vehicle Tracking System",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 AI-Based Vehicle Tracking and Counting System")

st.write("""
This project uses YOLOv8 and OpenCV to detect and count vehicles
from traffic surveillance videos.
""")

st.subheader("Project Features")

st.success("Vehicle Detection")
st.success("Vehicle Classification")
st.success("Vehicle Counting")
st.success("Traffic Monitoring")
st.success("YOLOv8 Object Detection")

st.subheader("Vehicle Classes Detected")

st.write("""
- Car
- Motorcycle
- Bus
- Truck
""")

st.info(
    "Run vehicle_tracker.py to start real-time vehicle detection."
)

st.markdown("---")

st.caption(
    "Developed by Preethi | AI-Based Vehicle Tracking and Counting System"
)