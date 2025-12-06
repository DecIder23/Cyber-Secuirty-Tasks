"""
Main Application Module
Orchestrates the packet sniffer with GUI.
"""

import tkinter as tk
from threading import Thread
from packet_sniffer import start_sniffing
from gui import create_gui, update_status_label, update_output_display, format_all_packets


class PacketSnifferApp:
    """Main application class managing packet sniffing and GUI."""
    
    def __init__(self):
        self.sniffing_active = False
        self.captured_packets = []
        self.sniffing_thread = None
        
        # GUI components
        self.root = None
        self.output_text = None
        self.start_button = None
        self.stop_button = None
        self.search_button = None
        self.ip_entry = None
    
    def is_sniffing(self):
        """Returns True if sniffing is currently active."""
        return self.sniffing_active
    
    def on_status_update(self, message):
        """Callback for status updates from the sniffer."""
        if self.root:
            self.root.after(0, lambda: update_status_label(message))
    
    def start_capture(self):
        """Starts the packet capture process."""
        if not self.sniffing_active:
            self.sniffing_active = True
            self.captured_packets = []
            self.output_text.delete(1.0, tk.END)  # Clear previous results
            update_status_label("Capture Initiated... Capturing Packets.")
            
            # Disable Start, Enable Stop, Disable Search
            self.start_button.config(state=tk.DISABLED)
            self.stop_button.config(state=tk.NORMAL)
            self.search_button.config(state=tk.DISABLED)
            
            # Start the sniffing logic in a separate thread
            self.sniffing_thread = Thread(
                target=start_sniffing,
                args=(self.is_sniffing, self.captured_packets, self.on_status_update),
                daemon=True
            )
            self.sniffing_thread.start()
        else:
            update_output_display(self.output_text, "Capture is already running.\n")
    
    def stop_capture(self):
        """Stops the packet capture process."""
        if self.sniffing_active:
            self.sniffing_active = False
            
            # Wait a moment for the thread to finish
            if self.sniffing_thread and self.sniffing_thread.is_alive():
                self.sniffing_thread.join(timeout=2)
            
            # Enable Start and Search buttons, Disable Stop button
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.search_button.config(state=tk.NORMAL)
            
            update_status_label(f"Capture Stopped. Total Packets: {len(self.captured_packets)}")
            
            # Display all packets upon stopping
            self.display_packets(display_all=True)
        else:
            update_output_display(self.output_text, "Capture is not currently running.\n")
    
    def display_packets(self, display_all=False):
        """Displays captured packets."""
        if not self.captured_packets:
            update_output_display(self.output_text, "\n[DISPLAY] No packets were captured.\n")
            return
        
        # Get the IP address from the entry field
        target_ip = self.ip_entry.get().strip() if not display_all else None
        
        self.output_text.delete(1.0, tk.END)  # Clear previous results
        
        # Format and display packets
        output, packets_to_display = format_all_packets(self.captured_packets, target_ip)
        update_output_display(self.output_text, output)
        
        # Update status
        if target_ip:
            update_status_label(f"Displaying {len(packets_to_display)} packets matching IP: {target_ip}")
        else:
            update_status_label(f"Displaying all {len(self.captured_packets)} packets.")
    
    def run(self):
        """Starts the application."""
        # Create GUI
        self.root, self.start_button, self.stop_button, self.search_button, \
            self.output_text, self.ip_entry = create_gui(
            self.start_capture,
            self.stop_capture,
            lambda: self.display_packets(display_all=False)
        )
        
        # Start event loop
        self.root.mainloop()


def main():
    """Entry point for the application."""
    app = PacketSnifferApp()
    app.run()


if __name__ == "__main__":
    main()
