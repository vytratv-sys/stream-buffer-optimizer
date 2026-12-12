#!/usr/bin/env python3
"""Stream Buffer & Hardware Decoder Optimizer CLI.

Computes recommended player buffer size (ms), video hardware decoder mode,
audio engine, transport protocol (HLS vs MPEG-TS), and low-latency DNS
for Firestick, Nvidia Shield, Apple TV 4K, Samsung Tizen, and LG WebOS.
"""

from __future__ import annotations

import argparse

DEVICES = {
    "firestick_4k": ("Amazon Firestick 4K / 4K Max", "Hardware (HW+) - 4K 60FPS HEVC Enabled"),
    "firestick_basic": ("Firestick Lite / Basic / Gen 2", "Hardware (HW) - Standard 720p/1080p Profile"),
    "shield": ("Nvidia Shield TV / Pro", "Hardware (HW+) - Full 4K HDR / AI Upscaling"),
    "samsung_tizen": ("Samsung Smart TV (Tizen)", "Native Hardware Decoder (Tizen AVPlay)"),
    "lg_webos": ("LG OLED / Smart TV (WebOS)", "Native Hardware Decoder (WebOS Media Engine)"),
    "apple_tv": ("Apple TV 4K", "Hardware (Metal / VideoToolbox 4K60)"),
    "android_box": ("Generic Android TV / Google TV Box", "Hardware (HW+) - ExoPlayer2"),
}

PLAYERS = {
    "tivimate": ("TiviMate", "OpenSL ES / ExoPlayer Audio"),
    "smarters": ("IPTV Smarters Pro", "Native Hardware Audio"),
    "ibo": ("IBO Player", "VLC / ExoPlayer Auto"),
    "xciptv": ("XCIPTV", "ExoPlayer / VLC Bitstream"),
    "nanomid": ("Nanomid Player", "Hardware Pass-Through"),
    "gse": ("GSE Smart IPTV", "AVPlayer / FFmpeg Audio"),
}

SPEEDS = ("under_20", "20_50", "50_100", "over_100")
CONNECTIONS = ("wifi_5g", "wifi_24g", "ethernet")


def compute_settings(device: str, app: str, speed: str, connection: str) -> dict[str, str]:
    """Return optimal streaming player parameters for the given setup."""
    if speed == "under_20" or connection == "wifi_24g":
        buffer_size = "Very Large (7000ms - 10000ms)"
        stream_format = "HLS (.m3u8) - Adaptive Packet Recovery"
    elif speed == "over_100" and connection == "ethernet":
        buffer_size = "Small / Normal (1000ms - 2000ms)"
        stream_format = "MPEG-TS (.ts) - Ultra-Low Live Sports Latency"
    else:
        buffer_size = "Large (5000ms)"
        stream_format = "HLS (.m3u8) - Balanced Stability"

    device_label, decoder_mode = DEVICES.get(device, DEVICES["firestick_4k"])
    app_label, audio_engine = PLAYERS.get(app, PLAYERS["tivimate"])

    return {
        "device": device_label,
        "player": app_label,
        "buffer_size": buffer_size,
        "decoder_mode": decoder_mode,
        "audio_engine": audio_engine,
        "stream_format": stream_format,
        "dns_resolver": "Cloudflare (1.1.1.1 / 1.0.0.1) or Quad9 (9.9.9.9)",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute optimal IPTV/4K stream player settings.")
    parser.add_argument("--device", choices=list(DEVICES), default="firestick_4k")
    parser.add_argument("--app", choices=list(PLAYERS), default="tivimate")
    parser.add_argument("--speed", choices=SPEEDS, default="20_50")
    parser.add_argument("--connection", choices=CONNECTIONS, default="wifi_5g")
    args = parser.parse_args()

    res = compute_settings(args.device, args.app, args.speed, args.connection)
    print("\n=== Stream Buffer & Decoder Optimizer ===")
    for key, val in res.items():
        print(f"  {key.replace('_', ' ').title():16}: {val}")
    print("\nOnline Web Calculator: https://smartflixiptv.us/iptv-buffer-calculator/")


if __name__ == "__main__":
    main()