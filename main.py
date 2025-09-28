import requests
import json
import time

port=["23","22","21","19","18","5","4","15","32","33","25","26","27","14","12","13"]
url=""
circuit={}
for i in port:
    circuit[i]="0"


def fetch_port_status(url):
    try:
        response=requests.get(url)
        if response.status_code==200:
            data=response.json()
            for i in data:
                circuit[i["portno"]]=i["portvalue"]


    except Exception as e:
        print("something went wrong")
url="http://127.0.0.1:5000/showdata/vc28022004@gmail.com/Varun@143/storehouse/3010400"
if __name__=="__main__":
    while True:
        fetch_port_status(url)
        time.sleep(0.5)
        print(circuit)