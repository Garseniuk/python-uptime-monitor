# Website Uptime Monitor

A simple yet powerful Python script for monitoring the uptime of any website. The script periodically sends a request to a specified URL and logs the response status to both the console and a log file.

## Features

*   **Cyclic Monitoring:** Checks the website status at regular, user-defined intervals.
*   **Robust Error Handling:** Gracefully handles common network errors (e.g., connection issues) and HTTP error statuses (e.g., 404 Not Found, 500 Internal Server Error).
*   **Professional Logging:** Uses Python's built-in `logging` module to output formatted logs (with timestamp, level, and message) to the console and a `monitor.log` file.
*   **Easy Configuration:** Simply change two variables in the `monitor.py` file to monitor any website at any frequency.

## Technologies Used

*   **Language:** Python 3
*   **Libraries:** `requests` (for making HTTP requests)
*   **Tools:** Python Virtual Environment (`venv`)

## How to Run

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Garseniuk/python-uptime-monitor.git
    cd python-uptime-monitor
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate
    
    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **(Optional) Configure the script:**
    Open the `monitor.py` file and modify the `URL_TO_MONITOR` and `DELAY_SECONDS` variables to suit your needs.

5.  **Run the monitor:**
    ```bash
    python monitor.py
    ```
    The script will run in a loop. To stop it, press `Ctrl + C`. Logs will be displayed in the console and saved to the `monitor.log` file.