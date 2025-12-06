# Network Traffic Analyzer

A Python-based packet sniffer with GUI for capturing and analyzing network traffic.

## Features

- **Live Packet Capture**: Captures network packets in real-time
- **IP Filtering**: Filter and display packets by destination IP address
- **Packet Analysis**: Displays MAC addresses, IP addresses, ports, and protocols (TCP/UDP)
- **User-Friendly GUI**: Clean, intuitive interface built with Tkinter
- **Thread-Safe**: Uses threading to prevent GUI freezing during packet capture
- **Multi-Layer Inspection**: Analyzes data at Link, Network, and Transport layers

## Project Structure

```
.
├── main.py              # Main application entry point
├── packet_sniffer.py    # Packet capture and analysis logic
├── gui.py               # GUI components and layout
└── README.md            # This file
```

## Requirements

- Python 3.7+
- `scapy` - for packet sniffing and analysis
- `tkinter` - for GUI (usually included with Python)

## Installation

1. Clone or download this repository
2. Install required dependencies:

```bash
pip install scapy
```

## Usage

### Running the Application

```bash
python main.py
```

**Important**: On Windows, you must run the application as **Administrator** for packet capture to work properly.

### How to Use

1. **Start Capture**: Click the "🟢 Start Capture" button to begin capturing packets
2. **Monitor**: Watch the status bar as packets are captured
3. **Stop Capture**: Click the "🛑 Stop Capture" button to stop sniffing
4. **Filter by IP** (Optional):
   - Enter a destination IP address in the "Filter IP" field
   - Click "🔍 Search/Show Packets" to display packets matching that IP
5. **View All Packets**: Leave the IP field empty and click "🔍 Search/Show Packets" to see all captured packets

## Module Documentation

### `main.py`
- **PacketSnifferApp**: Main application class that orchestrates GUI and packet sniffing
- Handles start/stop operations and packet display logic

### `packet_sniffer.py`
- **format_packet_details()**: Formats packet information for display
- **start_sniffing()**: Main sniffing loop using Scapy

### `gui.py`
- **create_gui()**: Creates and configures the Tkinter interface
- **update_status_label()**: Updates status information
- **update_output_display()**: Writes output to the text widget
- **format_all_packets()**: Prepares packet data for display

## Features Explained

### Packet Capture
- Captures all network packets on the system
- Filters to only IP-based packets for analysis
- Runs in a separate thread to keep GUI responsive

### Packet Analysis
Displays information for each packet:
- **MAC Addresses**: Source and destination MAC addresses (Ethernet layer)
- **IP Addresses**: Source and destination IP addresses (Network layer)
- **Ports & Protocol**: Source/destination ports and protocol type (Transport layer)

### IP Filtering
- Enter any destination IP to filter captured packets
- Shows only packets sent to that IP address
- Leave empty to view all captured packets

## Troubleshooting

### "Sniffing failed" Error
- **Solution**: Run the application as Administrator
- On Windows: Right-click Python → Run as Administrator

### No packets captured
- Ensure you have network activity (e.g., open a browser, ping a server)
- Check that the network interface is available
- Verify administrator privileges

### GUI is frozen
- This shouldn't happen - the sniffing runs in a separate thread
- If it occurs, close and restart the application

## Technical Details

### Threading Model
- Main thread: Handles GUI and user interactions
- Sniffing thread: Captures packets continuously
- Communication via callback functions and GUI's `after()` method

### Packet Filtering
- Uses Scapy's `sniff()` function without BPF filters for maximum compatibility
- Captures all traffic and filters programmatically
- IP-layer filtering ensures only valid network packets are analyzed

### GUI Framework
- Built with Tkinter (cross-platform Python GUI library)
- Dark theme for easy viewing of captured data
- Responsive design with auto-scrolling output

## Security Considerations

- This tool captures live network traffic, which may include sensitive data
- Only use on networks you have permission to analyze
- Be aware of local laws and regulations regarding network monitoring
- Use responsibly and ethically

## License

This project is provided as-is for educational purposes.

## Author

Created for network traffic analysis and educational purposes.
