# ⚡ CyberPort Scanner

**A Python-based network reconnaissance and TCP port scanning tool with a cyberpunk-inspired interface.**

CyberPort Scanner is a web-based port scanner that helps users identify open TCP ports on a target IP address or hostname. It detects commonly associated services, attempts basic banner grabbing, and displays scan results through an interactive terminal-style interface.

Built using Python, Flask, sockets, and JavaScript, the project combines networking fundamentals with a visually engaging web interface.

## ✨ Features

### 🌐 Port Scanning
- Scan a target using an IP address or hostname.
- Specify a custom starting and ending port.
- Scan TCP ports using socket connections.
- Identify open ports based on connection responses.
- Resolve hostnames into IP addresses.
- Scan up to 2,001 ports per request.

### 🔍 Service Detection
- Identify commonly associated services using port numbers.
- Recognize services such as:
  - FTP
  - SSH
  - Telnet
  - SMTP
  - DNS
  - HTTP and HTTPS
  - POP3 and IMAP
  - SMB
  - MySQL
  - PostgreSQL
  - MongoDB
  - Redis
  - RDP
  - VNC
- Display `Unknown` when a port does not match the predefined service list.

### 🏷️ Banner Grabbing
- Attempts to retrieve service banners from open ports.
- Sends a basic HTTP HEAD request to selected web ports.
- Displays available banner information alongside port results.
- Helps provide additional context about detected services.

### ⚡ Multithreaded Scanning
- Uses Python threading to scan multiple ports concurrently.
- Limits scanning to batches of up to 100 threads.
- Uses socket timeouts to avoid waiting indefinitely for connections.
- Sorts scan results by port number.

### 💻 Cyberpunk Terminal Interface
- Dark cyberpunk-inspired interface.
- Neon green, blue, and red visual elements.
- Animated background grid and scanline effects.
- Terminal-style scanning logs.
- Animated progress indicator.
- Scan status and error notifications.

### 📊 Scan Results
- Displays the target hostname or IP address.
- Shows the resolved IP address.
- Displays the total number of ports scanned.
- Shows the number of open ports.
- Displays scan duration.
- Presents detected ports, services, statuses, and banners in a results table.

### 🛡️ Input Validation
- Validates the target input.
- Checks the requested port range.
- Restricts port numbers to the valid TCP range of 1–65535.
- Limits the maximum scan range.
- Handles hostname resolution errors.
- Displays useful error messages when a scan fails.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application and API |
| Flask-CORS | Cross-origin resource sharing support |
| Socket | TCP connections and port scanning |
| Threading | Concurrent port scanning |
| Time | Scan duration measurement |
| HTML5 | Web interface structure |
| CSS3 | Styling and animations |
| JavaScript | API requests, terminal logs, and result rendering |

## 📂 Project Structure

```text
cyberport_scanner/
│
├── app.py                  # Flask backend and scanning logic
│
├── requirements.txt        # Python dependencies
│
├── templates/
│   └── index.html          # Scanner web interface
│
├── static/
│   └── favicon.ico         # Application favicon
│
└── README.md               # Project documentation
```

## 🚀 Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.9 or higher
- pip
- Git
- A modern web browser

### 1. Clone the Repository

```bash
git clone https://github.com/Durva9/cyberport_scanner.git
```

### 2. Navigate to the Project Directory

```bash
cd cyberport_scanner
```

### 3. Create a Virtual Environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

The project uses:

```text
Flask==3.0.0
flask-cors==4.0.0
```

### 5. Start the Application

```bash
python app.py
```

The Flask development server starts at:

```text
http://127.0.0.1:5000
```

### 6. Open CyberPort Scanner

Visit the following address in your browser:

```text
http://127.0.0.1:5000
```

The scanner interface will load, allowing you to enter a target and configure the port range.

## 📖 How to Use

