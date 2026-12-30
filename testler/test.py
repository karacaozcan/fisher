"""Bluehook otomatik test.

deneme/ klasöründeki uygulamayı telefon boyutunda bir tarayıcıda açar ve ana
işleri dener. Hava verisi sahte ve sabittir: test Open-Meteo hakkını harcamaz,
gerçek sunucuya hiçbir şey yazmaz, internet kesintisinden etkilenmez.

Kullanım:  python testler/test.py [klasör]      (varsayılan: deneme)
"""
import functools, http.server, json, math, os, re, sys, threading, traceback
from datetime import datetime, timedelta
from urllib.parse import parse_qs, urlparse
from zoneinfo import ZoneInfo
from playwright.sync_api import sync_playwright

KOK = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'deneme')
SHOTS = os.path.abspath('test-ekranlari')
TZ = ZoneInfo('Europe/Istanbul')
KONUM = {'latitude': 36.8605, 'longitude': 30.6370}   # Konyaaltı
SEKMELER = {'today': 'Bugün', 'comm': 'Keşfet', 'add': 'Av ekle', 'fish': 'Balıklar', 'log': 'Profil'}


# ---------- sahte hava verisi ----------
def forecast(q, firtina):
    lats = q.get('latitude', ['0'])[0].split(',')
    if 'start_date' in q:
        bas = datetime.fromisoformat(q['start_date'][0])
        gun = (datetime.fromisoformat(q['end_date'][0]) - bas).days + 1
    else:
        bas = datetime.now(TZ).replace(tzinfo=None, hour=0, minute=0, second=0, microsecond=0) - timedelta(days=1)
        gun = 9
    saat = [bas + timedelta(hours=i) for i in range(gun * 24)]
    ruzgar = 55 if firtina else 9
    degerler = {
        'pressure_msl': lambda i: round(1014 + 3 * math.sin(i / 20), 1),
        'wind_speed_10m': lambda i: round(ruzgar + 2 * math.sin(i / 5), 1),
        'wind_direction_10m': lambda i: 200,
        'temperature_2m': lambda i: round(17 + 5 * math.sin((i % 24 - 8) / 24 * 6.283), 1),
        'cloud_cover': lambda i: 40,
        'precipitation': lambda i: 0,
        'wind_gusts_10m': lambda i: ruzgar * 1.5,
        'precipitation_probability': lambda i: 10,
        'weather_code': lambda i: 95 if firtina else 2,
        'wave_height': lambda i: 3.5 if firtina else 0.4,
        'wave_direction': lambda i: 190,
        'sea_surface_temperature': lambda i: 19.5,
        'ocean_current_velocity': lambda i: 0.6,
        'ocean_current_direction': lambda i: 90,
    }
    out = {'latitude': float(lats[0]), 'timezone': 'Europe/Istanbul', 'utc_offset_seconds': 10800}
    alan = [a for a in q.get('hourly', [''])[0].split(',') if a]
    out['hourly'] = {'time': [t.strftime('%Y-%m-%dT%H:%M') for t in saat]}
    for a in alan:
        out['hourly'][a] = [degerler[a](i) if a in degerler else None for i in range(len(saat))]
    if 'current' in q:
        simdi = datetime.now(TZ)
        out['current'] = {'time': simdi.strftime('%Y-%m-%dT%H:00')}
        for a in q['current'][0].split(','):
            out['current'][a] = degerler[a](24 + simdi.hour) if a in degerler else None
    return out


def sahte_net(durum):
    def isle(route):
        u = urlparse(route.request.url)
        if u.hostname in ('127.0.0.1', 'localhost'):
            return route.continue_()
        if durum.get('kesik'):
            return route.abort()
        q = parse_qs(u.query)
        if u.hostname and u.hostname.endswith('open-meteo.com'):
            if 'elevation' in u.path:
                n = len(q['latitude'][0].split(','))
                veri = {'elevation': [0 if i % 2 else 12 for i in range(n)]}
            elif 'flood' in u.hostname:
                veri = [{'daily': {'time': [], 'river_discharge': []}} for _ in q['latitude'][0].split(',')]
            else:
                veri = forecast(q, durum.get('firtina'))
            return route.fulfill(status=200, content_type='application/json',
                                 headers={'access-control-allow-origin': '*'}, body=json.dumps(veri))
        if u.hostname == 'api.bigdatacloud.net':
            return route.fulfill(status=200, content_type='application/json',
                                 headers={'access-control-allow-origin': '*'},
                                 body=json.dumps({'locality': 'Konyaaltı', 'principalSubdivision': 'Antalya'}))
        return route.abort()          # Google, Firebase, yazı tipleri: teste girmez
    return isle


