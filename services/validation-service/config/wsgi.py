def application(environ, start_response):
    start_response("200 OK", [("Content-Type", "text/plain")])
    return [b"Validation Service Stub is Running!\n"]