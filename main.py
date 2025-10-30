import soundfile as sf
import sounddevice as sd
from pedal import convert, delay, reverb, fuzz, overdrive, reverse, effects_chain

effects = ["Delay", "Reverb", "Fuzz","Overdrive", "Reverse"]

try:
    audio, sample_rate = sf.read("RockOpening.wav")
    audio = convert(audio)
except:
    print("File not found!")
    exit()

# Select effects
chosen_effects = []

if input("Apply echo? (y/n): ").lower() == 'y':
    chosen_effects.append(delay)
if input("Apply reverb? (y/n): ").lower() == 'y':
    chosen_effects.append(reverb)
if input("Apply distortion? (y/n): ").lower() == 'y':
    chosen_effects.append(fuzz)
if input("Apply overdrive? (y/n): ").lower() == 'y':
    chosen_effects.append(overdrive)
if input("Reverse audio? (y/n): ").lower() == 'y':
    chosen_effects.append(reverse)

# Apply selected effects
processed_audio = effects_chain(audio, sample_rate, chosen_effects)

sf.write("output.wav", processed_audio,sample_rate)
print("Modified audio file saved!")
sd.play(processed_audio, sample_rate)
sd.wait()