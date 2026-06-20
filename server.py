import http.server
mimetypes = http.server.SimpleHTTPRequestHandler.extensions_map
mimetypes.update({'.mov': 'video/quicktime', '.MOV': 'video/quicktime', '.mp4': 'video/mp4', '.MP4': 'video/mp4'})
http.server.SimpleHTTPRequestHandler.extensions_map = mimetypes
http.server.HTTPServer(('', 8080), http.server.SimpleHTTPRequestHandler).serve_forever()