# ---------- yardımcılar ----------
class Oturum:
    """Bir telefon: ayrı depolama, sahte internet, hata kaydı."""
    def __init__(self, tarayici, adres, tanitilmis=True, ayar=None, **durum):
        self.durum = durum
        self.hatalar = []
        self.ctx = tarayici.new_context(viewport={'width': 390, 'height': 844}, locale='tr-TR',
                                        timezone_id='Europe/Istanbul', geolocation=KONUM,
                                        permissions=['geolocation'], service_workers='block',
                                        is_mobile=True, has_touch=True)
        self.ctx.route('**/*', sahte_net(durum))
        if tanitilmis:
            u = {'age': 'adult', 'lang': 'tr', 'th': 'gece'}
            u.update(ayar or {})
            self.ctx.add_init_script(
                "if(!localStorage.getItem('bit_onb')){localStorage.setItem('bit_onb','1');"
                "localStorage.setItem('bit_accq','1');localStorage.setItem('bit_set',%s)}" % json.dumps(json.dumps(u)))
        self.p = self.ctx.new_page()
        self.p.on('pageerror', lambda e: self.hatalar.append(str(e)))
        self.p.set_default_timeout(10000)
        self.p.goto(adres)

    def hazir(self):
        self.p.wait_for_function("/\\d+\\s*\\/100/.test(document.querySelector('#tab-today').innerText)")
        self.p.wait_for_timeout(500)
        return self

    def sekme(self, t):
        self.p.locator('nav.tabs button[data-t="%s"]' % t).click()
        self.p.wait_for_timeout(500)

    def temiz(self, ad):
        """Görünen ekranda bozukluk var mı?"""
        r = self.p.evaluate("""()=>({m:document.body.innerText,
            w:document.documentElement.scrollWidth-innerWidth})""")
        self.p.screenshot(path=os.path.join(SHOTS, re.sub(r'[^\w-]+', '-', ad) + '.png'))
        kotu = re.findall(r'.{0,30}\b(?:undefined|NaN|\[object Object\])\b.{0,30}', r['m'])
        assert not kotu, '%s ekranında bozuk yazı: %s' % (ad, kotu[:3])
        assert r['w'] <= 1, '%s ekranı sağa taşıyor (%d piksel)' % (ad, r['w'])
        assert not self.hatalar, '%s ekranında program hatası: %s' % (ad, self.hatalar[:3])

    def puan(self):
        return int(re.search(r'(\d+)\s*/100', self.p.locator('#tab-today').inner_text())[1])

    def kapat(self):
        self.ctx.unroute_all(behavior='ignoreErrors')
        self.ctx.close()


# ---------- testler ----------
def t_surum(b, adres):
    """Sürüm numarası her yerde aynı, dosyalar tam"""
    html = open(os.path.join(KOK, 'index.html'), encoding='utf8').read()
    sw = open(os.path.join(KOK, 'sw.js'), encoding='utf8').read()
    ayar = re.search(r'sürüm (\d+) · DENEME', html)
    ust = re.search(r'class="vtag">v(\d+)<', html)
    onbellek = re.search(r"const V='[\w-]*-v(\d+)'", sw)
    assert ayar and ust and onbellek, 'sürüm yazılarından biri bulunamadı'
    s = {'Ayarlar': ayar[1], 'Bugün': ust[1], 'sw.js': onbellek[1]}
    assert len(set(s.values())) == 1, 'sürüm numaraları farklı: %s' % s
    for d in json.loads(re.search(r'const SHELL=(\[.*?\]);', sw)[1].replace("'", '"')):
        yol = 'index.html' if d == './' else d
        assert os.path.exists(os.path.join(KOK, yol)), 'eksik dosya: ' + yol
    for d in ('manifest.json', 'seamarks.json'):
        json.load(open(os.path.join(KOK, d), encoding='utf8'))


def t_ilk_acilis(b, adres):
    """İlk açılış: yaş, hesap ve tanışma ekranları geçiliyor"""
    o = Oturum(b, adres, tanitilmis=False)
    p = o.p
    p.locator('#agA').click()
    p.locator('#accg').wait_for()
    o.temiz('ilk-hesap')
    p.locator('#accg button', has_text=re.compile('sonra|misafir|hesapsız|şimdi değil|geç', re.I)).first.click()
    p.locator('#onbv').wait_for()
    p.locator('#onbv [data-g="f"]').first.click()
    for _ in range(3):
        p.locator('#onbN').click()
    o.temiz('ilk-konum')
    p.locator('#onbLoc').click()
    o.hazir()
    assert not p.locator('#onbv').is_visible(), 'tanışma ekranı kapanmadı'
    o.temiz('ilk-bugun')
    o.kapat()


def t_sekmeler(b, adres):
    """Bütün sekmeler açılıyor"""
    o = Oturum(b, adres).hazir()
    for t, ad in SEKMELER.items():
        o.sekme(t)
        bolum = '#tab-' + ('log' if t == 'add' else t)
        yazi = o.p.locator(bolum).inner_text()
        assert o.p.locator(bolum).is_visible() and len(yazi) > 40, ad + ' sekmesi boş'
        o.temiz('sekme-' + ad)
    for t, ad in {'week': '7 gün', 'map': 'Harita'}.items():
        o.p.evaluate("t=>showTab(t)", t)
        o.p.wait_for_timeout(700)
        assert len(o.p.locator('#tab-' + t).inner_text()) > 20, ad + ' ekranı boş'
        o.temiz('ekran-' + ad)
    o.kapat()


