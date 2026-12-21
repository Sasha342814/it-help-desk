"""The API container: turns HTTP requests into calls of the business rules."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

import db as database
import tickets

STATUS = {tickets.Invalid: 400, tickets.Forbidden: 403, tickets.NotFound: 404, tickets.Conflict: 409}


class Handler(BaseHTTPRequestHandler):
    def reply(self, code, body):
        data = json.dumps(body, ensure_ascii=False, indent=2).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        if self.path != "/tickets":
            return self.reply(404, {"error": "no such address"})
        try:
            length = int(self.headers.get("Content-Length", 0))
            if not 0 < length <= 100_000:
                raise ValueError
            body = json.loads(self.rfile.read(length))
            if not isinstance(body, dict):
                raise ValueError
        except ValueError:
            return self.reply(400, {"error": "the body must be a JSON object"})
        try:
            ticket = tickets.submit(
                self.server.db, body.get("employeeId"), body.get("categoryId"), body.get("title"),
                body.get("description"), body.get("priority", "Medium"), body.get("equipmentId"))
        except tickets.Refused as refusal:
            answer = {"error": str(refusal)}
            if refusal.existing:
                answer["existing"] = refusal.existing
            return self.reply(STATUS[type(refusal)], answer)
        self.reply(201, ticket)

    def do_GET(self):
        prefix, _, number = self.path.rpartition("/")
        if prefix != "/tickets" or not number.isdecimal() or len(number) > 18:
            return self.reply(404, {"error": "no such address"})
        try:
            self.reply(200, tickets.get(self.server.db, int(number)))
        except tickets.NotFound as refusal:
            self.reply(404, {"error": str(refusal)})


def make_server(path="helpdesk.db", port=8000):
    server = HTTPServer(("127.0.0.1", port), Handler)  # one request at a time
    server.db = database.connect(path)
    return server


if __name__ == "__main__":
    server = make_server(os.environ.get("HELPDESK_DB", "helpdesk.db"))
    print("IT Help Desk API on http://localhost:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        server.db.close()
