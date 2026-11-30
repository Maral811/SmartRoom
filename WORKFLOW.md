# SmartRoom – Development Workflow

## 1. Project Selection and Planning

For Assignment 4, I selected SmartRoom, a room monitoring and control system using TCP and UDP. I wanted to create a practical application that demonstrates how two different communication protocols can be used together.

I planned the main features around real-time temperature and humidity monitoring, fan control, and temperature alerts with AI asisstant help. I also considered how to keep the system simple enough to run locally without additional hardware.

## 2. System Design

The application uses Python for the backend and HTML, CSS, and JavaScript for the dashboard.

The system uses two communication methods:

- **UDP:** Transmits simulated temperature and humidity readings every two seconds.
- **TCP:** Handles fan ON/OFF commands and temperature threshold settings.

I worked through the project structure and used ChatGPT to help develop the socket communication and connect the backend with the dashboard.

## 3. Implementation

I set up the project in VS Code and developed it in stages, beginning with UDP communication, followed by TCP commands and the web interface.

I used AI assistance for code implementation and technical suggestions. After adding each part, I ran the program locally and checked its behavior before continuing.

## 4. Testing and Debugging

I tested UDP communication by checking the sensor readings in the terminal. For TCP, I used a separate client connection to send commands and verify the server's responses.

I also encountered a connection error and an issue with the dashboard URL during testing. I investigated these problems with ChatGPT's help and tested the solutions.

After connecting the dashboard, I verified the fan controls, temperature alerts, and network activity logs.

## 5. Final Outcome

The finished application demonstrates real TCP and UDP socket communication through a web-based room monitoring system.

This project gave me practical experience with socket programming, client-server communication, and integrating a Python backend with a web interface. AI was part of the development and debugging process, while I selected the project, set up the environment, carried out the tests, and verified the final functionality.
## 6. AI-Assisted Code Review

After completing the application, I used GitHub Copilot
in VS Code to review the project and run additional checks.

The agent inspected the Python backend, dashboard, and
documentation. It tested TCP and UDP communication,
checked the HTTP endpoints, and identified a few
possible improvements related to error handling.

The review confirmed that the main application features
were functioning correctly.