def t_puan(b, adres):
    """Bugün ekranında hava verisi ve geçerli puan var"""
    o = Oturum(b, adres).hazir()
    y = o.p.locator('#tab-today').inner_text()
    assert 'Konyaaltı' in y, 'yer adı görünmüyor'
    assert 0 <= o.puan() <= 100, 'puan geçersiz: %d' % o.puan()
    o.kapat()


def t_sert_hava(b, adres):
    """Sert havada puan 40'ı geçmiyor"""
    o = Oturum(b, adres, firtina=True).hazir()
    puan = o.puan()
    assert puan <= 40, 'fırtınada puan %d çıktı' % puan
    o.temiz('sert-hava')
    o.kapat()


def t_pencereler(b, adres):
    """Ayarlar, Bildirimler ve Mesajlar açılıp kapanıyor"""
    o = Oturum(b, adres).hazir()
    for dugme, pencere, ad in (('#setTop', '#setv', 'Ayarlar'), ('#tab-today [data-bell]', '#ntv', 'Bildirimler'),
                               ('#tab-today [data-msg]', '#msgv', 'Mesajlar')):
        o.p.locator(dugme).click()
        o.p.locator(pencere).wait_for()
        o.temiz('pencere-' + ad)
        o.p.locator(pencere + ' [aria-label="Geri"]').first.click()
        o.p.wait_for_timeout(300)
        assert not o.p.locator(pencere).is_visible(), ad + ' kapanmadı'
    o.kapat()


def t_av_kaydi(b, adres):
    """Av kaydediliyor ve yeniden açınca duruyor"""
    o = Oturum(b, adres).hazir()
    o.sekme('add')
    p = o.p
    sayi = "JSON.parse(localStorage.getItem('bit_catches')||'[]').length"
    p.locator('#lf [type=submit]').click()          # boy yazmadan kaydetmemeli
    p.wait_for_timeout(500)
    assert p.evaluate(sayi) == 0 and 'boyu gir' in p.locator('#tab-log').inner_text(), 'boy girilmeden av kaydedildi'
    p.locator('#llen').fill('45')
    p.locator('#lf [type=submit]').click()
    for _ in range(5):                              # yasak dönemi, yasak bölge ve onay soruları
        if p.evaluate(sayi):
            break
        try:
            p.locator('#bhYes').click(timeout=3000)
        except Exception:
            pass
        p.wait_for_timeout(800)
    p.wait_for_function("JSON.parse(localStorage.getItem('bit_catches')||'[]').length===1")
    o.temiz('av-kaydedildi')
    p.reload()
    o.hazir()
    o.sekme('log')
    assert 'Levrek' in p.locator('#tab-log').inner_text(), 'kaydedilen av Profil\'de görünmüyor'
    o.temiz('av-yeniden-acilis')
    o.kapat()


def t_dil_tema(b, adres):
    """İngilizce ve bütün temalar"""
    o = Oturum(b, adres, ayar={'lang': 'en'}).hazir()
    assert 'Today' in o.p.locator('nav.tabs').inner_text(), 'İngilizce çeviri çalışmadı'
    for t in SEKMELER:
        o.sekme(t)
        o.temiz('en-' + t)
    o.kapat()
    for th in ('gece', 'turkuaz', 'gunbatimi', 'zeytin', 'acik', 'siyah'):
        o = Oturum(b, adres, ayar={'th': th}).hazir()
        o.temiz('tema-' + th)
        o.kapat()


def t_internetsiz(b, adres):
    """İnternet kesilince son tahmin gösteriliyor"""
    o = Oturum(b, adres).hazir()
    o.durum['kesik'] = True
    o.p.reload()
    o.hazir()
    assert 'Çevrimdışı mod' in o.p.locator('#tab-today').inner_text(), 'kayıtlı tahmin kullanılmadı'
    o.temiz('internetsiz')
    o.kapat()


TESTLER = [t_surum, t_ilk_acilis, t_sekmeler, t_puan, t_sert_hava, t_pencereler, t_av_kaydi, t_dil_tema, t_internetsiz]


def main():
    os.makedirs(SHOTS, exist_ok=True)

    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = 'http://127.0.0.1:%d/index.html' % srv.server_port
    satir, kalan = [], 0
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=['--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1'])
        for t in TESTLER:
            try:
                t(b, adres)
                satir.append('✅ ' + t.__doc__)
            except Exception as e:
                kalan += 1
                ilk = str(e).strip().split('\n')[0][:300]
                satir.append('❌ %s — %s' % (t.__doc__, ilk))
                if os.environ.get("AYRINTI"):
                    traceback.print_exc()
                for c in b.contexts:
                    for s in c.pages:
                        try:
                            s.screenshot(path=os.path.join(SHOTS, 'HATA-%s.png' % t.__name__))
                        except Exception:
                            pass
                    c.close()
            print(satir[-1], flush=True)
        b.close()
    ozet = '## Bluehook testi: %s\n\n%s\n' % ('%d sorun var' % kalan if kalan else 'sorun yok', '\n\n'.join(satir))
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf8').write(ozet)
    sys.exit(1 if kalan else 0)


if __name__ == '__main__':
    main()
