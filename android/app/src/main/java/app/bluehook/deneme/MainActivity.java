package app.bluehook.deneme;

import android.Manifest;
import android.app.Activity;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.Bundle;
import android.os.CancellationSignal;
import android.webkit.*;
import androidx.credentials.*;
import androidx.credentials.exceptions.GetCredentialException;
import com.google.android.libraries.identity.googleid.GetSignInWithGoogleOption;
import org.json.JSONObject;

public class MainActivity extends Activity {
  static final String HOME = "https://karacaozcan.github.io/fisher/deneme/";
  static final String WEB_CLIENT = "166179321907-fhk0s09atn4a0mrba5ahp89iq6kbgjvs.apps.googleusercontent.com";
  static final String T_GID = "com.google.android.libraries.identity.googleid.TYPE_GOOGLE_ID_TOKEN_CREDENTIAL";
  static final String K_TOK = "com.google.android.libraries.identity.googleid.BUNDLE_KEY_ID_TOKEN";
  public class Bridge {
    @JavascriptInterface public void googleSignIn() { runOnUiThread(MainActivity.this::google); }
  }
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
  WebView w; ValueCallback<Uri[]> fileCb; GeolocationPermissions.Callback geoCb; String geoOrigin;

  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    w = new WebView(this);
    WebSettings s = w.getSettings();
    s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setDatabaseEnabled(true);
    s.setGeolocationEnabled(true); s.setMediaPlaybackRequiresUserGesture(false);
    s.setSupportMultipleWindows(false);
    CookieManager.getInstance().setAcceptThirdPartyCookies(w, true);
    w.addJavascriptInterface(new Bridge(), "BluehookAndroid");
    w.setWebViewClient(new WebViewClient() {
      @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
        Uri u = r.getUrl(); String h = u.getHost() == null ? "" : u.getHost();
        if (h.equals("karacaozcan.github.io") || h.endsWith("firebaseapp.com") || h.endsWith("google.com") && u.getPath() != null && u.getPath().startsWith("/o/oauth2")) return false;
        try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception e) {}
        return true;
      }
    });
    w.setWebChromeClient(new WebChromeClient() {
      @Override public void onGeolocationPermissionsShowPrompt(String origin, GeolocationPermissions.Callback cb) {
        if (checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED) { cb.invoke(origin, true, false); return; }
        geoCb = cb; geoOrigin = origin;
        requestPermissions(new String[]{Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION}, 1);
      }
      @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) {
        if (fileCb != null) fileCb.onReceiveValue(null);
        fileCb = cb;
        try { startActivityForResult(p.createIntent(), 2); } catch (Exception e) { fileCb = null; return false; }
        return true;
      }
    });
    setContentView(w);
    if (b != null) w.restoreState(b); else w.loadUrl(HOME);
  }
  @Override public void onRequestPermissionsResult(int c, String[] p, int[] g) {
    if (c == 1 && geoCb != null) { geoCb.invoke(geoOrigin, g.length > 0 && g[0] == PackageManager.PERMISSION_GRANTED, false); geoCb = null; }
  }
  @Override protected void onActivityResult(int c, int r, Intent d) {
    if (c == 2 && fileCb != null) { fileCb.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(r, d)); fileCb = null; }
  }
  @Override protected void onSaveInstanceState(Bundle o) { super.onSaveInstanceState(o); w.saveState(o); }
  @Override public void onBackPressed() { if (w.canGoBack()) w.goBack(); else super.onBackPressed(); }
}
