import http.server, os, sys
ROOT=sys.argv[1]; os.chdir(ROOT)
class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        p=self.translate_path(self.path.split("?")[0])
        if not os.path.exists(p) or os.path.isdir(p) and not os.path.exists(os.path.join(p,"index.html")):
            self.path="/index.html"
        return super().do_GET()
    def log_message(self,*a): pass
http.server.ThreadingHTTPServer(("127.0.0.1",3000),H).serve_forever()
