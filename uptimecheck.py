#!/usr/bin/env python3
import argparse,json,sys,time,urllib.request,urllib.error
def classify(status,ms):
    if status is None:return "DOWN"
    if status>=500:return "SERVER ERROR"
    if status>=400:return "CLIENT ERROR"
    return "SLOW" if ms>3000 else "UP"
def check(url):
    if "://" not in url:url="https://"+url
    start=time.time()
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"UptimeChecker/1.0"})
        with urllib.request.urlopen(req,timeout=15) as r:status,final=r.status,r.geturl()
    except urllib.error.HTTPError as e:status,final=e.code,url
    except Exception as e:return {"url":url,"status":None,"state":"DOWN","error":str(e)}
    ms=round((time.time()-start)*1000);return {"url":final,"status":status,"response_ms":ms,"state":classify(status,ms)}
def main():
    a=argparse.ArgumentParser();a.add_argument("url");a.add_argument("--watch",type=int,default=1);a.add_argument("--interval",type=int,default=60);x=a.parse_args()
    for i in range(max(1,x.watch)):
        print(json.dumps(check(x.url)))
        if i+1<x.watch:time.sleep(x.interval)
    return 0
if __name__=="__main__":sys.exit(main())
