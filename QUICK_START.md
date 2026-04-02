# Quick Start Guide

## Running the Application

1. **Install dependencies** (if not already installed):
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application**:
   ```bash
   streamlit run app.py
   ```

3. **Access the application**:
   - Open your web browser
   - Navigate to `http://localhost:8501`

## Login

- **Default Credentials**:
  - Username: `admin`
  - Password: `admin123`

- **Or create a new account** using the Register tab

## Using Voice Commands

1. Click the **"Start Listening"** button
2. Wait for the "Listening... Speak now!" message
3. Speak your command clearly
4. Examples:
   - "Turn on light 1"
   - "Switch off fan 2"
   - "Turn on all appliances"
   - "What is the status of socket 3"

## Using Manual Control

1. Navigate to the **Manual Control** section
2. Click **Turn On** or **Turn Off** buttons for individual appliances
3. Use **Quick Actions** to control all appliances at once

## Troubleshooting

### Microphone Issues
- Ensure your microphone is connected
- Grant microphone permissions to your browser
- Check Windows privacy settings for microphone access

### Voice Recognition Issues
- Speak clearly and slowly
- Reduce background noise
- Ensure internet connection (uses Google Speech Recognition)

### Application Not Starting
- Make sure all dependencies are installed
- Check if port 8501 is available
- Try: `streamlit run app.py --server.port 8502`

## Features

✅ Voice-controlled appliance management
✅ Manual control interface
✅ Real-time status monitoring
✅ Energy usage tracking
✅ User authentication
✅ Multiple appliance types (Lights, Fans, Sockets)



