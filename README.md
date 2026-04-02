# 🏠 Voice-Controlled Home Automation System

A comprehensive Python-based home automation system that allows users to control electrical appliances (lights, fans, and sockets) through voice commands and a modern web interface built with Streamlit.

## Features

- 🎤 **Voice Control**: Control appliances using natural voice commands
- 🖥️ **Web Interface**: Beautiful and intuitive Streamlit-based GUI
- 🔐 **User Authentication**: Secure login and registration system
- 💡 **Multiple Appliances**: Support for lights, fans, and sockets
- 📊 **Status Monitoring**: Real-time appliance status and energy usage tracking
- 🔊 **Voice Feedback**: Text-to-speech confirmation for voice commands
- ⚡ **Quick Actions**: Turn on/off all appliances with a single click

## Prerequisites

- Python 3.7 or higher
- Microphone (for voice commands)
- Internet connection (for speech recognition)

## Installation

1. **Clone or download this repository**

2. **Install required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Note for Windows users**:
   - If you encounter issues with `pyaudio`, you may need to install it using:
     ```bash
     pip install pipwin
     pipwin install pyaudio
     ```
   - Or download the appropriate wheel file from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)

## Usage

1. **Run the application**:
   ```bash
   streamlit run app.py
   ```

2. **Access the application**:
   - Open your web browser and navigate to `http://localhost:8501`

3. **Login**:
   - Default credentials: `admin` / `admin123`
   - Or register a new account using the "Register" tab

4. **Use Voice Commands**:
   - Click the "Start Listening" button
   - Speak commands like:
     - "Turn on light 1"
     - "Switch off fan 2"
     - "Turn on all appliances"
     - "What is the status of all appliances"

5. **Manual Control**:
   - Use the manual control buttons to toggle individual appliances
   - View real-time status and energy usage

## Voice Command Examples

- `Turn on light 1`
- `Switch off fan 2`
- `Turn on socket 3`
- `Toggle light 1`
- `Turn on all appliances`
- `Turn off all appliances`
- `What is the status of light 1`
- `Check status of all appliances`

## Project Structure

```
voice-automation/
├── app.py              # Main Streamlit application
├── auth.py             # Authentication module
├── appliances.py       # Appliance control module
├── voice_control.py    # Voice recognition and processing
├── config.py           # Configuration settings
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
└── data/              # Data directory (created automatically)
    ├── users.json     # User accounts
    └── appliances.json # Appliance states
```

## Technologies Used

- **Streamlit**: Web interface framework
- **SpeechRecognition**: Voice command recognition
- **PyAudio**: Audio input/output
- **pyttsx3**: Text-to-speech engine
- **bcrypt**: Password hashing
- **JSON**: Data storage

## Security Features

- Password hashing using bcrypt
- Secure user authentication
- Session management

## Energy Efficiency

The system tracks appliance states and provides energy usage metrics to help users monitor and optimize their energy consumption.

## Future Enhancements

- Integration with IoT devices
- Scheduling and automation
- Energy consumption analytics
- Mobile app support
- Multi-language support
- Smart home device integration (Alexa, Google Home)

## Troubleshooting

### Microphone Issues
- Ensure your microphone is connected and working
- Check microphone permissions in your system settings
- Try adjusting the energy threshold in `config.py`

### Audio Issues
- Install audio drivers if text-to-speech doesn't work
- Check system audio settings

### Import Errors
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- For PyAudio issues on Windows, use pipwin as mentioned above

## License

This project is open source and available for educational purposes.

## Author

Voice-Controlled Home Automation System
Version 1.0.0



