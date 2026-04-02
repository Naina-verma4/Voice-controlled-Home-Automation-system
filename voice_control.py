"""
Voice control module for processing voice commands
"""
import speech_recognition as sr
import pyttsx3
import threading
from config import VOICE_COMMANDS, LANGUAGE, ENERGY_THRESHOLD, TIMEOUT, PHRASE_TIME_LIMIT

class VoiceController:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        try:
            self.microphone = sr.Microphone()
            self.mic_available = True
        except Exception as e:
            self.microphone = None
            self.mic_available = False
            print(f"Microphone not available: {e}")
        try:
            self.tts_engine = pyttsx3.init()
            self.tts_available = True
        except Exception as e:
            self.tts_engine = None
            self.tts_available = False
            print(f"TTS not available: {e}")
        self.setup_recognizer()
        if self.tts_available:
            self.setup_tts()
    
    def setup_recognizer(self):
        """Configure the speech recognizer"""
        self.recognizer.energy_threshold = ENERGY_THRESHOLD
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.dynamic_energy_adjustment_damping = 0.15
        self.recognizer.dynamic_energy_ratio = 1.5
        self.recognizer.pause_threshold = 0.8
        self.recognizer.operation_timeout = None
        self.recognizer.phrase_threshold = 0.3
        self.recognizer.non_speaking_duration = 0.8
    
    def setup_tts(self):
        """Configure text-to-speech engine"""
        if not self.tts_available or not self.tts_engine:
            return
        try:
            voices = self.tts_engine.getProperty('voices')
            if voices:
                # Try to set a female voice if available
                for voice in voices:
                    if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
                        self.tts_engine.setProperty('voice', voice.id)
                        break
            
            self.tts_engine.setProperty('rate', 150)  # Speed of speech
            self.tts_engine.setProperty('volume', 0.9)  # Volume level
        except Exception as e:
            print(f"TTS setup error: {e}")
    
    def listen(self, timeout=TIMEOUT, phrase_time_limit=PHRASE_TIME_LIMIT):
        """Listen for voice input and return transcribed text"""
        if not self.mic_available or not self.microphone:
            return "Error: Microphone not available"
        try:
            with self.microphone as source:
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            
            try:
                # Use Google's speech recognition
                text = self.recognizer.recognize_google(audio, language=LANGUAGE)
                return text.lower()
            except sr.UnknownValueError:
                return None
            except sr.RequestError as e:
                return f"Error: {e}"
        except sr.WaitTimeoutError:
            return None
        except Exception as e:
            return f"Error: {str(e)}"
    
    def speak(self, text):
        """Convert text to speech"""
        if not self.tts_available or not self.tts_engine:
            return
        try:
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
        except Exception as e:
            print(f"TTS Error: {e}")
    
    def speak_async(self, text):
        """Speak text asynchronously"""
        thread = threading.Thread(target=self.speak, args=(text,))
        thread.daemon = True
        thread.start()
    
    def parse_command(self, text, appliance_manager):
        """Parse voice command and execute appropriate action"""
        if not text:
            return None
        
        text_lower = text.lower()
        command_type = None
        appliance_name = None
        action = None
        
        # Check for command keywords
        for cmd_type, keywords in VOICE_COMMANDS.items():
            for keyword in keywords:
                if keyword in text_lower:
                    command_type = cmd_type
                    break
            if command_type:
                break
        
        # Extract appliance name/type
        appliances = appliance_manager.get_appliances()
        for app_id, app in appliances.items():
            app_name_lower = app["name"].lower()
            app_type_lower = app["type"].lower()
            if app_name_lower in text_lower or app_type_lower in text_lower:
                appliance_name = app["name"]
                break
        
        # Check for "all" keyword
        if any(word in text_lower for word in ["all", "everything", "all appliances"]):
            appliance_name = "all"
        
        # Determine action
        if command_type == "turn_on":
            action = "on"
        elif command_type == "turn_off":
            action = "off"
        elif command_type == "toggle":
            action = "toggle"
        elif command_type == "status":
            action = "status"
        
        return {
            "action": action,
            "appliance": appliance_name,
            "original_text": text
        }
    
    def execute_command(self, command, appliance_manager):
        """Execute the parsed command"""
        if not command or not command.get("action"):
            return False, "Could not understand the command"
        
        action = command["action"]
        appliance = command.get("appliance")
        
        if action == "status":
            if appliance == "all":
                status = appliance_manager.get_status()
                message = f"Total appliances: {status['total']}, On: {status['on_count']}, Off: {status['off_count']}"
            elif appliance:
                app_id, app = appliance_manager.get_appliance_by_name(appliance)
                if app_id:
                    state = "on" if app["state"] else "off"
                    message = f"{app['name']} is {state}"
                else:
                    message = f"Appliance {appliance} not found"
            else:
                status = appliance_manager.get_status()
                message = f"Total appliances: {status['total']}, On: {status['on_count']}, Off: {status['off_count']}"
            return True, message
        
        if not appliance:
            return False, "Please specify which appliance to control"
        
        if appliance == "all":
            if action == "on":
                success, message = appliance_manager.turn_on_all()
            elif action == "off":
                success, message = appliance_manager.turn_off_all()
            else:
                return False, "Toggle all not supported"
            return success, message
        
        # Control specific appliance
        app_id, app = appliance_manager.get_appliance_by_name(appliance)
        if not app_id:
            return False, f"Appliance {appliance} not found"
        
        if action == "on":
            success, message = appliance_manager.turn_on_appliance(app_id)
        elif action == "off":
            success, message = appliance_manager.turn_off_appliance(app_id)
        elif action == "toggle":
            success, message = appliance_manager.toggle_appliance(app_id)
        else:
            return False, "Unknown action"
        
        return success, message

