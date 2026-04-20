#lsb_tool
import argparse
import os
import sys
import numpy as np
from scipy.io import wavfile
import cv2

# Ortak fonksiyonlar
def message_to_bits(message):
    bits = ''.join(format(ord(c), '08b') for c in message)
    bits += '1111111111111110'
    return list(bits)

def bits_to_message(bits):
    chars = [bits[i:i+8] for i in range(0, len(bits), 8)]
    return ''.join(chr(int(c, 2)) for c in chars)

# Ses işlemleri
def embed_message_in_audio(audio_path, message, output_path):
    rate, data = wavfile.read(audio_path)
    if data.ndim > 1:
        data = data[:, 0]

    bits = message_to_bits(message)
    if len(bits) > len(data):
        raise ValueError("Ses dosyası çok kısa.")

    stego = np.copy(data)
    for i, bit in enumerate(bits):
        stego[i] = (stego[i] & ~1) | int(bit)

    wavfile.write(output_path, rate, stego.astype(np.int16))
    print(f"[+] Mesaj başarıyla gömüldü: {output_path}")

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

    print("[+] Çıkarılan mesaj:", bits_to_message(bits))

# Video işlemleri
def embed_message_in_video(video_path, output_path, message):
    cap = cv2.VideoCapture(video_path)
    fourcc = cv2.VideoWriter_fourcc(*'FFV1')  # HUFFYUV veya FFV1 ile KAYIPSIZ yazım
    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(3))
    height = int(cap.get(4))

    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height), True)
    bits = message_to_bits(message)
    bit_idx = 0
    frame_num = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if frame_num == 0:  # sadece ilk kareye mesajı göm
            for i in range(frame.shape[0]):
                for j in range(frame.shape[1]):
                    for k in range(3):  # BGR
                        if bit_idx < len(bits):
                            frame[i, j, k] = (frame[i, j, k] & 0xFE) | int(bits[bit_idx])
                            bit_idx += 1

        out.write(frame)
        frame_num += 1

    cap.release()
    out.release()
    print(f"[+] Mesaj başarıyla gömüldü (ilk kareye): {output_path}")


def extract_message_from_video(video_path):
    cap = cv2.VideoCapture(video_path)
    bits = ''

    ret, frame = cap.read()
    if not ret:
        print("[-] Video okunamadı.")
        return

    for i in range(frame.shape[0]):
        for j in range(frame.shape[1]):
            for k in range(3):
                bits += str(frame[i, j, k] & 1)
                if bits.endswith('1111111111111110'):
                    bits = bits[:-16]
                    cap.release()
                    print("[+] Çıkarılan mesaj:", bits_to_message(bits))
                    return

    cap.release()
    print("[-] Mesaj bulunamadı.")


# Komut satırı arayüzü
def main():
    parser = argparse.ArgumentParser(description="LSB Steganografi Aracı (Ses ve Video)")
    subparsers = parser.add_subparsers(dest='command', required=True)

    # Gömme
    embed_parser = subparsers.add_parser("embed", help="Mesaj göm")
    embed_parser.add_argument("--type", required=True, choices=["audio", "video"], help="Dosya türü (audio/video)")
    embed_parser.add_argument("--cover", required=True, help="Orijinal dosya yolu")
    embed_parser.add_argument("--output", required=True, help="Çıktı dosya yolu")
    embed_parser.add_argument("--message", required=True, help="Gömülecek mesaj")

    # Çıkarma
    extract_parser = subparsers.add_parser("extract", help="Mesaj çıkar")
    extract_parser.add_argument("--type", required=True, choices=["audio", "video"], help="Dosya türü (audio/video)")
    extract_parser.add_argument("--stego", required=True, help="Mesaj içeren dosya")

    args = parser.parse_args()

    if args.command == "embed":
        if len(args.message) > 160:
            print("[-] Hata: Mesaj 160 karakterden uzun olamaz.")
            sys.exit(1)
        if args.type == "audio":
            embed_message_in_audio(args.cover, args.message, args.output)
        else:
            embed_message_in_video(args.cover, args.output, args.message)

    elif args.command == "extract":
        if args.type == "audio":
            extract_message_from_audio(args.stego)
        else:
            extract_message_from_video(args.stego)

if __name__ == "__main__":
    main()
