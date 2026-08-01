# dashboard/streamlit_app.py
import os
import sqlite3
import pandas as pd
import streamlit as st
import plotly.express as px

# Set page configuration
st.set_page_config(
    page_title="Surveillance AI Analytics Dashboard",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom css for aesthetics
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    .stMetric {
        background-color: #1f2937;
        padding: 15px;
        border-radius: 8px;
        border: 1px solid #374151;
    }
</style>
""", unsafe_allow_html=True)

st.title("🎥 Intelligent Surveillance Analytics Dashboard")
st.markdown("Real-time monitoring metrics, detection analytics, and persistent object tracking.")

# Resolve database path dynamically
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE_PATH = os.path.join(BASE_DIR, "database", "tracking.db")

# Sidebar
st.sidebar.header("Navigation & Options")
st.sidebar.markdown("This dashboard displays analytics compiled by the Surveillance AI tracking system.")
if st.sidebar.button("🔄 Refresh Data"):
    st.rerun()

st.sidebar.info("💡 Run `python main.py` in the workspace root to log new data.")

# Check database existence
if not os.path.exists(DATABASE_PATH):
    st.warning("⚠️ Database not found yet!")
    st.info(f"Please run the tracking system first with: `python main.py` to create the database at:\n`{DATABASE_PATH}`")
else:
    try:
        # Connect to DB and fetch logs
        conn = sqlite3.connect(DATABASE_PATH)
        query = "SELECT * FROM tracking_logs ORDER BY id DESC"
        df = pd.read_sql_query(query, conn)
        conn.close()

        if df.empty:
            st.info("The database is currently empty. Run the tracker on a video or webcam feed to log objects!")
        else:
            # Parse timestamps
            df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')

            # Metrics Row
            total_detections = len(df)
            unique_objects = df['object_id'].nunique()
            most_active_class = df['object_class'].mode()[0] if not df['object_class'].empty else 'N/A'

            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Detections Logged", total_detections)
            with col2:
                st.metric("Total Unique Tracked", unique_objects)
            with col3:
                st.metric("Most Active Category", most_active_class.upper())

            st.markdown("---")

            # Visualizations Section
            col_left, col_right = st.columns(2)

            with col_left:
                st.subheader("📊 Object Class Distribution")
                # Group by unique objects to find the primary class of each object ID
                obj_unique = df.drop_duplicates(subset=['object_id'])
                class_counts = obj_unique['object_class'].value_counts().reset_index()
                class_counts.columns = ['Object Class', 'Count']

                fig_class = px.bar(
                    class_counts,
                    x='Object Class',
                    y='Count',
                    color='Object Class',
                    color_discrete_sequence=px.colors.qualitative.Pastel,
                    text_auto=True
                )
                fig_class.update_layout(showlegend=False, template="plotly_dark")
                st.plotly_chart(fig_class, use_container_width=True)

            with col_right:
                st.subheader("🍰 Object Category Share")
                fig_pie = px.pie(
                    class_counts,
                    names='Object Class',
                    values='Count',
                    color='Object Class',
                    color_discrete_sequence=px.colors.qualitative.Pastel,
                    hole=0.4
                )
                fig_pie.update_layout(template="plotly_dark")
                st.plotly_chart(fig_pie, use_container_width=True)

            st.markdown("---")

            # Activity Timeline
            st.subheader("📈 Detection Frequency Timeline")
            df_timeline = df.copy()
            df_timeline.set_index('timestamp', inplace=True)
            df_timeline_grouped = df_timeline.resample('10s').size().reset_index(name='Detections')

            fig_timeline = px.area(
                df_timeline_grouped,
                x='timestamp',
                y='Detections',
                labels={'timestamp': 'Time', 'Detections': 'Detections / 10s'},
                color_discrete_sequence=['#3B82F6']
            )
            fig_timeline.update_layout(template="plotly_dark")
            st.plotly_chart(fig_timeline, use_container_width=True)

            st.markdown("---")

            # Detailed Logs - Full width
            st.subheader("📝 Live Tracking Log (Last 100 entries)")
            df_display = df.copy()
            # Drop the is_intrusion column from display to keep it clean
            if 'is_intrusion' in df_display.columns:
                df_display = df_display.drop(columns=['is_intrusion'])
            df_display['timestamp'] = df_display['timestamp'].dt.strftime('%Y-%m-%d %H:%M:%S')
            st.dataframe(df_display.head(100), use_container_width=True)

    except Exception as e:
        st.error(f"Error reading database logs: {e}")