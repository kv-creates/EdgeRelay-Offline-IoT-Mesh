# EdgeRelay Offline IoT Mesh

## EdgeRelay

ESP8266-ready offline sensor mesh simulator that forwards only compact summaries when the internet disappears.

```mermaid
flowchart LR
S[Sensors] --> E[Edge processing] --> M[Compact message] --> A[Human or cloud action]
```

## Run

```bash
python run.py
```

Creates `artifacts/mesh_packets.csv`. The package is hardware-neutral but designed for ESP8266, ESP32, Arduino, MQTT, LoRa, or Blynk extensions. All sample readings are synthetic. This is a prototype, not a certified medical, electrical, agricultural, or environmental control system.

## License

MIT
