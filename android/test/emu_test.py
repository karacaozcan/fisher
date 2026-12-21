import json,subprocess,time,urllib.request,websocket,os
def sh(c):
    r=subprocess.run(c,shell=True,capture_output=True,text=True);return (r.stdout+r.stderr).strip()
def top():
    o=sh("adb shell dumpsys activity activities | grep -E 'topResumedActivity|mResumedActivity' | head -2");return o
def shot(n):
    sh("adb exec-out screencap -p > shots/%s.png"%n)
os.makedirs('shots',exist_ok=True)
pid=sh("adb shell pidof app.bluehook.deneme");print('PID',pid)
print(sh("adb forward tcp:9222 localabstract:webview_devtools_remote_%s"%pid))
time.sleep(2)
tabs=json.load(urllib.request.urlopen('http://127.0.0.1:9222/json'))
print('TABS',[(t.get('url'),t.get('type')) for t in tabs])
ws=websocket.create_connection([t for t in tabs if t.get('type')=='page'][0]['webSocketDebuggerUrl'],timeout=60,suppress_origin=True)
n=[0]
def ev(expr,aw=False):
    n[0]+=1;ws.send(json.dumps({'id':n[0],'method':'Runtime.evaluate','params':{'expression':expr,'awaitPromise':aw,'userGesture':True,'returnByValue':True}}))
    while True:
        m=json.loads(ws.recv())
        if m.get('id')==n[0]:return m.get('result',{}).get('result',{}).get('value',m)
def cdp(method,params={}):
    n[0]+=1;ws.send(json.dumps({'id':n[0],'method':method,'params':params}))
    while True:
        m=json.loads(ws.recv())
        if m.get('id')==n[0]:return m
def chooser(tag):
    time.sleep(4);t=top();print(tag,'CHOOSER' if ('Chooser' in t or 'Resolver' in t) else 'NO-CHOOSER',t[:160]);shot(tag);sh("adb shell input keyevent 4");time.sleep(2)
print('INFO',ev("JSON.stringify({ver:(document.body.innerHTML.match(/sürüm \\d+ · DENEME/)||[''])[0],bver:window.BluehookAndroid&&BluehookAndroid.ver?BluehookAndroid.ver():'-',navShare:typeof navigator.share,ours:String(navigator.share).indexOf('A.share')>0,hook:typeof window.__bhT})"))
print('MAP',ev("(()=>{__bhT.S.pt={lat:36.85,lon:30.6};__bhT.sharePoint();return 'ok'})()"));time.sleep(8);chooser('C1_map')
print('CARD',ev("(()=>{const c=document.createElement('canvas');c.width=300;c.height=200;const g=c.getContext('2d');g.fillStyle='#3a7';g.fillRect(0,0,300,200);__bhT.shareCatch({id:'t1',fish:'Levrek',len:45,date:'21.12.2026',time:'06:40',lat:36.84,lon:30.62,photo:c.toDataURL('image/jpeg')},true);return 'ok'})()"));chooser('C2_card')
# tarayıcının kendi (çalışmayan) paylaşımı varmış gibi
cdp('Page.enable');cdp('Page.addScriptToEvaluateOnNewDocument',{'source':"Navigator.prototype.share=function(){window.__nat=1;return new Promise(()=>{})};Navigator.prototype.canShare=function(){return true};"});cdp('Page.reload',{'ignoreCache':True});time.sleep(25)
print('INFO2',ev("JSON.stringify({ours:String(navigator.share).indexOf('A.share')>0,hook:typeof window.__bhT})"))
print('MAP2',ev("(()=>{__bhT.S.pt={lat:36.85,lon:30.6};__bhT.sharePoint();return 'ok'})()"));time.sleep(8);chooser('C3_map_native')
print('NAT',ev("window.__nat||0"))
print('BACKFN',ev("typeof bhBackNative"))
