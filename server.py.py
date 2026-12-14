import http.server, socketserver, socket, webbrowser, os

PORT = 8000
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def ip_locale():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))  # aucun paquet n'est envoyé, sert à trouver l'IP
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("0.0.0.0", PORT), http.server.SimpleHTTPRequestHandler) as httpd:
    print(f"Sur cet ordinateur : http://localhost:{PORT}/index.html")
    print(f"Sur le réseau local : http://{ip_locale()}:{PORT}/index.html")
    webbrowser.open(f"http://localhost:{PORT}/index.html")
    httpd.serve_forever()