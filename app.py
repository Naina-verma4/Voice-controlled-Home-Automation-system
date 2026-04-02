"""
Main Streamlit application for Voice-Controlled Home Automation System
"""
import streamlit as st
import time
from auth import Authentication
from appliances import ApplianceManager
from voice_control import VoiceController
from config import APP_NAME, APPLIANCE_TYPES

# Page configuration
st.set_page_config(
    page_title=APP_NAME,
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Initialize session state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'username' not in st.session_state:
    st.session_state.username = None
if 'voice_controller' not in st.session_state:
    st.session_state.voice_controller = None
if 'appliance_manager' not in st.session_state:
    st.session_state.appliance_manager = None
if 'auth' not in st.session_state:
    st.session_state.auth = Authentication()
if 'last_command_result' not in st.session_state:
    st.session_state.last_command_result = None
if 'listening' not in st.session_state:
    st.session_state.listening = False

def login_page():
    """Display login page"""
    st.title("🏠 " + APP_NAME)
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.subheader("Login to Your Home Automation System")
        
        tab1, tab2 = st.tabs(["Login", "Register"])
        
        with tab1:
            with st.form("login_form"):
                username = st.text_input("Username", key="login_username")
                password = st.text_input("Password", type="password", key="login_password")
                login_button = st.form_submit_button("Login", use_container_width=True)
                
                if login_button:
                    if username and password:
                        success, message = st.session_state.auth.authenticate(username, password)
                        if success:
                            st.session_state.authenticated = True
                            st.session_state.username = username
                            st.session_state.appliance_manager = ApplianceManager()
                            st.session_state.voice_controller = VoiceController()
                            st.success("Login successful! Redirecting...")
                            time.sleep(1)
                            st.rerun()
                        else:
                            st.error(message)
                    else:
                        st.warning("Please enter both username and password")
        
        with tab2:
            with st.form("register_form"):
                new_username = st.text_input("Username", key="register_username")
                new_password = st.text_input("Password", type="password", key="register_password")
                confirm_password = st.text_input("Confirm Password", type="password", key="confirm_password")
                register_button = st.form_submit_button("Register", use_container_width=True)
                
                if register_button:
                    if new_username and new_password and confirm_password:
                        if new_password != confirm_password:
                            st.error("Passwords do not match")
                        elif st.session_state.auth.user_exists(new_username):
                            st.error("Username already exists")
                        else:
                            success, message = st.session_state.auth.create_user(new_username, new_password)
                            if success:
                                st.success("Registration successful! Please login.")
                            else:
                                st.error(message)
                    else:
                        st.warning("Please fill in all fields")
        
        st.info("💡 Default credentials: **admin** / **admin123**")

def main_app():
    """Display main application interface"""
    # Header
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        st.title("🏠 " + APP_NAME)
    with col2:
        st.metric("User", st.session_state.username)
    with col3:
        if st.button("Logout", use_container_width=True):
            st.session_state.authenticated = False
            st.session_state.username = None
            st.session_state.voice_controller = None
            st.session_state.appliance_manager = None
            st.rerun()
    
    st.markdown("---")
    
    # Voice Control Section
    st.header("🎤 Voice Control")
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.markdown("### Speak your command")
        mic_status = "✅ Available" if st.session_state.voice_controller.mic_available else "❌ Not Available"
        st.info(f"💡 Examples: 'Turn on light 1', 'Switch off fan 2', 'What is the status of all appliances' | Microphone: {mic_status}")
    
    with col2:
        mic_disabled = not st.session_state.voice_controller.mic_available
        if st.button("🎤 Start Listening", use_container_width=True, type="primary", disabled=mic_disabled):
            if not st.session_state.listening:
                st.session_state.listening = True
                with st.spinner("Listening... Speak now!"):
                    try:
                        command_text = st.session_state.voice_controller.listen()
                        if command_text:
                            st.session_state.last_command_result = f"🎤 Heard: {command_text}"
                            # Parse and execute command
                            command = st.session_state.voice_controller.parse_command(
                                command_text, 
                                st.session_state.appliance_manager
                            )
                            if command:
                                success, message = st.session_state.voice_controller.execute_command(
                                    command,
                                    st.session_state.appliance_manager
                                )
                                if success:
                                    st.session_state.last_command_result = f"✅ {message}"
                                    # Speak the result
                                    st.session_state.voice_controller.speak_async(message)
                                else:
                                    st.session_state.last_command_result = f"❌ {message}"
                            else:
                                st.session_state.last_command_result = "❌ Could not understand the command"
                        else:
                            st.session_state.last_command_result = "❌ No command detected"
                    except Exception as e:
                        st.session_state.last_command_result = f"❌ Error: {str(e)}"
                    finally:
                        st.session_state.listening = False
                        st.rerun()
    
    if st.session_state.last_command_result:
        st.info(st.session_state.last_command_result)
    
    st.markdown("---")
    
    # Manual Control Section
    st.header("🔄 Manual Control")
    
    # Get appliance status
    status = st.session_state.appliance_manager.get_status()
    
    # Display statistics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Appliances", status["total"])
    with col2:
        st.metric("On", status["on_count"], delta=f"{status['on_count']}/{status['total']}")
    with col3:
        st.metric("Off", status["off_count"])
    with col4:
        on_percentage = (status["on_count"] / status["total"] * 100) if status["total"] > 0 else 0
        st.metric("Energy Usage", f"{on_percentage:.1f}%")
    
    st.markdown("---")
    
    # Display appliances by type
    appliances = st.session_state.appliance_manager.get_appliances()
    
    for app_type, config in APPLIANCE_TYPES.items():
        st.subheader(f"{config['icon']} {config['name']}s")
        
        # Filter appliances by type
        type_appliances = [app for app in appliances.values() if app["type"] == app_type]
        
        cols = st.columns(min(len(type_appliances), 3))
        for idx, app in enumerate(type_appliances):
            with cols[idx % 3]:
                with st.container():
                    state_color = "🟢" if app["state"] else "🔴"
                    state_text = "ON" if app["state"] else "OFF"
                    
                    st.markdown(f"### {state_color} {app['name']}")
                    st.markdown(f"**Location:** {app['location']}")
                    st.markdown(f"**Status:** {state_text}")
                    
                    if app["state"]:
                        if st.button(f"Turn Off", key=f"off_{app['id']}", use_container_width=True):
                            success, message = st.session_state.appliance_manager.turn_off_appliance(app['id'])
                            if success:
                                st.success(message)
                                st.session_state.voice_controller.speak_async(message)
                                time.sleep(0.5)
                                st.rerun()
                    else:
                        if st.button(f"Turn On", key=f"on_{app['id']}", use_container_width=True):
                            success, message = st.session_state.appliance_manager.turn_on_appliance(app['id'])
                            if success:
                                st.success(message)
                                st.session_state.voice_controller.speak_async(message)
                                time.sleep(0.5)
                                st.rerun()
        
        st.markdown("---")
    
    # Quick Actions
    st.header("⚡ Quick Actions")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔛 Turn On All", use_container_width=True, type="primary"):
            success, message = st.session_state.appliance_manager.turn_on_all()
            st.success(message)
            st.session_state.voice_controller.speak_async(message)
            time.sleep(0.5)
            st.rerun()
    
    with col2:
        if st.button("🔌 Turn Off All", use_container_width=True, type="primary"):
            success, message = st.session_state.appliance_manager.turn_off_all()
            st.success(message)
            st.session_state.voice_controller.speak_async(message)
            time.sleep(0.5)
            st.rerun()
    
    with col3:
        if st.button("🔄 Refresh Status", use_container_width=True):
            st.rerun()

def main():
    """Main application entry point"""
    if not st.session_state.authenticated:
        login_page()
    else:
        main_app()

if __name__ == "__main__":
    main()

