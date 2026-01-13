from http.server import HTTPServer, BaseHTTPRequestHandler
#this is basically... all the BaseHTTPRequestHandler which is built into the library
class Serv(BaseHTTPRequestHandler):
#this class holds our server. We are inheriting the methods from the handler
    def do_GET(self):
#DO_GET is built into the class we are inheriting from
#it runs when we receive a get request
#anytime you... or I open a link to the site hosted locally WE ARE SENDING a request to the server
        if self.path == '/':
            self.path = '/index.html'
        try:
            file_to_open = open(self.path[1:]).read()
            self.send_response(200)
        except:
            file_to_open = "File not found"
            self.send_response(404)
        self.end_headers()
        self.wfile.write(bytes(file_to_open, 'utf-8'))
#everything else will function properly.... IF the user accesses the proper file that exists within the codebase, if it does not exist it will erorr `

httpd = HTTPServer(('localhost', 8080), Serv)
httpd.serve_forever()
