"""
Shift Handover App Launcher
Entry point for Windows .exe that starts server and opens browser
"""
import sys
import os
import threading
import time
import webbrowser
from pathlib import Path


def setup_environment():
    """Configure environment for frozen executable"""
    if getattr(sys, 'frozen', False):
        # Running as compiled executable
        base_path = sys._MEIPASS

        # Set GTK paths for WeasyPrint
        gtk_path = os.path.join(base_path, 'gtk3_runtime')
        if os.path.exists(gtk_path):
            gtk_bin = os.path.join(gtk_path, 'bin')
            os.environ['PATH'] = gtk_bin + os.pathsep + os.environ.get('PATH', '')
            os.environ['FONTCONFIG_PATH'] = os.path.join(gtk_path, 'etc', 'fonts')
            os.environ['GI_TYPELIB_PATH'] = os.path.join(gtk_path, 'lib', 'girepository-1.0')

        # Set data directory to exe location (writable)
        exe_dir = os.path.dirname(sys.executable)
        os.environ['APP_DATA_DIR'] = os.path.join(exe_dir, 'data')

        print(f"Running from: {exe_dir}")
        print(f"Data directory: {os.environ['APP_DATA_DIR']}")


def wait_for_server(host='127.0.0.1', port=8000, timeout=30):
    """Wait for server to be ready by polling health endpoint"""
    import requests

    start_time = time.time()
    print("Waiting for server to start...", end='', flush=True)

    while time.time() - start_time < timeout:
        try:
            response = requests.get(
                f'http://{host}:{port}/api/health',
                timeout=1
            )
            if response.status_code == 200:
                print(" Ready!")
                return True
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            pass

        print(".", end='', flush=True)
        time.sleep(0.5)

    print(" Timeout!")
    return False


def run_server():
    """Run FastAPI server in background thread"""
    try:
        import uvicorn
        from backend.main import app

        # Run server with minimal logging
        uvicorn.run(
            app,
            host='127.0.0.1',
            port=8000,
            log_level='warning',
            access_log=False
        )
    except Exception as e:
        print(f"ERROR starting server: {e}")
        import traceback
        traceback.print_exc()


def main():
    """Main entry point"""
    print("=" * 50)
    print("  Shift Handover PDF Generator")
    print("=" * 50)
    print()

    # Setup environment
    setup_environment()

    # Start server in background thread
    print("Starting server...")
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()

    # Wait for server to be ready
    if not wait_for_server():
        print()
        print("ERROR: Server failed to start within 30 seconds")
        print("Please check that port 8000 is not already in use")
        input("Press Enter to exit...")
        return 1

    # Open browser
    print("Opening browser...")
    url = 'http://127.0.0.1:8000'

    try:
        webbrowser.open(url)
        print()
        print("Application is running!")
        print(f"URL: {url}")
        print()
        print("=" * 50)
        print("  Press Ctrl+C to stop the application")
        print("=" * 50)
        print()
    except Exception as e:
        print(f"Could not open browser automatically: {e}")
        print(f"Please open your browser manually and navigate to: {url}")
        print()

    # Keep application running
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print()
        print("Shutting down...")
        return 0


if __name__ == '__main__':
    sys.exit(main() or 0)
