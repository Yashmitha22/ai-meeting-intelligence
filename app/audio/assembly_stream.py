import assemblyai as aai
from app.config import ASSEMBLYAI_API_KEY

aai.settings.api_key = ASSEMBLYAI_API_KEY

def start_stream(on_transcript):
    transcriber = aai.RealtimeTranscriber(
        on_data=lambda d: on_transcript(d.text),
        sample_rate=16000
    )

    transcriber.connect()
    transcriber.stream_mic_audio()
