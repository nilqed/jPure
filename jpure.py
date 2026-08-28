# -*- coding: utf-8 -*-

from ipykernel.kernelbase import Kernel
from subprocess import Popen
import requests
import os


# interactive commands (handled by evalcmd)
icmd = ('bt', 'clear ', 'mem', 'save ', 'show ', 'completion_matches ',
        'help_matches ', 'help_index ')

# reserved keywords
reskwds = """
case   const      def     else       end     extern     if
infix  infixl     infixr  interface  let     namespace  nonfix
of     otherwise  outfix  postfix    prefix  private    public
then   type       using   when       with
"""

# macros & infix constructors
macros = """
__as__ __break__ __case__ __dir__ __eval__ __file__ 
__func__ __gensym__ __if__ __ifelse__ __lambda__ __list__ __locals__ 
__namespace__ __show__ __str__ 
__trace__ __type__ __when__ __with__
"""


# identifiers (code completion)             
pure_ids = reskwds.split() + macros.split() + []

# Find a free port 
def get_free_port():
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.bind(("",0))
        s.listen(1)
        port = s.getsockname()[1]
        s.close()
        return port

# Get new free port
htport=str(get_free_port())


# PID of EWS
pid=None 

baseurl = 'http://localhost:{0}'.format(htport)


class httpPure():
    """ HTTP <--> Pure communication """
    def __init__(self, url = baseurl + '/eval' ):
        # Store parameters
        self.url = url
        self.output = None
        
        
    def put(self, code):
        # POST request
        payload = {'code': code }
        r = requests.post(self.url, data=payload)
        self.output = r.text
        #r = requests.post(baseurl + '/evalcmd', data=payload)
        #self.output = r.json()['output']
        return(r)
        
    def putcmd(self, code):
        # POST request
        payload = {'code': code }
        r = requests.post(baseurl + '/cmd', data=payload)
        self.output = r.text
        return(r)
        


class Pure(Kernel):
    """ The kernel class """
    implementation = 'Pure/C'
    implementation_version = '1.0'
    language = 'pure'
    language_version = '0.7.1'
    language_info = {'name': 'pure',
                     'mimetype': 'text/plain',
                     'file_extension': '.pure'}
    banner = "Pure Jupyter Kernel (EWS :)"
    
    def __init__(self, **kwargs):
        Kernel.__init__(self, **kwargs)
        self.server = httpPure()


    def do_execute(self, code, silent, store_history=True, 
      user_expressions=None, allow_stdin=False):
          
        r = None
        
        if code.startswith(icmd):
            # send code to ews/cmd and get response
            r = self.server.putcmd(code)
        elif code.startswith('quit'):
            msg = "** Use the menu item: File/Close and Halt\n"
            stream_content = {'name': 'stdout', 'text': msg}
            self.send_response(self.iopub_socket, 'stream', stream_content)
        else:
            # send code to ews/eval and get response
            r = self.server.put(code) 
       
        if r and not silent:
            if r.ok and not self.server.output.startswith("JPURE-ERROR"):
              if self.server.output.lstrip().startswith('"$'):
                data = dict()
                texstr = self.server.output.lstrip().strip('"')
                texstr = texstr.replace('\\\\','\\')
                data['text/latex'] = texstr
                display = {'data':data, 'metadata':{}}
                self.send_response(self.iopub_socket, 'display_data', display)
              elif self.server.output.lstrip().startswith('$'):
                data = dict()
                texstr = self.server.output.lstrip()
                data['text/latex'] = texstr
                display = {'data':data, 'metadata':{}}
                self.send_response(self.iopub_socket, 'display_data', display)
              elif self.server.output.lstrip().startswith('"@HTML'):
                data = dict()
                htmlstr = self.server.output.lstrip().strip('"').lstrip('@HTML')
                data['text/html'] = htmlstr
                display = {'data':data, 'metadata':{}}
                self.send_response(self.iopub_socket, 'display_data', display)                
              else:    
                stdout = self.server.output
                stream_content = {'name': 'stdout', 'text': stdout}
                self.send_response(self.iopub_socket, 'stream', stream_content)
            else:
              stdout = self.server.output.lstrip("(JPURE-ERROR")
              stderr = {'name': 'stderr', 'text': stdout}
              self.send_response(self.iopub_socket, 'stream', stderr)

        return {'status': 'ok',
                'execution_count': self.execution_count,
                'payload': [],
                'user_expressions': {}}

    def get_identifier_part(self, code):
        admissible = "abcdefghijklmnopqrstuvwxyz_:0123456789"
        n = len(code)-1
        while n>=0 and code[n].lower() in admissible: n -= 1
        return code[n+1:]


    def do_complete(self, code, cursor_pos):
        code = code[:cursor_pos]
        token = self.get_identifier_part(code)
        start = cursor_pos - len(token)
        matches = [id for id in pure_ids if id.startswith(token)]
        r = self.server.putcmd('completion_matches ' + token)
        if r.ok:
            if not r.text.startswith('JPURE-ERROR'):
                matches = matches + r.text.split('\n')
        return {'matches': matches,
                'cursor_start': start,
                'cursor_end': cursor_pos,
                'metadata': dict(),
                'status': 'ok'}


    def do_inspect(self, code, cursor_pos, detail_level=0, *args, **kwargs):
        data = dict()
        code = code[:cursor_pos]
        token = self.get_identifier_part(code)
        r = self.server.putcmd('help_matches ' + token)
        msg = 'No data from Pure'
        if r.ok:
            if not r.text.startswith('JPURE-ERROR'):
                matches = r.text.split('\n')
            else:    
                return {'status' : 'ok', 'found' : False,
                        'data' :  {}, 'metadata' : {}}
            ## todo: help_index / show help_matches for the moment 
            msg = r.text
        return {'status' : 'ok', 'found' : True,
                'data' : {'text/plain' : msg}, 'metadata' : {}}



    def do_shutdown(self, restart):
        stopurl = baseurl + '/stop'
        try:
            r = self.server.putcmd("quit")
            requests.get(stopurl, params={})
            pid.terminate() 
        except:
            print("Go down anyway ...")
        return {'restart': False}
        

if __name__ == '__main__':
    
    from ipykernel.kernelapp import IPKernelApp
    
    path = os.path.dirname(os.path.abspath(__file__))
    
    ews = '{0}/ews.pure'.format(path)
    terminal = ['gnome-terminal', '--title=jPure', '--'] 
    
    pid = Popen(terminal+['pure','-i','-x',ews,htport])
    
    IPKernelApp.launch_instance(kernel_class=Pure)
