cat << 'EOF' > run_cgi.py
import http.server
import os
import subprocess
from urllib.parse import urlparse


class LocalCGIHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path.startswith("/cgi-bin/"):
            script_path = os.path.join(os.getcwd(), parsed.path.lstrip("/"))
            if not os.path.isfile(script_path):
                self.send_error(404, "CGI script not found")
                return

            env = os.environ.copy()
            env["QUERY_STRING"] = parsed.query
            env["REQUEST_METHOD"] = "GET"

            result = subprocess.run(
                [script_path],
                env=env,
                capture_output=True,
                text=True,
            )

            if result.returncode != 0:
                self.send_error(500, result.stderr or "CGI execution failed")
                return

            raw_output = result.stdout
            if "\r\n\r\n" in raw_output:
                header_block, body = raw_output.split("\r\n\r\n", 1)
            elif "\n\n" in raw_output:
                header_block, body = raw_output.split("\n\n", 1)
            else:
                header_block, body = "Content-Type: text/html; charset=utf-8", raw_output

            self.send_response(200)
            for line in header_block.splitlines():
                if ":" in line:
                    key, value = line.split(":", 1)
                    self.send_header(key.strip(), value.strip())
            self.end_headers()
            self.wfile.write(body.encode("utf-8"))
        else:
            super().do_GET()


if __name__ == "__main__":
    server = http.server.HTTPServer(("localhost", 8000), LocalCGIHandler)
    print("Serving CGI on http://localhost:8000")
    server.serve_forever()
EOF