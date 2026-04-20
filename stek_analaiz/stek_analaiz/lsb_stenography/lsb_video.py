#lsv_video
import cv2
import numpy as np

def message_to_bits(message):
    bits = ''.join(format(ord(c), '08b') for c in message)
    bits += '1111111111111110'
    return list(bits)

def bits_to_message(bits):
    chars = [bits[i:i+8] for i in range(0, len(bits), 8)]
    return ''.join(chr(int(c, 2)) for c in chars)

def embed_message_in_video(video_path, output_path, message):
    cap = cv2.VideoCapture(video_path)
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    fps = cap.get(cv2.CAP_PROP_FPS)
    width  = int(cap.get(3))
    height = int(cap.get(4))

    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    bits = message_to_bits(message)
    bit_idx = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret or bit_idx >= len(bits):
            break

        for i in range(frame.shape[0]):
            for j in range(frame.shape[1]):
                for k in range(3):  # BGR kanalları
                    if bit_idx < len(bits):
                        frame[i, j, k] = (frame[i, j, k] & 0xFE) | int(bits[bit_idx])
                        bit_idx += 1

        out.write(frame)

    while cap.isOpened():  # kalan kareleri olduğu gibi kopyala
        ret, frame = cap.read()
        if not ret:
            break
        out.write(frame)

    cap.release()
    out.release()
    return "Mesaj video dosyasına gömüldü: " + output_path

def extract_message_from_video(video_path):
    cap = cv2.VideoCapture(video_path)
    bits = ''

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        for i in range(frame.shape[0]):
            for j in range(frame.shape[1]):
                for k in range(3):
                    bits += str(frame[i, j, k] & 1)
                    if bits.endswith('1111111111111110'):
                        bits = bits[:-16]
                        cap.release()
                        return bits_to_message(bits)

    cap.release()
    return "Mesaj bulunamadı."
