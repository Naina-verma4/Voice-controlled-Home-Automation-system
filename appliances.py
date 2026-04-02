"""
Appliance control module for managing home appliances
"""
import json
import os
from datetime import datetime
from config import APPLIANCES_FILE, APPLIANCE_TYPES

class ApplianceManager:
    def __init__(self):
        self.appliances_file = APPLIANCES_FILE
        self.load_appliances()
    
    def load_appliances(self):
        """Load appliances from JSON file"""
        if os.path.exists(self.appliances_file):
            try:
                with open(self.appliances_file, 'r') as f:
                    self.appliances = json.load(f)
            except:
                self.appliances = self._initialize_appliances()
        else:
            self.appliances = self._initialize_appliances()
        self.save_appliances()
    
    def _initialize_appliances(self):
        """Initialize default appliances"""
        appliances = {}
        for app_type, config in APPLIANCE_TYPES.items():
            for i in range(1, 4):  # Create 3 of each type
                app_id = f"{app_type}_{i}"
                appliances[app_id] = {
                    "id": app_id,
                    "name": f"{config['name']} {i}",
                    "type": app_type,
                    "icon": config['icon'],
                    "state": config['default_state'],
                    "power_consumption": 0,  # in watts
                    "last_updated": datetime.now().isoformat(),
                    "location": f"Room {i}"
                }
        return appliances
    
    def save_appliances(self):
        """Save appliances to JSON file"""
        with open(self.appliances_file, 'w') as f:
            json.dump(self.appliances, f, indent=4)
    
    def get_appliances(self):
        """Get all appliances"""
        return self.appliances
    
    def get_appliance(self, app_id):
        """Get a specific appliance"""
        return self.appliances.get(app_id)
    
    def toggle_appliance(self, app_id):
        """Toggle appliance state"""
        if app_id not in self.appliances:
            return False, f"Appliance {app_id} not found"
        
        self.appliances[app_id]["state"] = not self.appliances[app_id]["state"]
        self.appliances[app_id]["last_updated"] = datetime.now().isoformat()
        self.save_appliances()
        
        state = "on" if self.appliances[app_id]["state"] else "off"
        return True, f"{self.appliances[app_id]['name']} turned {state}"
    
    def turn_on_appliance(self, app_id):
        """Turn on an appliance"""
        if app_id not in self.appliances:
            return False, f"Appliance {app_id} not found"
        
        self.appliances[app_id]["state"] = True
        self.appliances[app_id]["last_updated"] = datetime.now().isoformat()
        self.save_appliances()
        return True, f"{self.appliances[app_id]['name']} turned on"
    
    def turn_off_appliance(self, app_id):
        """Turn off an appliance"""
        if app_id not in self.appliances:
            return False, f"Appliance {app_id} not found"
        
        self.appliances[app_id]["state"] = False
        self.appliances[app_id]["last_updated"] = datetime.now().isoformat()
        self.save_appliances()
        return True, f"{self.appliances[app_id]['name']} turned off"
    
    def get_appliance_by_name(self, name):
        """Get appliance by name (case-insensitive partial match)"""
        name_lower = name.lower()
        for app_id, app in self.appliances.items():
            if name_lower in app["name"].lower() or name_lower in app["type"].lower():
                return app_id, app
        return None, None
    
    def turn_on_all(self):
        """Turn on all appliances"""
        count = 0
        for app_id in self.appliances:
            if not self.appliances[app_id]["state"]:
                self.appliances[app_id]["state"] = True
                self.appliances[app_id]["last_updated"] = datetime.now().isoformat()
                count += 1
        self.save_appliances()
        return True, f"Turned on {count} appliances"
    
    def turn_off_all(self):
        """Turn off all appliances"""
        count = 0
        for app_id in self.appliances:
            if self.appliances[app_id]["state"]:
                self.appliances[app_id]["state"] = False
                self.appliances[app_id]["last_updated"] = datetime.now().isoformat()
                count += 1
        self.save_appliances()
        return True, f"Turned off {count} appliances"
    
    def get_status(self):
        """Get status of all appliances"""
        status = {
            "on": [],
            "off": [],
            "total": len(self.appliances),
            "on_count": 0,
            "off_count": 0
        }
        
        for app_id, app in self.appliances.items():
            if app["state"]:
                status["on"].append(app)
                status["on_count"] += 1
            else:
                status["off"].append(app)
                status["off_count"] += 1
        
        return status

