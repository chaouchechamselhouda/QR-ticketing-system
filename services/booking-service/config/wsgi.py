def application(environ, start_response):
    start_response("200 OK", [("Content-Type", "text/plain")])
    return [b"Booking Service Stub is Running!\n"]