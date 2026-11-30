
# SmartRoom — TCP & UDP Monitoring System

## Project Overview
SmartRoom is a simple smart-home monitoring and control
application developed for Computer Networks Assignment 4.

The system simulates temperature and humidity sensors
and allows users to control a virtual fan and set a
temperature alert threshold.

## Main Features
- Real-time temperature and humidity monitoring
- Fan ON/OFF control
- Adjustable temperature alert
- TCP and UDP communication activity logs
- Web-based dashboard

## Network Protocols

### UDP — Port 5001
Simulated sensors transmit temperature and humidity
readings to the server every 2 seconds using UDP sockets.

### TCP — Port 5002
The application uses TCP sockets to send fan control
commands and temperature threshold settings.
The server processes each command and sends a response.

### HTTP — Port 8000
The dashboard communicates with a local Python HTTP
server, which interacts with the TCP and UDP backend.

## Requirements
- Python 3.10 or newer
- A modern web browser
- No third-party Python packages required

## How to Run

1. Download or clone this repository.
2. Open the SmartRoom folder in a terminal.
3. Run:

   python3 app.py

4. Open this address in your browser:

   http://127.0.0.1:8000/

5. Test the fan controls and temperature alert.

To stop the server, press Control + C.

## Note
All sensor readings and devices are simulated.
TCP and UDP communication uses real Python sockets
on the local computer (127.0.0.1).

## Development
This project was developed with AI assistance for
planning, implementation, debugging, and testing.
