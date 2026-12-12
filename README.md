# Stream Buffer & Hardware Decoder Optimizer (TiviMate, Firestick, Smart TV)

A lightweight, open-source utility (Web + Python CLI) that calculates optimal **player buffer size (`ms`)**, **hardware acceleration decoder (`HW+` / `HW`)**, **transport protocol (`HLS .m3u8` vs `MPEG-TS .ts`)**, and **DNS resolver** settings based on your streaming hardware, player app, download throughput, and Wi-Fi/Ethernet setup.

- **Live Web Tool:** [IPTV Buffer & Hardware Decoder Calculator](https://smartflixiptv.us/iptv-buffer-calculator/)
- **TiviMate Tuning Guide:** [Best TiviMate Buffer Size Settings](https://smartflixiptv.us/tivimate-buffer-settings-fix/)
- **Troubleshooting Guide:** [How to Fix IPTV Buffering & Freezing](https://smartflixiptv.us/how-to-fix-iptv-buffering-freezing/)

---

## Why Buffer Size & Protocol Matching Matter

Most 4K 60FPS live-stream stutters are not raw bandwidth shortages—they happen when player buffer windows (`ms`), Wi-Fi band contention (`2.4 GHz` vs `5 GHz`), and stream framing (`HLS` vs `MPEG-TS`) mismatch:

| Network Profile | Recommended Buffer | Recommended Protocol | Decoder Mode |
|---|---|---|---|
| Under 20 Mbps or `2.4 GHz` Wi-Fi | `7000ms - 10000ms` (Very Large) | `HLS (.m3u8)` | `HW+` (or `HW` on Lite sticks) |
| 20–100 Mbps on `5 GHz` Wi-Fi | `5000ms` (Large) | `HLS (.m3u8)` | `HW+` 4K 60FPS |
| 100+ Mbps on Wired Ethernet | `1000ms - 2000ms` (Low Latency) | `MPEG-TS (.ts)` | `HW+` 4K 60FPS |

---

## Supported Devices & Players

- **Devices:** Amazon Firestick 4K / 4K Max, Firestick Lite, Nvidia Shield TV Pro, Apple TV 4K, Samsung Smart TV (Tizen), LG OLED (WebOS), Android TV / Google TV.
- **Players:** TiviMate, IPTV Smarters Pro, IBO Player, XCIPTV, Nanomid Player, GSE Smart IPTV.

---

## Quick Start (Python CLI)

No external dependencies required (Python 3.10+):

```bash
python buffer_calc.py --device firestick_4k --app tivimate --speed 50_100 --connection wifi_5g
```

Or run the standalone static web interface (`index.html`) locally or via GitHub Pages.

---

## Further Reading & Benchmarks

- [Smartiflix Streaming Platform & Setup Overview](https://smartflixiptv.us/smartiflix/)
- [Best IPTV 2027 Technical Stability Benchmarks](https://smartflixiptv.us/best-iptv-2027/)
- [Online IPTV Buffer & Decoder Calculator](https://smartflixiptv.us/iptv-buffer-calculator/)