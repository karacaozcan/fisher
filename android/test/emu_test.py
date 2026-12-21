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
print('INFO',ev("JSON.stringify({ver:(document.body.innerText.match(/sürüm \\d+[^\\n]*/)||[''])[0],ua:navigator.userAgent,bridge:!!window.BluehookAndroid,bshare:typeof (window.BluehookAndroid&&BluehookAndroid.share),bver:window.BluehookAndroid&&BluehookAndroid.ver?BluehookAndroid.ver():'-',navShare:typeof navigator.share,src:String(navigator.share).slice(0,80),canShare:typeof navigator.canShare})"))
shot('0_app');print('TOP0',top())
r=ev("Promise.race([navigator.share({text:'Bluehook test'}).then(()=>'resolved',e=>'rejected:'+e.name+':'+e.message),new Promise(r=>setTimeout(()=>r('timeout'),5000))])",True);print('TEXT SHARE ->',r)
time.sleep(3);print('TOP1',top());shot('1_text_share')
sh("adb shell input keyevent 4");time.sleep(2)
r=ev("(async()=>{S.tab!=='map'&&showTab('map');S.pt={lat:36.85,lon:30.6};S.ptData=null;try{await Promise.race([sharePoint(),new Promise(r=>setTimeout(r,15000))]);return 'called'}catch(e){return 'err '+e}})()",True);print('MAP SHARE ->',r)
time.sleep(4);print('TOP2',top());shot('2_map_share')
sh("adb shell input keyevent 4");time.sleep(2)
r=ev("(async()=>{const c=document.createElement('canvas');c.width=40;c.height=40;const bl=await new Promise(r=>c.toBlob(r,'image/jpeg'));return Promise.race([navigator.share({files:[new File([bl],'av-1.jpg',{type:'image/jpeg'})],text:'🎣 Bluehook'}).then(()=>'resolved',e=>'rejected:'+e.name),new Promise(r=>setTimeout(()=>r('timeout'),5000))])})()",True);print('IMG SHARE ->',r)
time.sleep(3);print('TOP3',top());shot('3_img_share')
sh("adb shell input keyevent 4");time.sleep(2)
print('BACKFN',ev("typeof bhBackNative"))
