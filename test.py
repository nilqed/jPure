from subprocess import Popen
import os
import requests
import time


def check_server_status(url):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return True
        else:
            return False
    except requests.exceptions.RequestException as e:
        return f"Error: {e}"

#print(check_server_status(url))

path = os.path.dirname(os.path.abspath(__file__))
ews = '{0}/ews.pure'.format(path)

terminal = ['gnome-terminal', '--title=jPure', '--']
pid = Popen(terminal+['pure','-i','-x',ews,8080])

#pid = Popen(['pure','-i','-x',ews,8080])

time.sleep(10)

#####
url = 'http://localhost:8080/eval'

payload = {'code': 'let s="abc"'}
r = requests.post(url, data=payload)
print(r.text)


####
url = 'http://localhost:8080/cmd'

payload = {'code': 'completion_matches ' + 'big'}
r = requests.post(url, data=payload)
print("completion_matches\n"+r.text)
print(r.text.split())

payload = {'code': 'help_matches ' + 'bigint'}
r = requests.post(url, data=payload)
print("help_matches\n"+r.text)
print(r.text.split())

payload = {'code': 'help_index ' + 'int'}
r = requests.post(url, data=payload)
print("help_index\n"+r.text)

docurl = 'https://agraef.github.io/pure-docs/'

if r.ok:
    l=r.text.strip().split('docs/')[1]
    rr = requests.get(docurl+l)
    print(rr.text)
    
    



