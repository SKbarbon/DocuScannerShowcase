from .api_handle import api_handle
from pyngrok import ngrok
from flask import Flask, send_from_directory
import socket, threading, time
from contextlib import closing


class BridgeServer:
    def __init__(self, app_class):
        self.app_class = app_class
        self.port = self.find_free_port()
        self.app = Flask("__main__")

        # Run NGrok
        http_tunnel = ngrok.connect(self.port, "http")
        self.public_url = http_tunnel.public_url

        # Data
        self.data = {
            "busy": False
        }



    def run (self):
        threading.Thread(target=self.__run, daemon=True).start()
    
    def __run (self):
        @self.app.route("/")
        def index ():
            return send_from_directory("templates", "booth_scan.html")

        api_handle(server_class=self, flask_app=self.app)
        self.app.run("0.0.0.0", port=self.port)

    def find_free_port(self):
        # Use 'with closing' to ensure the socket is closed automatically
        with closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as s:
            s.bind(('', 0)) # Bind to all interfaces with port 0 (OS chooses the port)
            # Optional: set SO_REUSEADDR to allow the port to be immediately reused
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            return s.getsockname()[1] # Return the port number assigned
