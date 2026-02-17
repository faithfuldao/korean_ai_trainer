import os
from fastapi import FastAPI, WebSocket
from dotenv import load_dotenv
import json
from datetime import datetime

load_dotenv()
app = FastAPI()


@app.websocket("/ws/korean-practice")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("Connection established with Student.")
    
    try:
        while True:
            # Theoretical Step: Receiving 'Audio Chunks' 
            data = await websocket.receive_bytes()
            
            # TODO: Send 'data' to Deepgram for STT
            # TODO: Send transcript to OpenAI for 'Thinking'
            # TODO: Send response to ElevenLabs for 'Voice'
            
    except Exception as e:
        print(f"Connection closed: {e}")