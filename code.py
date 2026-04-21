import io
from google.cloud import vision
from google.cloud import texttospeech

def analyze_scene(image_content):
    """Detects objects and faces in an image and returns a text description."""
    client = vision.ImageAnnotatorClient()
    image = vision.Image(content=image_content)

    # Perform label detection (objects, scenery)
    response = client.label_detection(image=image)
    labels = [label.description for label in response.label_annotations]
    
    # Perform face detection
    face_response = client.face_detection(image=image)
    face_count = len(face_response.face_annotations)

    description = f"I see {', '.join(labels[:3])}."
    if face_count > 0:
        description += f" There are {face_count} people in front of you."
    
    return description

def text_to_audio(text_content):
    """Converts text description into an audio file for the user."""
    client = texttospeech.TextToSpeechClient()
    synthesis_input = texttospeech.SynthesisInput(text=text_content)

    voice = texttospeech.VoiceSelectionParams(
        language_code="en-US", ssml_gender=texttospeech.SsmlVoiceGender.NEUTRAL
    )

    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3
    )

    response = client.synthesize_speech(
        input=synthesis_input, voice=voice, audio_config=audio_config
    )

    with open("scene_description.mp3", "wb") as out:
        out.write(response.audio_content)
    print("Audio description generated.")

# Example Usage
# with open("captured_frame.jpg", "rb") as image_file:
#     content = image_file.read()
#     scene_text = analyze_scene(content)
#     text_to_audio(scene_text)