import webview
import sys
import os

def get_base_path():
    """ Determines the absolute path to the directory where the app is executing """
    if getattr(sys, 'frozen', False):
        # Running inside the compiled PyInstaller standalone executable environment
        return os.path.dirname(sys.executable)
    else:
        # Running standard via regular development environment python script
        return os.path.dirname(os.path.abspath(__file__))

def start_app():
    base_dir = get_base_path()
    html_file_path = os.path.join(base_dir, "map.html")
    
    # Critical Check: Verify files are placed in folder before loading empty frame
    if not os.path.exists(html_file_path):
        print(f"Error: Essential component missing! 'map.html' must stay in same folder.")
        sys.exit(1)

    # Launch desktop application GUI frame wrapper
    webview.create_window(
        title="PTFS Tactical Map Station",
        url=html_file_path,
        width=1280,
        height=800,
        resizable=True,
        text_select=False,
        zoomable=False
    )
    webview.start()

if __name__ == '__main__':
    start_app()