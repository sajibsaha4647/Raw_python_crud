from urllib.parse import parse_qs

class Request:
    def __init__(self,method,path,query="",body=""):
        self.method = method
        self.path = path
        self.query = {k:v[0] for k,v in parse_qs(query).items()}
        self.form = {k:v[0] for k,v in parse_qs(body).items()}
        self.params = {}

class Response:
    def __init__(self,body="",status = 200,header=None):
        self.body = body
        self.status = status
        self.header = header or {"Context-type":"text/html; charset=utf8"}

def html(body,status=200):
    return Response(body,status)

def redirect(locatoin):
    return Response("",303,{"Locatoin":locatoin})