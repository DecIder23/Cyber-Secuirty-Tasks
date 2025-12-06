"""
GUI Module
Handles the graphical user interface and user interactions.
"""

import tkinter as tk
from tkinter import scrolledtext
from scapy.all import IP


# Global references to GUI components
status_label = None
root = None
ip_entry = None


def update_status_label(text):
    """Updates the status label at the top of the GUI."""
    if status_label:
        status_label.config(text=text)


def update_output_display(widget, text):
    """Inserts text into the scrolled text widget."""
    if widget:
        widget.insert(tk.END, text)
        widget.see(tk.END)  # Auto-scroll to the bottom


def format_all_packets(packets, target_ip=None):
    """
    Formats packet data for display.
    
    Args:
        packets: List of packets to display
        target_ip: Optional IP to filter by
        
    Returns:
        Formatted string and list of packets to display
    """
    from packet_sniffer import format_packet_details
    
    if not packets:
        return "[DISPLAY] No packets were captured.\n", []

    if target_ip:
        # Filter by IP
        packets_to_display = [p for p in packets if IP in p and p[IP].dst == target_ip]
        header = f"--- Displaying Packets Filtered by Destination IP: {target_ip} ---"
    else:
        # Display all
        packets_to_display = packets
        header = f"--- Displaying ALL Captured Packets ({len(packets)}) ---"

    output = f"{header}\n\n"
    for packet in packets_to_display:
        output += format_packet_details(packet)
    output += f"\n--- End of Display ---"
    
    return output, packets_to_display


def create_gui(start_callback, stop_callback, display_callback):
    """
    Creates and configures the main GUI window.
    
    Args:
        start_callback: Function to call when Start is clicked
        stop_callback: Function to call when Stop is clicked
        display_callback: Function to call when Search/Show is clicked
    """
    global status_label, root, ip_entry
    
    # 1. Root Window Setup
    root = tk.Tk()
    root.title("🌐 Network Traffic Analyzer")
    root.geometry("900x700")
    root.configure(bg="#2c3e50")

    # 2. Header and Status
    header_label = tk.Label(
        root, 
        text="Capture Packets & Analyze by Destination IP", 
        font=("Arial", 18, "bold"), 
        bg="#34495e", 
        fg="#ecf0f1", 
        pady=10
    )
    header_label.pack(fill=tk.X, pady=(0, 10))
    
    status_label = tk.Label(
        root, 
        text="Ready. Click 'Start Capture'.", 
        font=("Consolas", 12), 
        bg="#2c3e50", 
        fg="#95a5a6"
    )
    status_label.pack(pady=(0, 10))

    # 3. Control Frame (for buttons and IP input)
    control_frame = tk.Frame(root, bg="#2c3e50")
    control_frame.pack(pady=10)

    # 4. Buttons
    start_button = tk.Button(
        control_frame, 
        text="🟢 Start Capture", 
        command=start_callback,
        font=("Arial", 11, "bold"), 
        bg="#2ecc71", 
        fg="#000000"
    )
    start_button.pack(side=tk.LEFT, padx=5)

    stop_button = tk.Button(
        control_frame, 
        text="🛑 Stop Capture", 
        command=stop_callback,
        font=("Arial", 11, "bold"), 
        bg="#e74c3c", 
        fg="#ffffff",
        state=tk.DISABLED 
    )
    stop_button.pack(side=tk.LEFT, padx=15)

    # 5. IP Input & Search Button
    ip_label = tk.Label(
        control_frame, 
        text="Filter IP:", 
        font=("Arial", 11), 
        bg="#2c3e50", 
        fg="#ecf0f1"
    )
    ip_label.pack(side=tk.LEFT, padx=(5, 5))
    
    ip_entry = tk.Entry(
        control_frame, 
        font=("Arial", 11), 
        width=20, 
        borderwidth=2, 
        relief="sunken"
    )
    ip_entry.insert(0, "192.168.1.1")  # Placeholder IP
    ip_entry.pack(side=tk.LEFT, padx=5)
    
    search_button = tk.Button(
        control_frame, 
        text="🔍 Search/Show Packets", 
        command=display_callback,
        font=("Arial", 11, "bold"), 
        bg="#f39c12", 
        fg="#000000",
        state=tk.DISABLED 
    )
    search_button.pack(side=tk.LEFT, padx=15)

    # 6. Output Text Area
    output_text = scrolledtext.ScrolledText(
        root, 
        wrap=tk.WORD, 
        width=100, 
        height=30, 
        font=("Consolas", 10), 
        bg="#1c1c1c", 
        fg="#f0f0f0", 
        insertbackground="#3498db"
    )
    output_text.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

    return root, start_button, stop_button, search_button, output_text, ip_entry


def get_buttons_and_widgets(root):
    """Extracts button and widget references from the GUI."""
    # This would typically be done differently, but we return them from create_gui
    pass
