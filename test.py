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
pid = Popen(terminal+['pure','-i',ews])

#pid = Popen(['pure','-i',ews])

time.sleep(10)

url = 'http://localhost:8080/eval'
payload = {'code': 'let s="abc"'}
r = requests.post(url, data=payload)
print(r.text)
