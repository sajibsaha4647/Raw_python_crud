from urllib.parse import parse_qs

class Request:
    def __init__(self,method,path,query="",body=""):
        self.method = method
        self.path = path
        self.query = {k:v[0] for k,v in parse_qs(query).items()}
        self.form = {k:v[0] for k,v in parse_qs(body).items()}
        self.params = {}

class Response:
    def __init__(self,body="",status = 200,headers=None):
        self.body = body
        self.status = status
        self.headers = headers or {"Content-Type":"text/html; charset=utf-8"}

def html(body,status=200):
    return Response(body,status)

def redirect(location):
    return Response("",303,{"Location":location})