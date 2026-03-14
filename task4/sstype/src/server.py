import tornado.template
import tornado.ioloop
import tornado.web
import os
import html

TEMPLATE = open(os.path.join(os.path.dirname(__file__)) + "/public/index.html", 'r').readlines()

tmpl = ''
for t in TEMPLATE:
    	tmpl += t

SAFE_TEMPLATE = tmpl.replace("NAMEHERE", "{{ name }}")

class MainHandler(tornado.web.RequestHandler):

    def get(self):
        name = self.get_argument('name', '')
        safe_name = html.escape(name)
        t = tornado.template.Template(SAFE_TEMPLATE)
        self.write(t.generate(name=safe_name))

application = tornado.web.Application([
    (r"/", MainHandler),
    (r"/images/(.*)",tornado.web.StaticFileHandler, {"path": os.path.join(os.path.dirname(__file__)) + "/images/"},),
], debug=False)

if __name__ == '__main__':
    application.listen(10001)
    tornado.ioloop.IOLoop.instance().start()