1. Start the Flask backend using `python app.py`.
2. Open `http://127.0.0.1:5000` in your browser.
3. Enter the target IP address or hostname.
4. Specify the starting port.
5. Specify the ending port.
6. Click **INITIALIZE SCAN**.
7. Wait for the scan to complete.
8. Review the terminal output and detected open ports.
9. Examine the service names and available banner information.

### Example Scan Configuration

| Setting | Example |
|---|---|
| Target | `127.0.0.1` |
| Starting Port | `1` |
| Ending Port | `1024` |
| Protocol | TCP |

The example scans the local machine's first 1,024 TCP ports.

## 🔌 API Reference

CyberPort Scanner provides a Flask API endpoint for performing scans.

### POST `/scan`

Accepts a JSON request containing the target and port range.

**Request:**

```json
{
  "ip": "127.0.0.1",
  "start_port": 1,
  "end_port": 1024
}
```

**Successful Response:**

```json
{
  "target": "127.0.0.1",
  "resolved_ip": "127.0.0.1",
  "start_port": 1,
  "end_port": 1024,
  "total_scanned": 1024,
  "open_ports": [
    {
      "port": 80,
      "status": "OPEN",
      "service": "HTTP",
      "banner": "HTTP/1.0 200 OK"
    }
  ],
  "open_count": 1,
  "elapsed_seconds": 2.5
}
```

The example response illustrates the API structure; actual results depend on the target system.

**Error Handling:**

The API returns JSON error messages for situations such as:

- Missing target address.
- Invalid port range.
- Port range exceeding the allowed limit.
- Hostname resolution failure.

## ⚙️ How It Works

1. **Target Input:** The user enters an IP address or hostname and selects a port range.
2. **Hostname Resolution:** Python's socket module resolves the target hostname.
3. **TCP Connection:** The scanner attempts TCP connections to individual ports.
4. **Port Identification:** Successful connections are recorded as open ports.
5. **Service Mapping:** Port numbers are matched against a predefined service dictionary.
6. **Banner Grabbing:** The scanner attempts to retrieve basic service information.
7. **Result Processing:** Results are sorted and returned through the Flask API.
8. **Frontend Display:** JavaScript displays the results in the terminal and results table.

## 🔐 Security and Responsible Usage

CyberPort Scanner is intended for educational purposes, authorized network testing, and cybersecurity learning.

**Important guidelines:**

- Only scan systems and networks you own or have explicit permission to test.
- Do not scan public IP addresses or third-party infrastructure without authorization.
- Be aware that port scanning may trigger intrusion detection systems, firewalls, or security alerts.
- Run scans in controlled lab environments when learning networking concepts.
- Use the tool as a basic reconnaissance utility, not as a complete security assessment solution.

## ⚠️ Current Limitations

- Supports TCP connection scanning, not UDP scanning.
- Service identification is based primarily on predefined port mappings.
- Banner grabbing is basic and may not work with every service.
- Does not perform vulnerability detection.
- Does not identify operating systems.
- Does not provide advanced service fingerprinting.
- The progress indicator and some terminal scanning messages are simulated; actual results come from the backend scan.
- Flask debug mode is enabled in the current development configuration and should be disabled before deployment.

## 🔮 Future Enhancements

Potential improvements include:

- UDP port scanning.
- Advanced service fingerprinting.
- SSL/TLS certificate inspection.
- Operating system detection.
- Export scan results to JSON, CSV, or PDF.
- Scan history and comparison.
- Configurable connection timeouts.
- Improved scan progress based on actual backend events.
- Network range scanning with appropriate authorization.
- Authentication and access controls.
- Deployment-ready production configuration.

## 🎯 Learning Objectives

This project demonstrates practical implementation of:

- Python socket programming.
- TCP networking fundamentals.
- Port scanning techniques.
- Multithreading and concurrency.
- Hostname and IP resolution.
- Basic banner grabbing.
- Flask API development.
- Frontend and backend integration.
- Asynchronous JavaScript requests.
- Input validation and error handling.
- Network reconnaissance concepts.


⭐ If you find this project useful, consider giving the repository a star!
