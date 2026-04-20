#lsb_audio
import numpy as np
from scipy.io import wavfile

def message_to_bits(message):
    bits = ''.join(format(ord(c), '08b') for c in message)
    bits += '1111111111111110'  # EOF
    return list(bits)

def bits_to_message(bits):
    chars = [bits[i:i+8] for i in range(0, len(bits), 8)]
    return ''.join(chr(int(c, 2)) for c in chars)

def embed_message_in_audio(audio_path, message, output_path):
    rate, data = wavfile.read(audio_path)

    if data.ndim > 1:
        data = data[:, 0]  # sadece tek kanal al

    bits = message_to_bits(message)
    if len(bits) > len(data):
        raise ValueError("Ses dosyası çok küçük.")

    stego = np.copy(data)
    for i, bit in enumerate(bits):
        stego[i] = (stego[i] & ~1) | int(bit)

    wavfile.write(output_path, rate, stego.astype(np.int16))
    return "Mesaj başarıyla gömüldü: " + output_path

def extract_message_from_audio(audio_path):
    rate, data = wavfile.read(audio_path)

    if data.ndim > 1:
        data = data[:, 0]

    bits = ''
    for sample in data:
        bits += str(sample & 1)
        if bits.endswith('1111111111111110'):
            bits = bits[:-16]
            break

    return bits_to_message(bits)
