import numpy as np
import soundfile as sf
from scipy.signal import convolve
import sounddevice as sd

def convert(samples):
   if samples.ndim > 1:
      samples = samples.mean(axis=1)
      return samples
   
def reverse(samples, sample_rate):
   reversed_audio = samples[::-1]
   return reversed_audio


def delay(samples, sample_rate, delay_time=0.6,decay=0.5):
   delay_samples = int(sample_rate*delay_time)
   output = np.copy(samples)
   for i in range(delay_samples, len(samples)):
      output[i] += decay*samples[i-delay_samples]
   return np.clip(output,-1,1)
   

def reverb(samples, sample_rate, reverb_time=0.2):
   ir_length = int(sample_rate*reverb_time)
   ir = np.exp(-np.linspace(0,3,ir_length))
   wet = convolve(samples, ir,mode="full")[:len(samples)]
   return np.clip(wet,-1,1)

def fuzz(samples,gain=4.0,threshold=0.25):
   samples=samples*gain
   samples = np.clip(samples,-threshold,threshold)
   samples/=threshold
   return samples


def overdrive(samples,gain=5.0):
   samples = np.tanh(samples*gain)
   return np.clip(samples,-1,1)

def effects_chain(audio, sr, effects):
    """
    Apply a list of effect functions to the audio in order.
    Each element in `effects` is a function reference.
    """
    for effect in effects:
        audio = effect(audio, sr)
    return audio

def play_audio(samples,sample_rate):
   sd.play(samples, sample_rate)
   sd.wait()