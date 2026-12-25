package app.bluehook.deneme;

import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.graphics.BitmapFactory;
import android.os.Build;
import android.util.Log;
import androidx.core.app.NotificationCompat;
import androidx.core.app.NotificationManagerCompat;
import com.google.firebase.messaging.FirebaseMessagingService;
import com.google.firebase.messaging.RemoteMessage;
import java.util.Map;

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
      channels(this);
      if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != PackageManager.PERMISSION_GRANTED) return;
      boolean wx = "wx".equals(go);
      Intent i = new Intent(this, MainActivity.class); i.setFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP | Intent.FLAG_ACTIVITY_CLEAR_TOP);
      if (go != null && !go.isEmpty()) i.putExtra("go", go);
      int id = tag == null ? 1 : tag.hashCode();
      PendingIntent pi = PendingIntent.getActivity(this, id, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
      NotificationCompat.Builder nb = new NotificationCompat.Builder(this, wx ? CH_WX : CH)
        .setSmallIcon(R.drawable.ic_stat_hook).setColor(0xFF5E99C9)
        .setLargeIcon(BitmapFactory.decodeResource(getResources(), R.drawable.bh_note_large))
        .setContentTitle(t).setContentText(b).setStyle(new NotificationCompat.BigTextStyle().bigText(b))
        .setAutoCancel(true).setContentIntent(pi).setPriority(NotificationCompat.PRIORITY_HIGH)
        .setCategory(wx ? NotificationCompat.CATEGORY_ALARM : NotificationCompat.CATEGORY_SOCIAL);
      NotificationManagerCompat.from(this).notify(id, nb.build());
    } catch (Exception e) { Log.e("Bluehook", "push failed", e); }
  }
}
