package app.bluehook.deneme;

import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.graphics.BitmapFactory;
import android.os.Build;
import android.os.Bundle;
import android.service.notification.StatusBarNotification;
import android.util.Log;
import androidx.core.app.NotificationCompat;
import androidx.core.app.NotificationManagerCompat;
import com.google.firebase.messaging.FirebaseMessagingService;
import com.google.firebase.messaging.RemoteMessage;
import java.util.Calendar;
import java.util.HashMap;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/* Uygulama kapalıyken gelen bildirimler (sunucudan veri mesajı). Sert hava uyarıları ayrı kanalda. */
public class BhMsgService extends FirebaseMessagingService {
  static final String CH = "bh_msgs", CH_WX = "bh_wx";
  static void channels(Context c) {
    if (Build.VERSION.SDK_INT < 26) return;
    NotificationManager nm = c.getSystemService(NotificationManager.class);
    if (nm.getNotificationChannel(CH) == null) { NotificationChannel x = new NotificationChannel(CH, "Mesajlar ve bildirimler", NotificationManager.IMPORTANCE_HIGH); x.setDescription("Arkadaş mesajları, arkadaşlık istekleri, takipçiler, beğeni ve yorumlar"); x.enableLights(true); x.setLightColor(0xFF5E99C9); nm.createNotificationChannel(x); }
    if (nm.getNotificationChannel(CH_WX) == null) { NotificationChannel x = new NotificationChannel(CH_WX, "Sert hava uyarıları", NotificationManager.IMPORTANCE_HIGH); x.setDescription("Bulunduğun bölgede kuvvetli rüzgâr ve fırtına uyarıları"); x.enableLights(true); x.setLightColor(0xFF5E99C9); x.enableVibration(true); nm.createNotificationChannel(x); }
  }
  @Override public void onNewToken(String t) { getSharedPreferences("bh", MODE_PRIVATE).edit().putString("fcm", t).apply(); }
  @Override public void onMessageReceived(RemoteMessage m) {
    try {
      Map<String, String> d = m.getData();
      String t = d.get("t"), b = d.get("b"), tag = d.get("tag"), go = d.get("go");
      if (t == null && m.getNotification() != null) { t = m.getNotification().getTitle(); b = m.getNotification().getBody(); }
      if (t == null) return;
      show(this, t, b, tag, go, 0, false);
      MainActivity.pushed(tag);
    } catch (Exception e) { Log.e("Bluehook", "push failed", e); }
  }
  /* Aynı olay hem uygulamadan hem sunucudan gelebilir. Etiket başına eşi gelmemiş bildirim: + uygulama, - sunucu */
  static final Map<String, long[]> PAIR = new HashMap<>();
  static synchronized boolean twin(String tag, boolean app) {
    long now = System.currentTimeMillis(); long[] p = PAIR.get(tag); int s = app ? 1 : -1;
    if (p == null || now - p[1] > 60000) p = new long[]{0, now};
    boolean tw = p[0] * s < 0; p[0] += s; p[1] = now; PAIR.put(tag, p); return tw;
  }
  static StatusBarNotification[] active(Context c) { try { return c.getSystemService(NotificationManager.class).getActiveNotifications(); } catch (Exception e) { return new StatusBarNotification[0]; } }
  static void cancelPrefix(Context c, String pre) {
    for (StatusBarNotification n : active(c)) { String t = n.getNotification().extras.getString("bhTag"); if (t != null && t.startsWith(pre)) NotificationManagerCompat.from(c).cancel(n.getId()); }
  }
  /* sert hava ve benzer şartlar günü geçince kalkar: wx2027-01-02_same, hb2027-01-02 */
  static final Pattern DAY = Pattern.compile("^(?:wx|hb)(\\d{4})-(\\d{2})-(\\d{2})");
  static long dayEnd(String tag) {
    Matcher k = DAY.matcher(tag); if (!k.find()) return 0;
    Calendar c = Calendar.getInstance(); c.clear(); c.set(Integer.parseInt(k.group(1)), Integer.parseInt(k.group(2)) - 1, Integer.parseInt(k.group(3)) + 1); return c.getTimeInMillis();
  }
  /* bütün bildirimler buradan: go dokununca açılacak ekran, x kalkacağı an (0 yok), app uygulamanın kendisi mi gönderdi */
  static void show(Context c, String t, String b, String tag, String go, long x, boolean app) {
    try {
      channels(c);
      if (Build.VERSION.SDK_INT >= 33 && c.checkSelfPermission("android.permission.POST_NOTIFICATIONS") != PackageManager.PERMISSION_GRANTED) return;
      if (tag == null || tag.isEmpty()) tag = "bh";
      int id = tag.hashCode(); boolean wx = "wx".equals(go), tw = twin(tag, app);
      if (tw) { boolean on = false; for (StatusBarNotification n : active(c)) if (n.getId() == id) on = true; if (!on) return; /* eşi görülüp kalktı */ }
      long now = System.currentTimeMillis(); if (x <= 0) x = dayEnd(tag);
      if (x > 0 && x <= now) { if (app) return; x = 0; }
      Intent i = new Intent(c, MainActivity.class); i.setFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP | Intent.FLAG_ACTIVITY_CLEAR_TOP);
      if (go != null && !go.isEmpty()) i.putExtra("go", go).putExtra("tag", tag).putExtra("gid", id + "." + now);
      PendingIntent pi = PendingIntent.getActivity(c, id, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
      Bundle ex = new Bundle(); ex.putString("bhTag", tag);
      NotificationCompat.Builder nb = new NotificationCompat.Builder(c, wx ? CH_WX : CH)
        .setSmallIcon(R.drawable.ic_stat_hook).setColor(0xFF5E99C9)
        .setLargeIcon(BitmapFactory.decodeResource(c.getResources(), R.drawable.bh_note_large))
        .setContentTitle(t).setContentText(b).setStyle(new NotificationCompat.BigTextStyle().bigText(b))
        .setAutoCancel(true).setContentIntent(pi).setPriority(NotificationCompat.PRIORITY_HIGH).addExtras(ex).setOnlyAlertOnce(tw)
        /* her bildirim kendi grubunda: telefon kendisi gruplarsa gruba dokununca hedef açılmaz ve hepsi birden silinir */
        .setGroup(tag)
        .setCategory(wx ? NotificationCompat.CATEGORY_ALARM : app ? NotificationCompat.CATEGORY_MESSAGE : NotificationCompat.CATEGORY_SOCIAL);
      if (x > 0) nb.setTimeoutAfter(x - now);
      NotificationManagerCompat.from(c).notify(id, nb.build());
    } catch (Exception e) { Log.e("Bluehook", "notify failed", e); }
  }
}
