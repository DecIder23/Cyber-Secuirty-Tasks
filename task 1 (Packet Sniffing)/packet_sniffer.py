"""
Packet Sniffer Module
Handles packet capture and analysis functionality.
"""

from scapy.all import sniff, IP, TCP, UDP, Ether


def format_packet_details(packet):
    """
    Analyzes and formats the details of a single packet for display.
    Returns a string of the formatted data.
    """
    output = ""
    
    # 1. Link Layer (Ethernet)
    if Ether in packet:
        src_mac = packet[Ether].src
        dst_mac = packet[Ether].dst
        output += f"MAC: {src_mac} -> {dst_mac}\n"
        
    # 2. Network Layer (IP)
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol_num = packet[IP].proto
        output += f"  IP: {src_ip} -> {dst_ip}\n"
        
        # 3. Transport Layer (TCP/UDP)
        if TCP in packet:
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport
            output += f"  > TCP | Ports: {src_port} -> {dst_port}\n"
            
        elif UDP in packet:
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport
            output += f"  > UDP | Ports: {src_port} -> {dst_port}\n"
    
    # Fallback/Other Protocols
    else:
        output += f"  Protocol: {packet.summary()}\n"

    output += "-" * 50 + "\n"
    return output


def start_sniffing(sniffing_active, captured_packets, output_callback):
    """
    The main sniffing loop that captures packets continuously.
    
    Args:
        sniffing_active: Callable that returns True if sniffing should continue
        captured_packets: List to store captured packets
        output_callback: Function to call with status updates
    """
    
    def packet_callback(packet):
        """Callback function called for every captured packet."""
        if sniffing_active():
            # We only store the packet if it has an IP layer (to simplify filtering)
            if IP in packet:
                captured_packets.append(packet)
            
            # Update packet count via callback
            output_callback(f"Capturing... Packets: {len(captured_packets)}")
            
        # Return True to continue sniffing, False to stop
        return sniffing_active()

    try:
        # Capture all packets without BPF filter to ensure traffic is captured
        # Using no filter and relying on stop_filter to control the sniffing
        sniff(
            prn=packet_callback, 
            store=False,        # Don't store in memory (we handle storage)
            timeout=None,       # No timeout - sniff indefinitely until stop_filter returns False
            stop_filter=lambda x: not sniffing_active(),
            iface=None      
        )
    except Exception as e:
        error_msg = f"ERROR: Sniffing failed. Check privileges (run with admin) or installation. Details: {e}\n"
        output_callback(error_msg)
