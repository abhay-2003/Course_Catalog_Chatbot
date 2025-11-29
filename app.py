"""
Enhanced Course Catalog Chatbot - Streamlit App
Features:
1. More Course Details (outcomes, syllabus, assessment, textbooks)
2. Smart Recommendations (learning paths, next courses, no-prereq courses)
5. Comparison Feature (compare courses side-by-side)
"""

import streamlit as st
import os
from enhanced_chatbot import EnhancedChatbot

# Page configuration
st.set_page_config(
    page_title="Course Catalog Chatbot - SCDS & SAS",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196F3;
    }
    .bot-message {
        background-color: #f5f5f5;
        border-left: 4px solid #667eea;
    }
    .feature-box {
        background-color: #fff3e0;
        border: 1px solid #ff9800;
        border-radius: 5px;
        padding: 10px;
        margin-bottom: 0.5rem;
    }
    .info-box {
        background-color: #e8f5e9;
        border: 1px solid #4caf50;
        border-radius: 5px;
        padding: 10px;
        margin-bottom: 1rem;
    }
    .compare-box {
        background-color: #e3f2fd;
        border: 1px solid #2196F3;
        border-radius: 5px;
        padding: 10px;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🎓 Course Catalog Chatbot</h1>
    <p>SCDS & SAS Courses | AY 2025-26</p>
    <p style="font-size: 0.9em;">Course Details • Learning Paths • Course Comparison</p>
</div>
""", unsafe_allow_html=True)

# Sidebar with features
with st.sidebar:
    st.header("🎓 Course Catalog")
    
    st.markdown("---")
    
    # ============ SECTION 1: Browse Courses ============
    st.subheader("📚 Browse Courses")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("SCDS", key="scds_btn", use_container_width=True, help="Computer & Data Sciences"):
            st.session_state.sample_query = "List all SCDS courses"
    with col2:
        if st.button("SAS", key="sas_btn", use_container_width=True, help="Arts & Sciences"):
            st.session_state.sample_query = "List all SAS courses"
    
    st.caption("💡 Example questions:")
    browse_examples = [
        "List SCDS courses",
        "Show psychology courses",
        "Courses with no prerequisites"
    ]
    for ex in browse_examples:
        if st.button(f"→ {ex}", key=f"browse_{ex}", use_container_width=True):
            st.session_state.sample_query = ex
    
    st.markdown("---")
    
    # ============ SECTION 2: Course Details ============
    st.subheader("📋 Course Details")
    course_code = st.text_input("Enter course code:", placeholder="e.g., CS101, CDS301", key="course_code_input")
    if course_code:
        detail_col1, detail_col2 = st.columns(2)
        with detail_col1:
            if st.button("📖 Full Info", use_container_width=True):
                st.session_state.sample_query = f"Tell me about {course_code}"
        with detail_col2:
            if st.button("📝 Syllabus", use_container_width=True):
                st.session_state.sample_query = f"Syllabus of {course_code}"
        
        detail_col3, detail_col4 = st.columns(2)
        with detail_col3:
            if st.button("✅ Outcomes", use_container_width=True):
                st.session_state.sample_query = f"Outcomes of {course_code}"
        with detail_col4:
            if st.button("📊 Assessment", use_container_width=True):
                st.session_state.sample_query = f"Assessment for {course_code}"
    
    st.caption("💡 Example questions:")
    detail_examples = [
        "Tell me about Deep Learning",
        "Textbooks for CS101",
        "Prerequisites for CDS301"
    ]
    for ex in detail_examples:
        if st.button(f"→ {ex}", key=f"detail_{ex}", use_container_width=True):
            st.session_state.sample_query = ex
    
    st.markdown("---")
    
    # ============ SECTION 3: Compare Courses ============
    st.subheader("⚖️ Compare Courses")
    comp_col1, comp_col2 = st.columns(2)
    with comp_col1:
        course1 = st.text_input("Course 1:", placeholder="CS101", key="comp1")
    with comp_col2:
        course2 = st.text_input("Course 2:", placeholder="CDS301", key="comp2")
    if st.button("🔍 Compare", use_container_width=True):
        if course1 and course2:
            st.session_state.sample_query = f"Compare {course1} vs {course2}"
        else:
            st.warning("Enter both course codes!")
    
    st.markdown("---")
    
    # ============ SECTION 4: Learning Paths ============
    st.subheader("🎯 Learning Paths")
    path_options = {
        "Select a path...": None,
        "🤖 Machine Learning": "machine learning",
        "🔧 Data Engineering": "data engineering", 
        "🔒 Cybersecurity": "cybersecurity",
        "🧠 Psychology Research": "psychology",
        "📈 Economics Analytics": "economics"
    }
    selected_path = st.selectbox("Choose a learning path:", list(path_options.keys()), key="path_select")
    if path_options[selected_path]:
        if st.button("📍 Show Path", use_container_width=True):
            st.session_state.sample_query = f"Learning path for {path_options[selected_path]}"
    
    st.caption("💡 Example questions:")
    path_examples = [
        "What to take after CS101?",
        "Beginner courses",
        "Cross-school recommendations"
    ]
    for ex in path_examples:
        if st.button(f"→ {ex}", key=f"path_{ex}", use_container_width=True):
            st.session_state.sample_query = ex
    
    st.markdown("---")
    
    # ============ SECTION 5: Faculty Search ============
    st.subheader("👨‍🏫 Faculty Search")
    faculty_name = st.text_input("Enter faculty name:", placeholder="e.g., Ram Prasad", key="faculty_input")
    if faculty_name:
        if st.button("🔍 Find Courses", use_container_width=True):
            st.session_state.sample_query = f"What courses does {faculty_name} teach?"
    
    if st.button("📋 List All Faculty", use_container_width=True, key="list_faculty"):
        st.session_state.sample_query = "List all faculty"
    
    st.caption("💡 Example questions:")
    faculty_examples = [
        "Courses by Dr. Ram Prasad",
        "What does Dr. Mariya Celin teach?",
        "Who teaches Deep Learning?"
    ]
    for ex in faculty_examples:
        if st.button(f"→ {ex}", key=f"fac_{ex}", use_container_width=True):
            st.session_state.sample_query = ex
    
    st.markdown("---")
    
    # ============ SECTION 6: Quick Actions ============
    st.subheader("🚀 Quick Actions")
    quick_col1, quick_col2 = st.columns(2)
    with quick_col1:
        if st.button("🔄 Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
    with quick_col2:
        if st.button("❓ Help", use_container_width=True):
            st.session_state.sample_query = "help"
    
    if st.button("🔃 Rebuild Index", use_container_width=True):
        st.cache_resource.clear()
        for f in ["enhanced_chatbot_index.pkl", "advanced_chatbot_index.pkl", "chatbot_index.pkl"]:
            if os.path.exists(f):
                os.remove(f)
        st.rerun()


@st.cache_resource(show_spinner=True)
def load_chatbot():
    """Load the enhanced chatbot (cached)"""
    json_path = "course_data.json"
    
    # Check if JSON file exists, if not try to create it
    if not os.path.exists(json_path):
        st.warning("JSON data file not found. Extracting data from PDF...")
        
        # Try to find PDF and extract data
        pdf_files = [f for f in os.listdir('.') if f.endswith('.pdf')]
        if pdf_files:
            from enhanced_extractor import EnhancedCourseExtractor
            extractor = EnhancedCourseExtractor(pdf_files[0])
            extractor.save_to_json(json_path)
        else:
            st.error("No PDF file found to extract data from!")
            return None
    
    return EnhancedChatbot(json_path)


# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Load chatbot
with st.spinner("🚀 Loading chatbot... (First time may take a minute)"):
    chatbot = load_chatbot()

if chatbot is None:
    st.error("Failed to load chatbot. Please ensure course_data.json exists.")
    st.stop()

# Display statistics in main area
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("📚 SCDS Courses", len(chatbot.scds_courses))
with col2:
    st.metric("📚 SAS Courses", len(chatbot.sas_courses))
with col3:
    st.metric("👨‍🏫 Faculty", len(chatbot.faculty_database))
with col4:
    st.metric("🎯 Learning Paths", len(chatbot.learning_paths))

# Display info box
st.markdown("""
<div class="info-box">
    ✅ <strong>Ready!</strong> Ask about courses, compare courses, explore learning paths, or find courses by faculty!
</div>
""", unsafe_allow_html=True)

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle sample query from sidebar
if "sample_query" in st.session_state and st.session_state.sample_query:
    prompt = st.session_state.sample_query
    st.session_state.sample_query = None  # Clear it
    
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Get bot response
    response = chatbot.get_response(prompt)
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()

# Chat input
if prompt := st.chat_input("Ask about courses, faculty, prerequisites..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get bot response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = chatbot.get_response(prompt)
        st.markdown(response)
    
    # Add bot response to history
    st.session_state.messages.append({"role": "assistant", "content": response})

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #888;'>Enhanced Course Catalog Chatbot | SCDS & SAS | AY 2025-26<br/>Features: Course Details • Learning Paths • Course Comparison</p>",
    unsafe_allow_html=True
)
