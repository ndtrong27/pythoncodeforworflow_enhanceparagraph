# from transcribeFunction_useGpt4oTranscribe import transcribe_audio
import requests

text = open("voiceTranscribe\\workflow1.txt", "rb").read().decode("utf-8")
# audioText = transcribe_audio(audio)

response = requests.request(
    url="https://duytrongazure.app.n8n.cloud/webhook-test/025362cf-7fe7-40bf-8836-e48c8c3d0958",
    method="GET",
    json={"text": text}
)
