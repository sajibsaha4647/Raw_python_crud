import re 
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

import config 
from core.http import Request, Response

class Router:
    def __init__(self):
        self.routes = []


    def add(self, method, pattern, handler):
        regex =  regex = "^" + re.sub(r"\{(\w+)\}", r"(?P<\1>[^/]+)", pattern) + "$"
        self.routes.append(method,re.compile(regex),handler)

    def get(self, pattern, handler):
        self.add("GET",pattern,handler)

    def post(self,pattern,handler):
        self.add("POST",pattern, handler)

    def dispatch(self,request):
        for method, regex, handler in self.routes:
            match = regex.match(request.path)
            if match and method == request.method:
                request.params = match.groupdict()
                return handler(request)
        
        return Response("<h1>404 Not Found</h1>",404)

    def run(router):
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                self._handle()

            def do_POST(self):
                self._handle()

            def _handle(self):
                url = urlparse(self.path)
                length = int(self.headers.get("Content-Length") or 0)
                body  = self.rfile.read(length).decode("utf-8") if length else ""
                request = Request(self.command,url.path, url.query,body)
                try:
                    response = router.dispatch(request)
                except Exception:
                    traceback.print_exc()
                    responses = Response("<h1>500 Internal server error</h1>",500)


                data = response.body.encode("utf-8")
                self.send_response(responses.status)
                for key , value in response.header.items():
                    self.send_header(key,value)
                self.send_header("Content-Length",str(len(data)))
                self.end_headers()
                self.wfile.write(data)


                server = ThreadingHTTPServer((config.HOST, config.PORT), Handler)
                print(f"Server running at http://{config.HOST}:{config.PORT}")

                try:
                    server.serve_forever()
                except KeyboardInterrupt:
                    print("\nStopping server...")
                    server.server_close()