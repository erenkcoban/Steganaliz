# steganography_algorithms.py
# Python ile 5 farklı steganografi algoritması: LSB, JPEG-DCT, BPCS, Maskeleme-Filtreleme, Sezgisel

import wave
import numpy as np
import opencv2
import os
from scipy.fftpack import dct, idct
from PIL import Image

# ---------------------------------------
# 1. LSB (Least Significant Bit Insertion)
# ---------------------------------------

def lsb_hide_audio(input_wav: str, output_wav: str, message: str):
    """
    WAV dosyasına mesaj gömme (LSB yöntemi).
    input_wav: kaynak WAV, output_wav: stego WAV, message: gizli mesaj
    """
    # 1) Mesajı bit dizisine çevir
    data = message.encode('utf-8')
    bits = ''.join(f"{byte:08b}" for byte in data)
    length = len(bits)
    # 2) WAV oku
    with wave.open(input_wav, 'rb') as src:
        params = src.getparams()
        frames = bytearray(src.readframes(src.getnframes()))
    # 3) LSB değiştir
    for i in range(length):
        frames[i] = (frames[i] & 0xFE) | int(bits[i])
    # 4) Yakınlarda mesaj boyu da saklanabilir; basit uygulamada bit uzunluğu bilinmeli
    # 5) Stego WAV yaz
    with wave.open(output_wav, 'wb') as dst:
        dst.setparams(params)
        dst.writeframes(frames)


def lsb_extract_audio(stego_wav: str, msg_length: int) -> str:
    """
    Stego WAV'dan LSB ile mesaj çıkarma.
    msg_length: karakter sayısı
    """
    with wave.open(stego_wav, 'rb') as src:
        frames = bytearray(src.readframes(src.getnframes()))
    bit_count = msg_length * 8
    bits = [str(frames[i] & 1) for i in range(bit_count)]
    chars = [chr(int(''.join(bits[i:i+8]), 2)) for i in range(0, bit_count, 8)]
    return ''.join(chars)


def lsb_hide_video(input_video: str, output_video: str, message: str):
    """
    Video karelerine LSB gömme (RGB kanallarından birinin LSB'si).
    """
    cap = cv2.VideoCapture(input_video)
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    fps = cap.get(cv2.CAP_PROP_FPS)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    out = cv2.VideoWriter(output_video, fourcc, fps, (w, h))
    # Mesaj bit dizisi
    bits = ''.join(f"{b:08b}" for b in message.encode('utf-8'))
    idx = 0
    total = len(bits)
    while cap.isOpened() and idx < total:
        ret, frame = cap.read()
        if not ret:
            break
        # sadece mavi kanal LSB'sine göm
        for row in range(h):
            for col in range(w):
                if idx >= total:
                    break
                # pixel BGR
                b, g, r = frame[row, col]
                b = (b & 0xFE) | int(bits[idx]); idx += 1
                frame[row, col] = [b, g, r]
            if idx >= total:
                break
        out.write(frame)
    # Eğer mesaj sığmadıysa uyar
    if idx < total:
        print("UYARI: Tüm mesaj video karelerine sığmadı.")
    cap.release()
    out.release()


def lsb_extract_video(stego_video: str, msg_length: int) -> str:
    """
    Stego videodan LSB ile mesaj çıkarma.
    """
    cap = cv2.VideoCapture(stego_video)
    bits = []
    total_bits = msg_length * 8
    while cap.isOpened() and len(bits) < total_bits:
        ret, frame = cap.read()
        if not ret:
            break
        h, w = frame.shape[:2]
        for row in range(h):
            for col in range(w):
                if len(bits) >= total_bits:
                    break
                b = frame[row, col][0]
                bits.append(str(b & 1))
            if len(bits) >= total_bits:
                break
    cap.release()
    chars = [chr(int(''.join(bits[i:i+8]), 2)) for i in range(0, total_bits, 8)]
    return ''.join(chars)
