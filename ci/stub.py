import json
from http.server import BaseHTTPRequestHandler, HTTPServer

BODY = open("/stub/change-cost.json", "rb").read()

class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        self.rfile.read(n)
        # Argo CD's proxy drops Authorization and Cookie; log what it forwards.
        print(json.dumps({"call": "POST " + self.path,
                          "app": self.headers.get("Argocd-Application-Name"),
                          "project": self.headers.get("Argocd-Project-Name"),
                          "authorization": self.headers.get("Authorization"),
                          "cookie": self.headers.get("Cookie")}), flush=True)
        if self.path == "/api/cost-analysis/redis/change-cost":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(BODY)
        else:
            self.send_response(404)
            self.end_headers()

HTTPServer(("0.0.0.0", 8080), H).serve_forever()
