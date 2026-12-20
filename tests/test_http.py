import http.client
import json
import tempfile
import threading
import unittest
from pathlib import Path
from http.server import ThreadingHTTPServer
import app

class QuietHandler(app.Handler):
    def log_message(self,*args):
        pass

class HttpTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory()
        cls.old_db=app.DB
        app.DB=Path(cls.temp.name)/'test.sqlite3'
        cls.server=ThreadingHTTPServer(('127.0.0.1',0),QuietHandler)
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True)
        cls.thread.start()
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()
        app.DB=cls.old_db
        cls.temp.cleanup()
    def request(self,method,path,data=None,cookie=None,origin=None):
        headers={}
        if cookie: headers['Cookie']=cookie
        if origin: headers['Origin']=origin
        if data is not None: headers['Content-Type']='application/json'
        c=http.client.HTTPConnection('127.0.0.1',self.server.server_port,timeout=10)
        try:
            c.request(method,path,json.dumps(data) if data is not None else None,headers)
            r=c.getresponse()
            return r.status,dict(r.getheaders()),r.read()
        finally: c.close()
    def test_workflow(self):
        status,h,body=self.request('GET','/')
        self.assertEqual(status,200)
        self.assertIn(b'Software Performance Studio',body)
        self.assertIn('Content-Security-Policy',h)
        cookie=h['Set-Cookie'].split(';')[0]
        self.assertIn('HttpOnly',h['Set-Cookie'])
        status,_,body=self.request('POST','/api/run',{'ticks':4},cookie)
        self.assertEqual(status,200)
        self.assertEqual(len(json.loads(body)['timeline']),4)
        _,_,body=self.request('GET','/api/history',cookie=cookie)
        ident=json.loads(body)[0]['id']
        path=f'/api/history/{ident}'
        self.assertEqual(self.request('GET',path,cookie=cookie)[0],200)
        self.assertEqual(self.request('GET',path)[0],404)
        self.assertEqual(self.request('DELETE',path)[0],404)
        self.assertEqual(self.request('POST','/api/run',{},cookie,'https://evil.invalid')[0],403)
        self.assertEqual(self.request('POST','/api/run',{'ticks':0},cookie)[0],400)
        self.assertEqual(self.request('POST','/api/compare',{'ticks':4},cookie)[0],200)
        self.assertEqual(self.request('DELETE',path,cookie=cookie)[0],200)
        self.assertEqual(self.request('GET',path,cookie=cookie)[0],404)
    def test_assets(self):
        for path in ('/app.js','/style.css'):
            self.assertEqual(self.request('GET',path)[0],200)
        self.assertEqual(self.request('GET','/../app.py')[0],404)
