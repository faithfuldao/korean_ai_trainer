import os
import asyncio
import json
from datetime import datetime
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation, ConversationInitiationData
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface

load_dotenv()

session_history = []

def log_user_message(transcript: str):
    """Captures and stores what the student says."""
    print(f"Student: {transcript}")
    session_history.append({
        "role": "student", 
        "text": transcript, 
        "timestamp": datetime.now().isoformat()
    })

def log_agent_message(text: str):
    """Captures and stores what the AI says."""
    print(f"Agent: {text}")
    session_history.append({
        "role": "agent", 
        "text": text, 
        "timestamp": datetime.now().isoformat()
    })

def save_session_to_file():
    """Saves the history to a JSON file when the call ends."""
    filename = f"logs/session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    os.makedirs("logs", exist_ok=True)
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(session_history, f, ensure_ascii=False, indent=2)
    print(f"\n[SYSTEM] Session saved to {filename}")

async def start_korean_session():
    client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))
    agent_id = os.getenv("AGENT_ID", "")

    conversation_override = {
        "tts": {"voice_id": "YBRudLRm83BV5Mazcr42"},
        "agent": {"language": "ko"}
    }

    audio_interface = DefaultAudioInterface()

    conversation = Conversation(
        client,
        agent_id,
        requires_auth=True,
        audio_interface=audio_interface,
        callback_user_transcript=log_user_message, 
        callback_agent_response=log_agent_message,  
        config=ConversationInitiationData(
            conversation_config_override=conversation_override
        )
    )

    
    try:
        print("Starting TOPIK Level 1 Practice... Speak now!")
        conversation.start_session()
        
        while True:
            await asyncio.sleep(1)
            
    except (KeyboardInterrupt, asyncio.CancelledError):

        print("\n[SYSTEM] Interruption detected. Closing session gracefully...")
    finally:
        conversation.end_session()
        save_session_to_file()
        print("[SYSTEM] Cleanup complete. Goodbye!")

if __name__ == "__main__":
    asyncio.run(start_korean_session())