import soundfile as sf
import pygame
import os
import tempfile
import numpy as np
from kokoro import KPipeline

# Initialize pygame mixer for audio playback
pygame.mixer.init()

# Initialize Kokoro pipeline (downloads model on first run)
# Using American English female voice
pipeline = None

def _get_pipeline():
    """Lazy load the Kokoro pipeline."""
    global pipeline
    if pipeline is None:
        print("🔄 Loading Kokoro TTS model (first time only)...")
        pipeline = KPipeline(lang_code='a')  # 'a' for American English
    return pipeline


def speak(text: str, voice: str = "af_nicole"):
    """
    Convert text to speech using Kokoro-82M and play it.
    
    Voice options:
    - af_heart: American female, warm (default - perfect for Aria!)
    - af_bella: American female, professional
    - af_nicole: American female, conversational
    - am_adam: American male
    - am_michael: American male, professional
    - bf_emma: British female
    - bm_george: British male
    """
    if not text.strip():
        return
    
    # Remove emojis and special unicode characters
    import re
    emoji_pattern = re.compile("["
        u"\U0001F600-\U0001F64F"  # emoticons
        u"\U0001F300-\U0001F5FF"  # symbols & pictographs
        u"\U0001F680-\U0001F6FF"  # transport & map symbols
        u"\U0001F1E0-\U0001F1FF"  # flags
        u"\U00002702-\U000027B0"  # dingbats
        u"\U000024C2-\U0001F251"  # enclosed characters
        u"\U0001F900-\U0001F9FF"  # supplemental symbols
        u"\U0001FA00-\U0001FA6F"  # chess symbols
        u"\U0001FA70-\U0001FAFF"  # symbols and pictographs extended-a
        u"\U00002600-\U000026FF"  # misc symbols
        "]+", flags=re.UNICODE)
    
    clean_text = emoji_pattern.sub('', text).strip()
    
    if not clean_text:
        return
    
    pipe = _get_pipeline()
    
    # Generate speech - Kokoro returns (graphemes, phonemes, audio)
    generator = pipe(clean_text, voice=voice)
    
    # Collect all audio samples
    all_samples = []
    sample_rate = 24000  # Kokoro uses 24kHz
    
    for result in generator:
        # Result can be (gs, ps, audio) tuple
        audio = result[-1]  # Audio is the last element
        
        # Convert to numpy array if needed
        if hasattr(audio, 'numpy'):
            audio = audio.numpy()
        elif hasattr(audio, 'cpu'):
            audio = audio.cpu().numpy()
        
        if audio is not None and len(audio) > 0:
            all_samples.append(audio)
    
    if not all_samples:
        return
    
    # Concatenate all samples
    audio_data = np.concatenate(all_samples)
    
    # Save to temp file
    temp_file = os.path.join(tempfile.gettempdir(), "aria_voice.wav")
    sf.write(temp_file, audio_data, sample_rate)
    
    # Play audio
    pygame.mixer.music.load(temp_file)
    pygame.mixer.music.play()
    
    # Wait for playback to finish
    while pygame.mixer.music.get_busy():
        pygame.time.wait(100)
    
    # Cleanup
    pygame.mixer.music.unload()
    try:
        os.remove(temp_file)
    except:
        pass


def set_voice(voice_name: str):
    """Change the default voice."""
    global DEFAULT_VOICE
    DEFAULT_VOICE = voice_name


# Default voice for Aria
DEFAULT_VOICE = "af_heart"
