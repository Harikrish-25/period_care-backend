import firebase_admin
from firebase_admin import credentials, firestore
from app.config.settings import settings
import os


class FirebaseConfig:
    def __init__(self):
        self.db = None
        self.initialize_firebase()
    
    def initialize_firebase(self):
        """Initialize Firebase Admin SDK"""
        try:
            # Check if Firebase is already initialized
            if not firebase_admin._apps:
                # Path to your Firebase service account key
                service_account_path = settings.firebase_service_account_path
                
                if os.path.exists(service_account_path):
                    # Initialize with service account
                    cred = credentials.Certificate(service_account_path)
                    firebase_admin.initialize_app(cred)
                else:
                    # Initialize with default credentials (for deployed environments)
                    firebase_admin.initialize_app()
                
                print("✅ Firebase initialized successfully")
            
            # Get Firestore client
            self.db = firestore.client()
            print("✅ Firestore client connected")
            
        except Exception as e:
            print(f"❌ Firebase initialization failed: {e}")
            self.db = None
    
    def get_db(self):
        """Get Firestore database instance"""
        if self.db is None:
            self.initialize_firebase()
        return self.db
    
    def test_connection(self):
        """Test Firebase connection"""
        try:
            if self.db:
                # Try to access a collection to test connection
                collections = list(self.db.collections())
                print(f"✅ Firebase connection test successful. Found {len(collections)} collections.")
                return True
            else:
                print("❌ Firebase connection test failed - no database instance")
                return False
        except Exception as e:
            print(f"❌ Firebase connection test failed: {e}")
            return False


# Global Firebase instance
firebase_config = FirebaseConfig()


def get_firestore_db():
    """Dependency to get Firestore database"""
    return firebase_config.get_db()
