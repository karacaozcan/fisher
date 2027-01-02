package app.bluehook.deneme;

import android.Manifest;
import android.app.Activity;
import android.content.ClipData;
import android.content.Intent;
import android.provider.MediaStore;
import android.provider.Settings;
import android.util.Base64;
import android.util.Log;
import android.widget.Toast;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.os.Build;
import androidx.core.app.NotificationManagerCompat;
import androidx.core.content.FileProvider;
import java.io.File;
import java.io.FileOutputStream;
import java.lang.ref.WeakReference;
import android.content.pm.PackageManager;
import android.graphics.Bitmap;
import android.net.Uri;
import android.os.Bundle;
import android.os.CancellationSignal;
import android.webkit.*;
import androidx.credentials.*;
import androidx.credentials.exceptions.GetCredentialException;
import com.google.android.libraries.identity.googleid.GetSignInWithGoogleOption;
import org.json.JSONArray;
import org.json.JSONObject;

public class MainActivity extends Activity {
  static final String HOME = BuildConfig.HOME;
  static final String WEB_CLIENT = "166179321907-fhk0s09atn4a0mrba5ahp89iq6kbgjvs.apps.googleusercontent.com";
  static final String T_GID = "com.google.android.libraries.identity.googleid.TYPE_GOOGLE_ID_TOKEN_CREDENTIAL";
  static final String K_TOK = "com.google.android.libraries.identity.googleid.BUNDLE_KEY_ID_TOKEN";
  public class Bridge {
    @JavascriptInterface public void googleSignIn() { runOnUiThread(MainActivity.this::google); }
    @JavascriptInterface public void share(String text, String b64, String mime, String name) { Log.i("Bluehook", "share called len=" + (b64 == null ? 0 : b64.length())); runOnUiThread(() -> doShare(text, b64, mime, name)); }
    @JavascriptInterface public String ver() { return "1.10"; }
    @JavascriptInterface public String fcmToken() { return getSharedPreferences("bh", MODE_PRIVATE).getString("fcm", ""); }
    /* eski sayfa: hedefsiz bildirim, dokununca yalnız uygulama açılır */
    @JavascriptInterface public void notify(String t, String b, String tag) { runOnUiThread(() -> BhMsgService.show(MainActivity.this, t, b, tag, null, 0, true)); }
    /* 1.10: {t başlık, b yazı, tag etiket, go dokununca açılacak ekran, x kalkacağı an (ms, 0 yok)} */
    @JavascriptInterface public void note(String json) { runOnUiThread(() -> {
      try { JSONObject o = new JSONObject(json); BhMsgService.show(MainActivity.this, o.optString("t"), o.optString("b"), o.optString("tag", "bh"), o.optString("go"), o.optLong("x"), true); }
      catch (Exception e) { Log.e("Bluehook", "note failed", e); }
    }); }
    /* uygulamada görülen ya da silinen bildirimler çubuktan kalkar: etiket listesi (JSON); "*" hepsi, sonunda * olan o harflerle başlayanlar */
    @JavascriptInterface public void clearNotes(String tags) { runOnUiThread(() -> clearNote(tags)); }
    @JavascriptInterface public void askNotify() { runOnUiThread(MainActivity.this::askNote); }
    /* telefonda bildirim açık mı (izin, uygulama anahtarı ve mesaj kanalı) */
    @JavascriptInterface public boolean noteOk() {
      if (!NotificationManagerCompat.from(MainActivity.this).areNotificationsEnabled()) return false;
      if (Build.VERSION.SDK_INT < 26) return true;
      NotificationChannel c = getSystemService(NotificationManager.class).getNotificationChannel(BhMsgService.CH);
      return c == null || c.getImportance() != NotificationManager.IMPORTANCE_NONE;
    }
    @JavascriptInterface public void noteSet() { runOnUiThread(MainActivity.this::openNoteSet); }
    @JavascriptInterface public String plan() { return BuildConfig.PLAN; }
    @JavascriptInterface public void exit() { runOnUiThread(MainActivity.this::finish); }
  }
  void openNoteSet() {
    try {
      Intent i = Build.VERSION.SDK_INT >= 26 ? new Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS).putExtra(Settings.EXTRA_APP_PACKAGE, getPackageName())
        : new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.parse("package:" + getPackageName()));
      startActivity(i);
    } catch (Exception e) { Log.w("Bluehook", "bildirim ayarı", e); }
  }
  /* ayardan dönünce sayfadaki "Bildirimlerin kapalı" satırı tazelenir */
  @Override protected void onResume() { super.onResume(); if (w != null) js("window.__bhNote&&__bhNote()"); }
  void js(String code) { runOnUiThread(() -> w.evaluateJavascript(code, null)); }
  void fail(String c) { js("window.__bhGoogleErr&&window.__bhGoogleErr(" + JSONObject.quote(c) + ")"); }
  void google() {
    try {
      CredentialManager cm = CredentialManager.create(this);
      GetCredentialRequest req = new GetCredentialRequest.Builder().addCredentialOption(new GetSignInWithGoogleOption.Builder(WEB_CLIENT).build()).build();
      cm.getCredentialAsync(this, req, new CancellationSignal(), getMainExecutor(), new CredentialManagerCallback<GetCredentialResponse, GetCredentialException>() {
        @Override public void onResult(GetCredentialResponse r) {
          Credential c = r.getCredential();
          if (c instanceof CustomCredential && T_GID.equals(c.getType())) {
            String t = c.getData().getString(K_TOK);
            if (t != null) { js("window.__bhGoogle&&window.__bhGoogle(" + JSONObject.quote(t) + ")"); return; }
          }
          fail("NoToken");
        }
        @Override public void onError(GetCredentialException e) { fail(e.getClass().getSimpleName()); }
      });
    } catch (Exception e) { fail("Start:" + e.getClass().getSimpleName()); }
  }
  void askNote() {
    if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != PackageManager.PERMISSION_GRANTED && !getSharedPreferences("bh", MODE_PRIVATE).getBoolean("askedNote", false)) {
      getSharedPreferences("bh", MODE_PRIVATE).edit().putBoolean("askedNote", true).apply();
      requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"}, 5);
    }
  }
  void clearNote(String tags) {
    try {
      NotificationManagerCompat nm = NotificationManagerCompat.from(this);
      JSONArray a = new JSONArray(tags);
      for (int i = 0; i < a.length(); i++) {
        String t = a.getString(i);
        if ("*".equals(t)) nm.cancelAll();
        else if (t.endsWith("*")) BhMsgService.cancelPrefix(this, t.substring(0, t.length() - 1));
        else nm.cancel(t.hashCode());
      }
    } catch (Exception e) { Log.e("Bluehook", "clear failed", e); }
  }
  String AUTH() { return getPackageName() + ".files"; }
  void doShare(String text, String b64, String mime, String name) {
    try {
      Intent i = new Intent(Intent.ACTION_SEND);
      if (text != null && !text.isEmpty()) i.putExtra(Intent.EXTRA_TEXT, text);
      if (b64 != null && !b64.isEmpty()) {
        File d = new File(getCacheDir(), "share"); d.mkdirs();
        String n = (name == null || name.isEmpty()) ? "bluehook.jpg" : name.replaceAll("[^A-Za-z0-9._-]", "_");
        File f = new File(d, n);
        try (FileOutputStream o = new FileOutputStream(f)) { o.write(Base64.decode(b64, Base64.DEFAULT)); }
        Uri u = FileProvider.getUriForFile(this, AUTH(), f);
        i.setType(mime == null || mime.isEmpty() ? "image/jpeg" : mime);
        i.putExtra(Intent.EXTRA_STREAM, u); i.setClipData(ClipData.newRawUri("", u));
        i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
      } else i.setType("text/plain");
      startActivity(Intent.createChooser(i, null));
      js("window.__bhShared&&window.__bhShared(1)");
    } catch (Exception e) { Log.e("Bluehook", "share failed", e); Toast.makeText(this, "Paylaşım açılamadı: " + e.getClass().getSimpleName(), Toast.LENGTH_LONG).show(); js("window.__bhShared&&window.__bhShared(0)"); }
  }
  Uri camUri; WebChromeClient.FileChooserParams camParams;
  void launchCam() {
    try {
      File d = new File(getCacheDir(), "cam"); d.mkdirs();
      File f = new File(d, "cam_" + System.currentTimeMillis() + ".jpg");
      camUri = FileProvider.getUriForFile(this, AUTH(), f);
      Intent i = new Intent(MediaStore.ACTION_IMAGE_CAPTURE);
      i.putExtra(MediaStore.EXTRA_OUTPUT, camUri);
      i.addFlags(Intent.FLAG_GRANT_WRITE_URI_PERMISSION | Intent.FLAG_GRANT_READ_URI_PERMISSION);
      i.setClipData(ClipData.newRawUri("", camUri));
      startActivityForResult(i, 4);
    } catch (Exception e) { openChooser(); }
  }
  void openChooser() {
    try { startActivityForResult(camParams.createIntent(), 2); } catch (Exception e) { if (fileCb != null) fileCb.onReceiveValue(null); fileCb = null; }
  }
  WebView w; ValueCallback<Uri[]> fileCb; GeolocationPermissions.Callback geoCb; String geoOrigin;

  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    cur = new WeakReference<>(this);
    WebView.setWebContentsDebuggingEnabled(true);
    w = new WebView(this);
    WebSettings s = w.getSettings();
    s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setDatabaseEnabled(true);
    s.setGeolocationEnabled(true); s.setMediaPlaybackRequiresUserGesture(false);
    s.setSupportMultipleWindows(false);
    CookieManager.getInstance().setAcceptThirdPartyCookies(w, true);
    w.addJavascriptInterface(new Bridge(), "BluehookAndroid");
    w.setWebChromeClient(new WebChromeClient() {
      @Override public void onGeolocationPermissionsShowPrompt(String origin, GeolocationPermissions.Callback cb) {
        if (checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED) { cb.invoke(origin, true, false); return; }
        geoCb = cb; geoOrigin = origin;
        requestPermissions(new String[]{Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION}, 1);
      }
      @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) {
        if (fileCb != null) fileCb.onReceiveValue(null);
        fileCb = cb; camParams = p;
        String[] at = p.getAcceptTypes(); boolean img = at == null || at.length == 0 || at[0].isEmpty() || at[0].startsWith("image");
        if (p.isCaptureEnabled() && img) {
          if (checkSelfPermission(Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED) launchCam();
          else requestPermissions(new String[]{Manifest.permission.CAMERA}, 3);
          return true;
        }
        try { startActivityForResult(p.createIntent(), 2); } catch (Exception e) { fileCb = null; return false; }
        return true;
      }
    });
    setContentView(w);
    BhMsgService.channels(this);
    try { com.google.firebase.messaging.FirebaseMessaging.getInstance().getToken().addOnSuccessListener(t -> { getSharedPreferences("bh", MODE_PRIVATE).edit().putString("fcm", t).apply(); js("window.__bhFcm&&window.__bhFcm(" + JSONObject.quote(t) + ")"); }); } catch (Exception e) { Log.e("Bluehook", "fcm", e); }
    /* yeniden kurulan ya da son uygulamalardan açılan ekranda eski bildirimin hedefi bir daha açılmaz */
    if (b == null && getIntent() != null && (getIntent().getFlags() & Intent.FLAG_ACTIVITY_LAUNCHED_FROM_HISTORY) == 0) takeGo(getIntent());
    w.setWebViewClient(new WebViewClient() {
      @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { return MainActivity.this.override(r.getUrl()); }
      @Override public void onPageStarted(WebView v, String u, Bitmap i) { ready = false; }
      @Override public void onPageFinished(WebView v, String u) { v.postDelayed(() -> { ready = true; sendGo(); }, 1500); }
    });
    if (b != null) w.restoreState(b); else w.loadUrl(HOME);
  }
  @Override public void onRequestPermissionsResult(int c, String[] p, int[] g) {
    if (c == 1 && geoCb != null) { geoCb.invoke(geoOrigin, g.length > 0 && g[0] == PackageManager.PERMISSION_GRANTED, false); geoCb = null; }
    if (c == 3) { if (g.length > 0 && g[0] == PackageManager.PERMISSION_GRANTED) launchCam(); else openChooser(); }
  }
  @Override protected void onActivityResult(int c, int r, Intent d) {
    if (c == 2 && fileCb != null) { fileCb.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(r, d)); fileCb = null; }
    if (c == 4 && fileCb != null) { fileCb.onReceiveValue(r == RESULT_OK && camUri != null ? new Uri[]{camUri} : null); fileCb = null; }
  }
  /* dokunulan bildirimin hedefi; sayfa hazır olana kadar bekler, son dokunulan geçerlidir */
  String pendingGo, pendingTag; boolean ready;
  /* uygulama kapanıp yeniden açılınca telefon eski dokunuşun aynısını bir daha verebilir: her bildirimin kimliği (gid) bir kez işlenir, son 30'u tutulur */
  boolean goUsed(String id) {
    if (id == null) return false;
    android.content.SharedPreferences p = getSharedPreferences("bh", MODE_PRIVATE); String s = p.getString("gid", "|"); if (s.contains("|" + id + "|")) return true;
    s += id + "|"; String[] a = s.split("\\|"); if (a.length > 31) { StringBuilder b = new StringBuilder("|"); for (int k = a.length - 30; k < a.length; k++) b.append(a[k]).append("|"); s = b.toString(); }
    p.edit().putString("gid", s).commit(); return false;
  }
  void takeGo(Intent i) { String g = i.getStringExtra("go"); if (g == null || g.isEmpty() || goUsed(i.getStringExtra("gid"))) return; pendingGo = g; pendingTag = i.getStringExtra("tag"); i.removeExtra("go"); }
  void sendGo() {
    if (!ready || pendingGo == null) return;
    String g = pendingGo, t = pendingTag == null ? "" : pendingTag; pendingGo = null;
    js("window.bhGo&&window.bhGo(" + JSONObject.quote(g) + "," + JSONObject.quote(t) + ")");
  }
  /* uygulama açıkken gelen sunucu bildirimi: o ekran zaten açıksa sayfa bildirimi kaldırır */
  static WeakReference<MainActivity> cur = new WeakReference<>(null);
  static void pushed(String tag) { MainActivity a = cur.get(); if (a != null && a.w != null && !a.isDestroyed()) a.js("window.__bhPush&&__bhPush(" + JSONObject.quote(tag == null ? "" : tag) + ")"); }
  boolean override(Uri u) {
    String h = u.getHost() == null ? "" : u.getHost();
    if (h.equals("karacaozcan.github.io") || h.endsWith("firebaseapp.com") || h.endsWith("google.com") && u.getPath() != null && u.getPath().startsWith("/o/oauth2")) return false;
    try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception e) {}
    return true;
  }
  @Override protected void onNewIntent(Intent i) { super.onNewIntent(i); setIntent(i); takeGo(i); sendGo(); }
  @Override protected void onSaveInstanceState(Bundle o) { super.onSaveInstanceState(o); w.saveState(o); }
  @Override public void onBackPressed() {
    if (w.canGoBack()) { w.goBack(); return; }
    w.evaluateJavascript("window.bhBackNative?bhBackNative():0", v -> { if (!"1".equals(v)) finish(); });
  }
}
