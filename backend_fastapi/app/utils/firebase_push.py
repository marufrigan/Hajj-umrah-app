"""
Firebase Cloud Messaging push notification utility
"""
import os
from pathlib import Path

# Try to import Firebase Admin SDK (optional for testing)
try:
    import firebase_admin
    from firebase_admin import credentials, messaging
    FIREBASE_AVAILABLE = True
except ImportError:
    FIREBASE_AVAILABLE = False
    firebase_admin = None
    print("⚠️  firebase-admin not installed. Push notifications will not work.")

# Initialize Firebase Admin SDK
if FIREBASE_AVAILABLE:
    FIREBASE_CREDENTIALS_PATH = os.getenv("FIREBASE_CREDENTIALS_PATH", "firebase-credentials.json")
    
    if not firebase_admin._apps:
        if Path(FIREBASE_CREDENTIALS_PATH).exists():
            cred = credentials.Certificate(FIREBASE_CREDENTIALS_PATH)
            firebase_admin.initialize_app(cred)
        else:
            print("Warning: Firebase credentials not found. Push notifications will not work.")
            print("Please set FIREBASE_CREDENTIALS_PATH environment variable.")


def send_push_notification(fcm_token: str, title: str, body: str, data: dict = None) -> dict:
    """
    Send push notification to a specific device
    """
    if not FIREBASE_AVAILABLE or not firebase_admin._apps:
        return {"success": False, "error": "Firebase not initialized"}
    
    try:
        message = messaging.Message(
            notification=messaging.Notification(
                title=title,
                body=body
            ),
            data=data or {},
            token=fcm_token
        )
        
        response = messaging.send(message)
        return {"success": True, "message_id": response}
    except Exception as e:
        return {"success": False, "error": str(e)}


def send_broadcast_push(title: str, body: str, data: dict = None):
    """
    Send broadcast push notification to all registered devices
    Note: In production, you should store FCM tokens in database
    """
    if not FIREBASE_AVAILABLE or not firebase_admin._apps:
        print("Firebase not initialized. Cannot send push notification.")
        return
    
    try:
        # In production, fetch all FCM tokens from database
        # For now, this is a placeholder
        message = messaging.Message(
            notification=messaging.Notification(
                title=title,
                body=body
            ),
            data=data or {},
            topic="all_pilgrims"  # Using topic-based messaging
        )
        
        response = messaging.send(message)
        print(f"Broadcast push sent: {response}")
        return {"success": True, "message_id": response}
    except Exception as e:
        print(f"Error sending broadcast push: {e}")
        return {"success": False, "error": str(e)}

