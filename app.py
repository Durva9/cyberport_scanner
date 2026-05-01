from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import socket
import threading
import time

app = Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html") # Allow frontend to call this API

# Common service names mapped to port numbers
COMMON_SERVICES = {
    20: "FTP-DATA", 21: "FTP", 22: "SSH", 23: "TELNET",
    25: "SMTP", 53: "DNS", 67: "DHCP", 68: "DHCP",
    69: "TFTP", 80: "HTTP", 110: "POP3", 119: "NNTP",
    123: "NTP", 135: "RPC", 137: "NetBIOS", 138: "NetBIOS",
    139: "NetBIOS", 143: "IMAP", 161: "SNMP", 194: "IRC",
    389: "LDAP", 443: "HTTPS", 445: "SMB", 465: "SMTPS",
    514: "Syslog", 515: "LPD", 587: "SMTP-TLS", 631: "IPP",
    636: "LDAPS", 993: "IMAPS", 995: "POP3S", 1080: "SOCKS",
    1194: "OpenVPN", 1433: "MSSQL", 1521: "Oracle DB",
    1723: "PPTP", 2049: "NFS", 2083: "cPanel", 2087: "WHM",
    2222: "SSH-Alt", 3306: "MySQL", 3389: "RDP", 4444: "Metasploit",
    5000: "Flask/Dev", 5432: "PostgreSQL", 5900: "VNC",
    6379: "Redis", 6881: "BitTorrent", 7070: "RealAudio",
    8080: "HTTP-Alt", 8443: "HTTPS-Alt", 8888: "HTTP-Alt2",
    9200: "Elasticsearch", 27017: "MongoDB",
}


def grab_banner(ip, port, timeout=1.5):
    """Try to grab a banner from the open port."""
    try:
        s = socket.socket()
        s.settimeout(timeout)
        s.connect((ip, port))
        # Send a generic HTTP request for web ports
        if port in (80, 8080, 8443, 8888):
            s.send(b"HEAD / HTTP/1.0\r\n\r\n")
        banner = s.recv(1024).decode("utf-8", errors="ignore").strip()
        s.close()
        # Return first meaningful line
        first_line = banner.split("\n")[0][:80]
        return first_line if first_line else None
    except Exception:
        return None


def scan_port(ip, port, results, timeout=0.8):
    """Scan a single port and record result."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        result = s.connect_ex((ip, port))
        s.close()
        if result == 0:
            service = COMMON_SERVICES.get(port, "Unknown")
            banner = grab_banner(ip, port)
            results.append({
                "port": port,
                "status": "OPEN",
                "service": service,
                "banner": banner
            })
    except Exception:
        pass


@app.route("/scan", methods=["POST"])
def scan():
    data = request.get_json()

    ip = data.get("ip", "").strip()
    start_port = int(data.get("start_port", 1))
    end_port = int(data.get("end_port", 1024))

    # --- Input Validation ---
    if not ip:
        return jsonify({"error": "IP address is required"}), 400

    if start_port < 1 or end_port > 65535 or start_port > end_port:
        return jsonify({"error": "Invalid port range (1–65535, start ≤ end)"}), 400

    if end_port - start_port > 2000:
        return jsonify({"error": "Port range too large. Max 2000 ports per scan."}), 400

    # --- Resolve hostname to IP ---
    try:
        resolved_ip = socket.gethostbyname(ip)
    except socket.gaierror:
        return jsonify({"error": f"Cannot resolve host: {ip}"}), 400

    # --- Threaded scan ---
    results = []
    threads = []
    start_time = time.time()

    for port in range(start_port, end_port + 1):
        t = threading.Thread(target=scan_port, args=(resolved_ip, port, results))
        threads.append(t)
        t.start()
        # Throttle: max 100 concurrent threads
        if len(threads) >= 100:
            for t in threads:
                t.join()
            threads = []

    for t in threads:
        t.join()

    elapsed = round(time.time() - start_time, 2)

    # Sort by port number
    results.sort(key=lambda x: x["port"])

    return jsonify({
        "target": ip,
        "resolved_ip": resolved_ip,
        "start_port": start_port,
        "end_port": end_port,
        "total_scanned": end_port - start_port + 1,
        "open_ports": results,
        "open_count": len(results),
        "elapsed_seconds": elapsed
    })


if __name__ == "__main__":
    print("\n  ██████╗██╗   ██╗██████╗ ███████╗██████╗ ██████╗  ██████╗ ██████╗ ████████╗")
    print("  ██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔═══██╗██╔══██╗╚══██╔══╝")
    print("  ██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝██████╔╝██║   ██║██████╔╝   ██║   ")
    print("  ██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗██╔═══╝ ██║   ██║██╔══██╗   ██║   ")
    print("  ╚██████╗   ██║   ██████╔╝███████╗██║  ██║██║     ╚██████╔╝██║  ██║   ██║   ")
    print("   ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝╚═╝      ╚═════╝ ╚═╝  ╚═╝   ╚═╝   ")
    print("\n  [*] CyberPort Scanner backend starting...")
    print("  [*] API running at http://127.0.0.1:5000")
    print("  [*] Open index.html in your browser to begin\n")
    app.run(debug=True, port=5000)