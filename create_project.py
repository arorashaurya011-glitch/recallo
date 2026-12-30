import os

def w(path, text):
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path, "w") as f:
        f.write(text)

w("settings.gradle", """pluginManagement { repositories { google(); mavenCentral(); gradlePluginPortal() } }
dependencyResolutionManagement { repositories { google(); mavenCentral() } }
rootProject.name = "Recallo"
include ':app'
""")

w("build.gradle", """plugins { id 'com.android.application' version '8.5.0' apply false }
""")

w("gradle.properties", "android.useAndroidX=true\n")

w("app/build.gradle", """plugins { id 'com.android.application' }
android {
    namespace 'com.recallo.app'
    compileSdk 34
    defaultConfig {
        applicationId 'com.recallo.app'
        minSdk 24
        targetSdk 34
        versionCode 7
        versionName '7.0'
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }
}
""")

w("app/src/main/AndroidManifest.xml", """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.VIBRATE" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    <application
        android:label="Recallo"
        android:icon="@drawable/ic_logo"
        android:theme="@style/AppTheme">
        <receiver android:name=".FocusReceiver" android:exported="false" />
        <activity android:name=".MainActivity" android:exported="true"
            android:windowSoftInputMode="adjustResize">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
""")

w("app/src/main/res/values/styles.xml", """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="AppTheme" parent="@android:style/Theme.Material.Light.NoActionBar">
        <item name="android:alertDialogTheme">@style/GenZDialog</item>
    </style>
    <style name="GenZDialog" parent="@android:style/Theme.Material.Light.Dialog.Alert">
        <item name="android:windowBackground">@drawable/dialog_bg</item>
        <item name="android:colorAccent">#E0357F</item>
        <item name="android:colorControlNormal">#8E8BB5</item>
        <item name="android:colorControlActivated">#E0357F</item>
        <item name="android:textColorPrimary">#1B1745</item>
        <item name="android:textColorSecondary">#6B6890</item>
        <item name="android:textColorHint">#8E8BB5</item>
        <item name="android:textColor">#1B1745</item>
    </style>
</resources>
""")

w("app/src/main/res/values-night/styles.xml", """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="AppTheme" parent="@android:style/Theme.Material.NoActionBar">
        <item name="android:alertDialogTheme">@style/GenZDialog</item>
    </style>
    <style name="GenZDialog" parent="@android:style/Theme.Material.Dialog.Alert">
        <item name="android:windowBackground">@drawable/dialog_bg</item>
        <item name="android:colorAccent">#FF4F9A</item>
        <item name="android:colorControlNormal">#8E8BB5</item>
        <item name="android:colorControlActivated">#FF4F9A</item>
        <item name="android:textColorPrimary">#FFFFFF</item>
        <item name="android:textColorSecondary">#B8B5D9</item>
        <item name="android:textColorHint">#8E8BB5</item>
        <item name="android:textColor">#FFFFFF</item>
    </style>
</resources>
""")

w("app/src/main/res/drawable/dialog_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#FFFFFF" />
    <corners android:radius="28dp" />
    <stroke android:width="1.5dp" android:color="#66FF4F9A" />
</shape>
""")

w("app/src/main/res/drawable-night/dialog_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#1B1745" />
    <corners android:radius="28dp" />
    <stroke android:width="1.5dp" android:color="#66FF4F9A" />
</shape>
""")

w("app/src/main/res/drawable/ic_logo.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp"
    android:viewportWidth="108" android:viewportHeight="108">
    <path android:fillColor="#FFFFFF" android:pathData="M0,0 h108 v108 h-108 z" />
    <path android:fillColor="#FF4F9A" android:pathData="M54,70 C44,62 30,60 18,62 L18,28 C30,26 44,28 54,36 Z" />
    <path android:fillColor="#7C3AED" android:pathData="M54,70 C64,62 78,60 90,62 L90,28 C78,26 64,28 54,36 Z" />
    <path android:strokeColor="#FFFFFF" android:strokeWidth="1.5" android:pathData="M54,36 L54,70" />
    <path android:strokeColor="#FFFFFF" android:strokeWidth="1.8" android:strokeLineCap="round" android:pathData="M25,38 L46,43 M25,46 L46,51 M25,54 L46,59 M62,43 L83,38 M62,51 L83,46 M62,59 L83,54" />
    <path android:fillColor="#2BD2FF" android:pathData="M54,6 C55,11 57,13 62,14 C57,15 55,17 54,22 C53,17 51,15 46,14 C51,13 53,11 54,6 Z" />
    <path android:strokeColor="#1B1745" android:strokeWidth="1.8" android:strokeLineCap="round" android:strokeLineJoin="round" android:pathData="M15,95 L15,84 L21,84 L23,86 L23,89 L21,91 L15,91 M19,91 L23,95 M34.7,84 L26.7,84 L26.7,95 L34.7,95 M26.7,89.5 L32.7,89.5 M46.4,84 L38.4,84 L38.4,95 L46.4,95 M50.1,95 L54.1,84 L58.1,95 M51.9,91 L56.3,91 M61.8,84 L61.8,95 L69.8,95 M73.5,84 L73.5,95 L81.5,95 M85.2,84 L93.2,84 L93.2,95 L85.2,95 Z" />
</vector>
""")

w("app/src/main/res/drawable/ic_cards.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFF" android:pathData="M4,8 h12 a2,2 0 0 1 2,2 v9 a2,2 0 0 1 -2,2 h-12 a2,2 0 0 1 -2,-2 v-9 a2,2 0 0 1 2,-2 z" />
    <path android:fillColor="#FFFFFF" android:pathData="M7,3 h13 a2,2 0 0 1 2,2 v10 a2,2 0 0 1 -2,2 v-12 h-13 z" />
</vector>
""")

w("app/src/main/res/drawable/ic_quiz.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFF" android:fillType="evenOdd" android:pathData="M2,12 a10,10 0 1 0 20,0 a10,10 0 1 0 -20,0 z M4,12 a8,8 0 1 0 16,0 a8,8 0 1 0 -16,0 z M7,12 a5,5 0 1 0 10,0 a5,5 0 1 0 -10,0 z M9,12 a3,3 0 1 0 6,0 a3,3 0 1 0 -6,0 z M10.8,12 a1.2,1.2 0 1 0 2.4,0 a1.2,1.2 0 1 0 -2.4,0 z" />
</vector>
""")

w("app/src/main/res/drawable/ic_notes.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFF" android:fillType="evenOdd" android:pathData="M6,2 h8 l6,6 v12 a2,2 0 0 1 -2,2 h-12 a2,2 0 0 1 -2,-2 v-16 a2,2 0 0 1 2,-2 z M8,12 h8 v1.8 h-8 z M8,16 h5 v1.8 h-5 z" />
</vector>
""")

w("app/src/main/res/drawable/ic_focus.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFF" android:pathData="M9,1 h6 v2 h-6 z" />
    <path android:fillColor="#FFFFFF" android:fillType="evenOdd" android:pathData="M4,14 a8,8 0 1 0 16,0 a8,8 0 1 0 -16,0 z M6,14 a6,6 0 1 0 12,0 a6,6 0 1 0 -12,0 z M11,9 h2 v5.5 h-2 z" />
</vector>
""")

w("app/src/main/res/drawable/ic_tasks.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFF" android:fillType="evenOdd" android:pathData="M5,3 h14 a2,2 0 0 1 2,2 v14 a2,2 0 0 1 -2,2 h-14 a2,2 0 0 1 -2,-2 v-14 a2,2 0 0 1 2,-2 z M5,5 v14 h14 v-14 z M7.5,12.5 L9,11 L11,13 L15.5,8.5 L17,10 L11,16 z" />
</vector>
""")

w("app/src/main/java/com/recallo/app/FocusReceiver.java", r"""package com.recallo.app;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.media.Ringtone;
import android.media.RingtoneManager;
import android.net.Uri;

public class FocusReceiver extends BroadcastReceiver {
    @Override
    public void onReceive(Context ctx, Intent intent) {
        MainActivity.buzz(ctx);
        MainActivity.notifyUser(ctx, 1, "Focus session done! \uD83C\uDF89", "Great work. Take a short break.");
        try {
            Uri u = RingtoneManager.getDefaultUri(RingtoneManager.TYPE_NOTIFICATION);
            Ringtone r = RingtoneManager.getRingtone(ctx, u);
            if (r != null) r.play();
        } catch (Exception e) { }
    }
}
""")

w("app/src/main/java/com/recallo/app/MainActivity.java", r"""package com.recallo.app;

import android.app.Activity;
import android.app.AlarmManager;
import android.app.AlertDialog;
import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.content.res.Configuration;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Color;
import android.graphics.Matrix;
import android.graphics.Outline;
import android.graphics.Paint;
import android.graphics.Typeface;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.GradientDrawable;
import android.media.ExifInterface;
import android.os.Build;
import android.os.Bundle;
import android.os.CountDownTimer;
import android.os.PowerManager;
import android.os.VibrationEffect;
import android.os.Vibrator;
import android.text.InputType;
import android.text.TextUtils;
import android.view.Gravity;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewOutlineProvider;
import android.view.animation.DecelerateInterpolator;
import android.widget.Button;
import android.widget.EditText;
import android.widget.FrameLayout;
import android.widget.HorizontalScrollView;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;
import org.json.JSONArray;
import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.ArrayList;
import java.util.Calendar;
import java.util.Collections;
import java.util.List;
import java.util.Locale;
import java.util.Random;

public class MainActivity extends Activity {

    static final int M = LinearLayout.LayoutParams.MATCH_PARENT;
    static final int W = LinearLayout.LayoutParams.WRAP_CONTENT;
    static final int REQ_IMG = 11;
    static final String[] CLASSES = {"Class 6-8", "Class 9-10", "Class 11-12 Science",
        "Class 11-12 Commerce", "College"};

    SharedPreferences sp;
    List<String[]> cards, notes, tasks, subs;
    String cls, sub = "", name = null;
    ScrollView content;
    TextView[] tabs = new TextView[5];
    Drawable[] icons = new Drawable[5];
    TextView tvStreak, tvTimer, tvClass, tvHello, tvQuote;
    int tab = 0, idx = 0, animMode = 0;
    boolean showAns = false, animateNext = false, fg = true, dark = true;
    String TX, SUB, GLASS, CHIP, NAVBG, OFF, MUTE, ACC, BG1, BG2, BG3;
    Random rnd = new Random();
    int quizScore = 0, quizTotal = 0;
    String[] qCard = null;
    String picked = null;
    boolean answered = false;
    List<String> opts = new ArrayList<>();
    List<String[]> testQs = new ArrayList<>();
    List<String> tOpts = new ArrayList<>();
    List<String[]> tWrong = new ArrayList<>();
    List<String> tWrongPick = new ArrayList<>();
    int tIdx = 0, tScore = 0;
    boolean testDone = false;
    CountDownTimer timer;
    long totalMs = 25 * 60000L, leftMs = 25 * 60000L;
    boolean running = false;
    int lastSlot = 0;

    // ---------------- ALERTS ----------------
    static void buzz(Context ctx) {
        try {
            Vibrator v = (Vibrator) ctx.getSystemService(Context.VIBRATOR_SERVICE);
            long[] p = {0, 400, 200, 400, 200, 700};
            if (Build.VERSION.SDK_INT >= 26) v.vibrate(VibrationEffect.createWaveform(p, -1));
            else v.vibrate(p, -1);
        } catch (Exception e) { }
    }

    static void notifyUser(Context ctx, int id, String title, String msg) {
        try {
            NotificationManager nm = (NotificationManager) ctx.getSystemService(Context.NOTIFICATION_SERVICE);
            Notification.Builder nb;
            if (Build.VERSION.SDK_INT >= 26) {
                NotificationChannel ch = new NotificationChannel("recallo", "Recallo",
                    NotificationManager.IMPORTANCE_HIGH);
                ch.setSound(null, null);
                ch.enableVibration(false);
                nm.createNotificationChannel(ch);
                nb = new Notification.Builder(ctx, "recallo");
            } else {
                nb = new Notification.Builder(ctx);
            }
            Intent open = new Intent(ctx, MainActivity.class);
            PendingIntent pi = PendingIntent.getActivity(ctx, 0, open,
                PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
            nb.setSmallIcon(R.drawable.ic_cards).setContentTitle(title).setContentText(msg)
                .setAutoCancel(true).setContentIntent(pi);
            nm.notify(id, nb.build());
        } catch (Exception e) { }
    }

    PendingIntent alarmPI() {
        return PendingIntent.getBroadcast(this, 5, new Intent(this, FocusReceiver.class),
            PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
    }

    void setAlarm(long ms) {
        try {
            AlarmManager am = (AlarmManager) getSystemService(Context.ALARM_SERVICE);
            am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, System.currentTimeMillis() + ms, alarmPI());
        } catch (Exception e) { }
    }

    void cancelAlarm() {
        try {
            AlarmManager am = (AlarmManager) getSystemService(Context.ALARM_SERVICE);
            am.cancel(alarmPI());
        } catch (Exception e) { }
    }

    boolean screenOn() {
        PowerManager pm = (PowerManager) getSystemService(Context.POWER_SERVICE);
        return pm.isInteractive();
    }

    // ---------------- THEME + HELPERS ----------------
    void initTheme() {
        dark = (getResources().getConfiguration().uiMode & Configuration.UI_MODE_NIGHT_MASK)
            == Configuration.UI_MODE_NIGHT_YES;
        if (dark) {
            TX = "#FFFFFF"; SUB = "#B8B5D9"; GLASS = "#1FFFFFFF"; CHIP = "#1FFFFFFF";
            NAVBG = "#1F1B4D"; OFF = "#9A97C7"; MUTE = "#8E8BB5"; ACC = "#FF8FC0";
            BG1 = "#0F0C29"; BG2 = "#302B63"; BG3 = "#24243E";
        } else {
            TX = "#1B1745"; SUB = "#6B6890"; GLASS = "#FFFFFF"; CHIP = "#EDE7FF";
            NAVBG = "#FFFFFF"; OFF = "#8E8BB5"; MUTE = "#8E8BB5"; ACC = "#E0357F";
            BG1 = "#FFF1F8"; BG2 = "#F3EDFF"; BG3 = "#EAF4FF";
        }
    }

    int dp(int v) { return (int) (v * getResources().getDisplayMetrics().density); }
    int c(String s) { return Color.parseColor(s); }

    GradientDrawable rounded(int color, int r) {
        GradientDrawable g = new GradientDrawable();
        g.setColor(color);
        g.setCornerRadius(dp(r));
        return g;
    }

    GradientDrawable grad(String a, String b, int r) {
        GradientDrawable g = new GradientDrawable(GradientDrawable.Orientation.TL_BR,
            new int[]{c(a), c(b)});
        g.setCornerRadius(dp(r));
        return g;
    }

    LinearLayout.LayoutParams lp(int w, int h, int l, int t, int r, int b) {
        LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(w, h);
        p.setMargins(l, t, r, b);
        return p;
    }

    TextView text(String t, int size, String color, boolean bold) {
        TextView tv = new TextView(this);
        tv.setText(t);
        tv.setTextSize(size);
        tv.setTextColor(c(color));
        if (bold) tv.setTypeface(Typeface.DEFAULT_BOLD);
        return tv;
    }

    Button pill(String t, String color) {
        Button b = new Button(this);
        b.setText(t);
        b.setAllCaps(false);
        b.setTextColor(Color.WHITE);
        b.setTextSize(16);
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setBackground(rounded(c(color), 30));
        b.setStateListAnimator(null);
        b.setMinHeight(dp(56));
        b.setOnTouchListener((v, e) -> {
            int a = e.getAction();
            if (a == MotionEvent.ACTION_DOWN) {
                v.animate().scaleX(0.95f).scaleY(0.95f).setDuration(80).start();
            } else if (a == MotionEvent.ACTION_UP || a == MotionEvent.ACTION_CANCEL) {
                v.animate().scaleX(1f).scaleY(1f).setDuration(120).start();
            }
            return false;
        });
        return b;
    }

    EditText field(String hint) {
        EditText e = new EditText(this);
        e.setHint(hint);
        return e;
    }

    LinearLayout dialogBox(View... vs) {
        LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setPadding(dp(24), dp(8), dp(24), 0);
        for (View v : vs) box.addView(v);
        return box;
    }

    void roundView(View v, final int r) {
        v.setOutlineProvider(new ViewOutlineProvider() {
            @Override
            public void getOutline(View view, Outline o) {
                o.setRoundRect(0, 0, view.getWidth(), view.getHeight(), dp(r));
            }
        });
        v.setClipToOutline(true);
    }

    List<String[]> read(String key) {
        List<String[]> out = new ArrayList<>();
        try {
            JSONArray a = new JSONArray(sp.getString(key, "[]"));
            for (int i = 0; i < a.length(); i++) {
                JSONArray r = a.getJSONArray(i);
                String[] s = new String[r.length()];
                for (int j = 0; j < s.length; j++) s[j] = r.getString(j);
                out.add(s);
            }
        } catch (Exception e) { }
        return out;
    }

    void write(String key, List<String[]> l) {
        try {
            JSONArray a = new JSONArray();
            for (String[] s : l) {
                JSONArray r = new JSONArray();
                for (String x : s) r.put(x);
                a.put(r);
            }
            sp.edit().putString(key, a.toString()).apply();
        } catch (Exception e) { }
    }

    void bump() {
        long day = System.currentTimeMillis() / 86400000L;
        long last = sp.getLong("last", -5);
        int s = sp.getInt("streak", 0);
        if (day != last) {
            s = (day == last + 1) ? s + 1 : 1;
            sp.edit().putInt("streak", s).putLong("last", day).apply();
        }
        refreshStreak();
    }

    void refreshStreak() {
        tvStreak.setText("\uD83D\uDD25 " + sp.getInt("streak", 0));
    }

    LinearLayout page() {
        LinearLayout ll = new LinearLayout(this);
        ll.setOrientation(LinearLayout.VERTICAL);
        ll.setPadding(dp(20), dp(8), dp(20), dp(16));
        content.removeAllViews();
        content.addView(ll);
        if (animateNext) {
            animateNext = false;
            content.scrollTo(0, 0);
            ll.setAlpha(0f);
            ll.setTranslationY(dp(28));
            ll.animate().alpha(1f).translationY(0f).setDuration(340)
                .setInterpolator(new DecelerateInterpolator()).start();
        }
        return ll;
    }

    String quote() {
        String[] q = {
            "Rest, recharge, then rise again. \u2728",
            "Small steps every day beat big plans someday. \uD83D\uDE80",
            "Your future self is watching. Make them proud. \uD83C\uDF1F",
            "Tired is a signal to rest, not to quit. \uD83D\uDCAA",
            "Choose what you want most over what you want now. \uD83C\uDFAF",
            "One more chapter. One more question. One more win. \uD83D\uDD25",
            "Progress, not perfection. Keep showing up. \uD83D\uDC9C"};
        return q[Calendar.getInstance().get(Calendar.DAY_OF_WEEK) - 1];
    }

    Bitmap loadBmp(String path, int max) {
        try {
            BitmapFactory.Options o = new BitmapFactory.Options();
            o.inJustDecodeBounds = true;
            BitmapFactory.decodeFile(path, o);
            int s = 1;
            while (o.outWidth / s > max * 2 || o.outHeight / s > max * 2) s *= 2;
            BitmapFactory.Options o2 = new BitmapFactory.Options();
            o2.inSampleSize = s;
            Bitmap b = BitmapFactory.decodeFile(path, o2);
            if (b == null) return null;
            int ori = new ExifInterface(path).getAttributeInt(ExifInterface.TAG_ORIENTATION, 1);
            int deg = ori == 6 ? 90 : (ori == 3 ? 180 : (ori == 8 ? 270 : 0));
            if (deg != 0) {
                Matrix m = new Matrix();
                m.postRotate(deg);
                b = Bitmap.createBitmap(b, 0, 0, b.getWidth(), b.getHeight(), m, true);
            }
            return b;
        } catch (Exception | OutOfMemoryError e) {
            return null;
        }
    }    // ---------------- CLASS + SUBJECTS ----------------
    String[] defaultSubs(String cl) {
        if (cl.equals("Class 6-8"))
            return new String[]{"Maths", "Science", "English", "Social Science", "Hindi"};
        if (cl.equals("Class 9-10"))
            return new String[]{"Maths", "Science", "Social Science", "English", "Hindi"};
        if (cl.equals("Class 11-12 Science"))
            return new String[]{"Physics", "Chemistry", "Maths", "Biology", "English"};
        if (cl.equals("Class 11-12 Commerce"))
            return new String[]{"Accountancy", "Business Studies", "Economics", "Maths", "English"};
        return new String[]{"Maths", "Programming", "Economics", "English", "General"};
    }

    void addCard(String s, String q, String a) {
        cards.add(new String[]{s, q, a, "0"});
    }

    void seedFor(String cl) {
        if (sp.getBoolean("seed7_" + cl, false)) return;
        if (cl.equals("Class 6-8")) {
            addCard("Maths", "Value of \u03C0 (approx)?", "3.14");
            addCard("Maths", "What is \u221A144?", "12");
            addCard("Maths", "What is 7\u00B2?", "49");
            addCard("Maths", "Hard: LCM of 12 and 18?", "36");
            addCard("Science", "Which gas do plants absorb?", "Carbon dioxide (CO\u2082)");
            addCard("Science", "Chemical formula of water?", "H\u2082O");
            addCard("Science", "Hard: Which part of a plant cell makes food?", "Chloroplast");
            addCard("English", "Synonym of 'big'?", "Large");
            addCard("English", "Antonym of 'ancient'?", "Modern");
            addCard("English", "Hard: Plural of 'criterion'?", "Criteria");
            addCard("Social Science", "First Prime Minister of India?", "Jawaharlal Nehru");
            addCard("Social Science", "Longest river in India?", "Ganga");
            addCard("Social Science", "Hard: Which empire built the Red Fort?", "Mughal Empire (Shah Jahan)");
            addCard("Hindi", "Hindi word for 'sun'?", "Suraj");
            addCard("Hindi", "Opposite of 'din' (day)?", "Raat (night)");
        } else if (cl.equals("Class 9-10")) {
            addCard("Maths", "Area of a circle?", "\u03C0r\u00B2");
            addCard("Maths", "(a + b)\u00B2 = ?", "a\u00B2 + 2ab + b\u00B2");
            addCard("Maths", "Quadratic formula?", "x = (\u2212b \u00B1 \u221A(b\u00B2 \u2212 4ac)) / 2a");
            addCard("Maths", "Hard: sin\u00B2\u03B8 + cos\u00B2\u03B8 = ?", "1");
            addCard("Science", "SI unit of force?", "Newton (N)");
            addCard("Science", "Formula for speed?", "Distance \u00F7 Time");
            addCard("Science", "Hard: Newton's second law?", "F = m \u00D7 a");
            addCard("Social Science", "Year India became independent?", "1947");
            addCard("Social Science", "Chairman of the Drafting Committee of the Constitution?", "Dr B. R. Ambedkar");
            addCard("Social Science", "Hard: The French Revolution began in?", "1789");
            addCard("English", "Past tense of 'go'?", "Went");
            addCard("English", "Hard: What is an oxymoron?", "Two opposite words together, like 'deafening silence'");
            addCard("Hindi", "Hindi word for 'water'?", "Jal / Paani");
            addCard("Hindi", "Hard: 'Alankar' means?", "Figure of speech (ornament)");
        } else if (cl.equals("Class 11-12 Science")) {
            addCard("Physics", "SI unit of power?", "Watt (W)");
            addCard("Physics", "Kinetic energy formula?", "\u00BD m v\u00B2");
            addCard("Physics", "Ohm's law?", "V = I R");
            addCard("Physics", "Hard: Escape velocity of Earth (approx)?", "11.2 km/s");
            addCard("Chemistry", "Atomic number of Carbon?", "6");
            addCard("Chemistry", "Avogadro's number?", "6.022 \u00D7 10\u00B2\u00B3");
            addCard("Chemistry", "Hard: Hybridisation of carbon in CH\u2084?", "sp\u00B3");
            addCard("Maths", "d/dx (sin x) = ?", "cos x");
            addCard("Maths", "\u222B (1/x) dx = ?", "ln|x| + C");
            addCard("Maths", "Hard: lim (x\u21920) sin x / x = ?", "1");
            addCard("Maths", "Hard: e^(i\u03C0) + 1 = ?", "0");
            addCard("Biology", "Powerhouse of the cell?", "Mitochondria");
            addCard("Biology", "Number of chromosomes in a human cell?", "46");
            addCard("Biology", "Hard: Enzyme that unwinds DNA?", "Helicase");
            addCard("English", "Who wrote Hamlet?", "William Shakespeare");
            addCard("English", "Hard: Meaning of 'ephemeral'?", "Lasting a very short time");
        } else if (cl.equals("Class 11-12 Commerce")) {
            addCard("Accountancy", "Accounting equation?", "Assets = Liabilities + Equity");
            addCard("Accountancy", "Hard: Straight-line depreciation?", "(Cost \u2212 Scrap value) \u00F7 Useful life");
            addCard("Business Studies", "SWOT stands for?", "Strengths, Weaknesses, Opportunities, Threats");
            addCard("Business Studies", "Hard: Who gave the 14 principles of management?", "Henri Fayol");
            addCard("Economics", "What is GDP?", "Total value of goods and services produced in a country");
            addCard("Economics", "Law of demand?", "Price \u2191, quantity demanded \u2193");
            addCard("Economics", "Hard: Price elasticity of demand?", "% change in quantity \u00F7 % change in price");
            addCard("Maths", "15% of 200?", "30");
            addCard("Maths", "Hard: Compound interest amount?", "A = P(1 + r/n)^(nt)");
            addCard("English", "Who wrote Hamlet?", "William Shakespeare");
        } else {
            addCard("Maths", "\u222B (1/x) dx = ?", "ln|x| + C");
            addCard("Maths", "Derivative of e^x?", "e^x");
            addCard("Maths", "Hard: Determinant of [[a, b], [c, d]]?", "ad \u2212 bc");
            addCard("Programming", "CPU stands for?", "Central Processing Unit");
            addCard("Programming", "Hard: Time complexity of binary search?", "O(log n)");
            addCard("Economics", "Law of demand?", "Price \u2191, quantity demanded \u2193");
            addCard("Economics", "Hard: What is opportunity cost?", "Value of the next best alternative given up");
            addCard("English", "What is a thesis statement?", "The main argument of an essay");
            addCard("General", "GPA stands for?", "Grade Point Average");
        }
        notes.add(new String[]{defaultSubs(cl)[0], "Welcome to Recallo",
            "Write notes here, or add a photo of your handwritten notes. Tap a note to open it."});
        if (tasks.isEmpty()) {
            tasks.add(new String[]{"Review 10 flashcards", "0"});
            tasks.add(new String[]{"Take a Test yourself quiz", "0"});
            write("t4", tasks);
        }
        write("c4", cards);
        write("n4", notes);
        sp.edit().putBoolean("seed7_" + cl, true).apply();
    }

    List<String[]> subjCards() {
        List<String[]> l = new ArrayList<>();
        for (String[] s : cards) if (s[0].equals(sub)) l.add(s);
        return l;
    }

    void ensureSub() {
        if (subs.isEmpty()) return;
        boolean ok = false;
        for (String[] s : subs) if (s[0].equals(sub)) ok = true;
        if (!ok) sub = subs.get(0)[0];
    }

    View subjectBar(final Runnable onPick) {
        HorizontalScrollView hs = new HorizontalScrollView(this);
        hs.setHorizontalScrollBarEnabled(false);
        LinearLayout row = new LinearLayout(this);
        for (final String[] s : subs) {
            boolean on = s[0].equals(sub);
            TextView chip = text(s[0], 14, on ? "#FFFFFF" : SUB, true);
            chip.setPadding(dp(16), dp(9), dp(16), dp(9));
            chip.setBackground(on ? grad("#FF4F9A", "#7C3AED", 20) : rounded(c(CHIP), 20));
            chip.setOnClickListener(v -> {
                sub = s[0];
                idx = 0;
                showAns = false;
                qCard = null;
                onPick.run();
            });
            chip.setOnLongClickListener(v -> {
                if (subs.size() <= 1) return true;
                new AlertDialog.Builder(this).setTitle("Remove " + s[0] + "?")
                    .setMessage("Its cards and notes stay saved.")
                    .setPositiveButton("Remove", (d, x) -> {
                        subs.remove(s);
                        write("s4", subs);
                        ensureSub();
                        qCard = null;
                        onPick.run();
                    }).setNegativeButton("Cancel", null).show();
                return true;
            });
            row.addView(chip, lp(W, W, 0, 0, dp(8), 0));
        }
        TextView plus = text("+ Subject", 14, ACC, true);
        plus.setPadding(dp(16), dp(9), dp(16), dp(9));
        plus.setBackground(rounded(c("#33FF4F9A"), 20));
        plus.setOnClickListener(v -> {
            final EditText e = field("Subject name");
            new AlertDialog.Builder(this).setTitle("New subject").setView(dialogBox(e))
                .setPositiveButton("Add", (d, x) -> {
                    String n = e.getText().toString().trim();
                    if (n.isEmpty()) return;
                    subs.add(new String[]{n});
                    sub = n;
                    idx = 0;
                    qCard = null;
                    write("s4", subs);
                    onPick.run();
                }).setNegativeButton("Cancel", null).show();
        });
        row.addView(plus);
        hs.addView(row);
        return hs;
    }

    String greet() {
        int h = Calendar.getInstance().get(Calendar.HOUR_OF_DAY);
        String g = h < 12 ? "Good morning" : (h < 17 ? "Good afternoon" : (h < 21 ? "Good evening" : "Good night"));
        return g + (name == null ? "" : ", " + name) + " \uD83D\uDC4B";
    }

    void showNamePage() {
        LinearLayout ll = page();
        ll.addView(text("Welcome to Recallo \u2728", 26, TX, true));
        ll.addView(text("First, what's your first name?", 15, SUB, false), lp(M, W, 0, dp(4), 0, dp(20)));
        final EditText e = field("Your first name");
        e.setTextColor(c(TX));
        e.setHintTextColor(c(MUTE));
        e.setTextSize(20);
        e.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_FLAG_CAP_WORDS);
        if (name != null) e.setText(name);
        ll.addView(e, lp(M, W, 0, 0, 0, dp(20)));
        Button go = pill(name == null ? "Continue" : "Save name", "#FF4F9A");
        go.setOnClickListener(v -> {
            String n = e.getText().toString().trim();
            if (n.isEmpty()) {
                Toast.makeText(this, "Type your name", Toast.LENGTH_SHORT).show();
                return;
            }
            name = n;
            sp.edit().putString("name", n).apply();
            tvHello.setText(greet());
            selectTab(tab);
        });
        ll.addView(go, lp(M, dp(58), 0, 0, 0, 0));
    }

    void showSettings() {
        animateNext = true;
        LinearLayout ll = page();
        ll.addView(text("Settings \u2699", 24, TX, true), lp(M, W, 0, 0, 0, dp(16)));
        ll.addView(text("Name", 13, SUB, true));
        ll.addView(text(name == null ? "-" : name, 20, TX, true), lp(M, W, 0, 0, 0, dp(8)));
        Button en = pill("Change name", "#3A3380");
        en.setOnClickListener(v -> showNamePage());
        ll.addView(en, lp(M, dp(58), 0, 0, 0, dp(20)));
        ll.addView(text("Class", 13, SUB, true));
        ll.addView(text(cls == null ? "-" : cls, 20, TX, true), lp(M, W, 0, 0, 0, dp(8)));
        Button ec = pill("Change class", "#7C3AED");
        ec.setOnClickListener(v -> showClassPicker());
        ll.addView(ec, lp(M, dp(58), 0, 0, 0, dp(20)));
        ll.addView(text("Theme follows your phone's light or dark mode.", 13, SUB, false),
            lp(M, W, 0, 0, 0, dp(20)));
        Button back = pill("Back to study", "#FF4F9A");
        back.setOnClickListener(v -> selectTab(tab));
        ll.addView(back, lp(M, dp(58), 0, 0, 0, 0));
    }

    void showClassPicker() {
        animateNext = true;
        LinearLayout ll = page();
        ll.addView(text("Which class are you in?", 26, TX, true));
        ll.addView(text("We'll set up your subjects.", 15, SUB, false),
            lp(M, W, 0, dp(4), 0, dp(20)));
        for (final String cl : CLASSES) {
            Button b = pill(cl, "#3A3380");
            b.setOnClickListener(v -> setClass(cl));
            ll.addView(b, lp(M, W, 0, 0, 0, dp(10)));
        }
    }

    void setClass(String cl) {
        cls = cl;
        sp.edit().putString("cls", cl).apply();
        subs = new ArrayList<>();
        for (String s : defaultSubs(cl)) subs.add(new String[]{s});
        write("s4", subs);
        sub = subs.get(0)[0];
        seedFor(cl);
        tvClass.setText(cl + " \u25BE");
        qCard = null;
        idx = 0;
        showAns = false;
        selectTab(0);
    }    // ---------------- CARDS ----------------
    void showCards() {
        LinearLayout ll = page();
        ll.addView(subjectBar(() -> showCards()), lp(M, W, 0, 0, 0, dp(12)));
        final List<String[]> list = subjCards();
        int known = 0;
        for (String[] s : list) if (s[3].equals("1")) known++;
        ll.addView(text("\u2705  " + known + "/" + list.size() + " mastered   \u2022   tap the card to flip",
            13, SUB, false), lp(M, W, 0, 0, 0, dp(12)));

        final LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setGravity(Gravity.CENTER);
        box.setPadding(dp(26), dp(30), dp(26), dp(30));
        box.setMinimumHeight(dp(280));
        box.setElevation(dp(12));
        box.setCameraDistance(12000f * getResources().getDisplayMetrics().density);
        box.setBackground(grad("#FF4F9A", "#7C3AED", 30));
        TextView label = text("", 12, "#D9FFFFFF", true);
        label.setLetterSpacing(0.2f);
        TextView body = text("", 26, "#FFFFFF", true);
        body.setGravity(Gravity.CENTER);
        if (list.isEmpty()) {
            label.setText(sub.toUpperCase());
            body.setText("No cards in " + sub + " yet. Tap + Add card!");
        } else {
            if (idx >= list.size()) idx = 0;
            String[] cd = list.get(idx);
            label.setText((showAns ? "ANSWER" : "QUESTION") + "  \u2022  " + sub.toUpperCase());
            body.setText(showAns ? cd[2] : cd[1]);
        }
        box.addView(label);
        box.addView(body, lp(M, W, 0, dp(24), 0, dp(8)));
        box.setOnClickListener(v -> {
            if (list.isEmpty()) return;
            box.animate().rotationY(90f).setDuration(140).withEndAction(() -> {
                showAns = !showAns;
                animMode = 1;
                showCards();
            }).start();
        });
        ll.addView(box, lp(M, W, 0, 0, 0, dp(20)));
        if (animMode == 1) {
            box.setRotationY(-90f);
            box.animate().rotationY(0f).setDuration(140).start();
        } else if (animMode == 2) {
            box.setAlpha(0f);
            box.animate().alpha(1f).setDuration(220).start();
        }
        animMode = 0;

        LinearLayout row = new LinearLayout(this);
        Button again = pill("Again", "#FF5C7A");
        Button got = pill("Got it \u2713", "#14B8A6");
        row.addView(again, lp(0, dp(58), 0, 0, dp(8), 0));
        row.addView(got, lp(0, dp(58), dp(8), 0, 0, 0));
        ((LinearLayout.LayoutParams) again.getLayoutParams()).weight = 1f;
        ((LinearLayout.LayoutParams) got.getLayoutParams()).weight = 1f;
        again.setOnClickListener(v -> answerCard(false));
        got.setOnClickListener(v -> answerCard(true));
        ll.addView(row);

        Button add = pill("+ Add card", "#7C3AED");
        add.setOnClickListener(v -> cardDialog());
        ll.addView(add, lp(M, dp(58), 0, dp(16), 0, 0));

        TextView del = text("Delete this card", 13, MUTE, false);
        del.setGravity(Gravity.CENTER);
        del.setPadding(0, dp(16), 0, dp(8));
        del.setOnClickListener(v -> {
            final List<String[]> l = subjCards();
            if (l.isEmpty() || idx >= l.size()) return;
            new AlertDialog.Builder(this).setTitle("Delete this card?")
                .setPositiveButton("Delete", (d, x) -> {
                    cards.remove(l.get(idx));
                    idx = 0;
                    showAns = false;
                    qCard = null;
                    write("c4", cards);
                    showCards();
                }).setNegativeButton("Cancel", null).show();
        });
        ll.addView(del, lp(M, W, 0, 0, 0, 0));
    }

    void answerCard(boolean got) {
        List<String[]> l = subjCards();
        if (l.isEmpty()) return;
        if (idx >= l.size()) idx = 0;
        l.get(idx)[3] = got ? "1" : "0";
        if (got) bump();
        write("c4", cards);
        int n = l.size();
        for (int i = 0; i < n; i++) {
            idx = (idx + 1) % n;
            if (l.get(idx)[3].equals("0")) break;
        }
        showAns = false;
        animMode = 2;
        showCards();
    }

    void cardDialog() {
        final EditText q = field("Question");
        final EditText a = field("Answer");
        new AlertDialog.Builder(this).setTitle("New card in " + sub).setView(dialogBox(q, a))
            .setPositiveButton("Add", (d, x) -> {
                String qs = q.getText().toString().trim();
                String as = a.getText().toString().trim();
                if (qs.isEmpty() || as.isEmpty()) {
                    Toast.makeText(this, "Fill both fields", Toast.LENGTH_SHORT).show();
                    return;
                }
                cards.add(new String[]{sub, qs, as, "0"});
                idx = subjCards().size() - 1;
                showAns = false;
                qCard = null;
                write("c4", cards);
                showCards();
            }).setNegativeButton("Cancel", null).show();
    }

    // ---------------- QUIZ ----------------
    List<String> makeOpts(String[] card) {
        String right = card[2];
        List<String> same = new ArrayList<>();
        List<String> other = new ArrayList<>();
        for (String[] cd : cards) {
            String a = cd[2];
            if (a.equals(right) || same.contains(a) || other.contains(a)) continue;
            if (cd[0].equals(card[0])) same.add(a); else other.add(a);
        }
        Collections.shuffle(same);
        Collections.shuffle(other);
        List<String> o = new ArrayList<>();
        o.add(right);
        for (String a : same) if (o.size() < 4) o.add(a);
        for (String a : other) if (o.size() < 4) o.add(a);
        Collections.shuffle(o);
        return o;
    }

    void newQuiz() {
        List<String[]> l = subjCards();
        qCard = l.get(rnd.nextInt(l.size()));
        opts = makeOpts(qCard);
        answered = false;
        picked = null;
    }

    void showQuiz() {
        LinearLayout ll = page();
        ll.addView(subjectBar(() -> {
            qCard = null;
            showQuiz();
        }), lp(M, W, 0, 0, 0, dp(12)));
        Button tb = pill("\uD83D\uDCDD Test yourself", "#FF4F9A");
        tb.setOnClickListener(v -> {
            animateNext = true;
            showTestSetup();
        });
        ll.addView(tb, lp(M, dp(54), 0, 0, 0, dp(14)));
        if (subjCards().isEmpty() || cards.size() < 3) {
            ll.addView(text("Add cards for " + sub + " first. You need at least 3 cards in total for quiz mode.",
                16, TX, true));
            return;
        }
        if (qCard == null || !cards.contains(qCard) || !qCard[0].equals(sub) || opts.isEmpty()) newQuiz();
        final String right = qCard[2];

        ll.addView(text("\uD83C\uDFAF  Score " + quizScore + "/" + quizTotal, 14, SUB, true),
            lp(M, W, 0, 0, 0, dp(12)));
        TextView qv = text(qCard[1], 24, "#FFFFFF", true);
        qv.setGravity(Gravity.CENTER);
        qv.setPadding(dp(24), dp(36), dp(24), dp(36));
        qv.setBackground(grad("#7C3AED", "#2BD2FF", 28));
        ll.addView(qv, lp(M, W, 0, 0, 0, dp(18)));

        for (final String o : opts) {
            String color = "#3A3380";
            if (answered) {
                if (o.equals(right)) color = "#14B8A6";
                else if (o.equals(picked)) color = "#FF5C7A";
                else color = "#2B2560";
            }
            Button b = pill(o, color);
            b.setOnClickListener(v -> {
                if (answered) return;
                answered = true;
                picked = o;
                quizTotal++;
                if (o.equals(right)) {
                    quizScore++;
                    bump();
                }
                showQuiz();
            });
            ll.addView(b, lp(M, W, 0, 0, 0, dp(10)));
        }
        if (answered) {
            Button next = pill("Next question \u2192", "#FF4F9A");
            next.setOnClickListener(v -> {
                newQuiz();
                animateNext = true;
                showQuiz();
            });
            ll.addView(next, lp(M, W, 0, dp(8), 0, 0));
        }
    }

    // ---------------- TEST YOURSELF ----------------
    void showTestSetup() {
        LinearLayout ll = page();
        ll.addView(text("Test yourself \uD83D\uDCDD", 24, TX, true), lp(M, W, 0, 0, 0, dp(6)));
        ll.addView(text("Answer every question first. Your score and mistakes show at the end. No hints!",
            14, SUB, false), lp(M, W, 0, 0, 0, dp(18)));
        int n1 = Math.min(10, subjCards().size());
        int n2 = Math.min(10, cards.size());
        Button b1 = pill("This subject: " + sub + " (" + n1 + " questions)", "#7C3AED");
        b1.setOnClickListener(v -> startTest(false));
        ll.addView(b1, lp(M, W, 0, 0, 0, dp(10)));
        Button b2 = pill("Mixed test: all subjects (" + n2 + " questions)", "#FF4F9A");
        b2.setOnClickListener(v -> startTest(true));
        ll.addView(b2, lp(M, W, 0, 0, 0, dp(10)));
        Button back = pill("Back to quiz", "#2B2560");
        back.setOnClickListener(v -> showQuiz());
        ll.addView(back, lp(M, W, 0, 0, 0, 0));
    }

    void startTest(boolean all) {
        List<String[]> pool = new ArrayList<>(all ? cards : subjCards());
        if (pool.isEmpty() || cards.size() < 4) {
            Toast.makeText(this, "Add more cards first (at least 4 in total)", Toast.LENGTH_LONG).show();
            return;
        }
        Collections.shuffle(pool);
        testQs = new ArrayList<>(pool.subList(0, Math.min(10, pool.size())));
        tIdx = 0;
        tScore = 0;
        tWrong = new ArrayList<>();
        tWrongPick = new ArrayList<>();
        testDone = false;
        tOpts = makeOpts(testQs.get(0));
        animateNext = true;
        showTest();
    }

    void showTest() {
        if (tIdx >= testQs.size()) {
            showTestResult();
            return;
        }
        LinearLayout ll = page();
        final String[] q = testQs.get(tIdx);
        ll.addView(text("Question " + (tIdx + 1) + " of " + testQs.size(), 14, SUB, true),
            lp(M, W, 0, 0, 0, dp(8)));
        LinearLayout bar = new LinearLayout(this);
        bar.setBackground(rounded(c(CHIP), 6));
        View fill = new View(this);
        fill.setBackground(grad("#FF4F9A", "#7C3AED", 6));
        bar.addView(fill, new LinearLayout.LayoutParams(0, dp(8), tIdx + 1));
        bar.addView(new View(this), new LinearLayout.LayoutParams(0, dp(8), testQs.size() - tIdx - 1));
        ll.addView(bar, lp(M, dp(8), 0, 0, 0, dp(16)));

        TextView qv = text(q[1], 24, "#FFFFFF", true);
        qv.setGravity(Gravity.CENTER);
        qv.setPadding(dp(24), dp(34), dp(24), dp(34));
        qv.setBackground(grad("#FF4F9A", "#7C3AED", 28));
        ll.addView(qv, lp(M, W, 0, 0, 0, dp(18)));
        for (final String o : tOpts) {
            Button b = pill(o, "#3A3380");
            b.setOnClickListener(v -> {
                if (o.equals(q[2])) {
                    tScore++;
                } else {
                    tWrong.add(q);
                    tWrongPick.add(o);
                }
                tIdx++;
                if (tIdx < testQs.size()) tOpts = makeOpts(testQs.get(tIdx));
                animateNext = true;
                showTest();
            });
            ll.addView(b, lp(M, W, 0, 0, 0, dp(10)));
        }
    }

    void showTestResult() {
        LinearLayout ll = page();
        int total = Math.max(1, testQs.size());
        int pct = tScore * 100 / total;
        if (!testDone) {
            testDone = true;
            bump();
        }
        String msg = pct >= 80 ? "Legend! \uD83D\uDD25" : (pct >= 50 ? "Solid. Keep going \uD83D\uDCAA" : "Time to revise \uD83D\uDCDA");
        LinearLayout card = new LinearLayout(this);
        card.setOrientation(LinearLayout.VERTICAL);
        card.setGravity(Gravity.CENTER);
        card.setPadding(dp(24), dp(30), dp(24), dp(30));
        card.setBackground(grad("#FF4F9A", "#7C3AED", 30));
        card.setElevation(dp(10));
        card.addView(text(tScore + " / " + total, 44, "#FFFFFF", true));
        card.addView(text(pct + "%", 22, "#FFFFFF", true));
        card.addView(text(msg, 18, "#FFFFFF", true), lp(W, W, 0, dp(8), 0, 0));
        ll.addView(card, lp(M, W, 0, 0, 0, dp(18)));

        if (!tWrong.isEmpty()) {
            ll.addView(text("Review your mistakes", 18, TX, true), lp(M, W, 0, 0, 0, dp(10)));
        }
        for (int i = 0; i < tWrong.size(); i++) {
            LinearLayout item = new LinearLayout(this);
            item.setOrientation(LinearLayout.VERTICAL);
            item.setPadding(dp(18), dp(14), dp(18), dp(14));
            item.setBackground(rounded(c(GLASS), 20));
            item.setElevation(dark ? 0 : dp(3));
            item.addView(text(tWrong.get(i)[1], 16, TX, true));
            item.addView(text("Your answer: " + tWrongPick.get(i), 14, "#FF5C7A", false), lp(M, W, 0, dp(6), 0, 0));
            item.addView(text("Correct: " + tWrong.get(i)[2], 14, "#14B8A6", true), lp(M, W, 0, dp(2), 0, 0));
            ll.addView(item, lp(M, W, 0, 0, 0, dp(10)));
        }
        Button again = pill("Try again", "#FF4F9A");
        again.setOnClickListener(v -> showTestSetup());
        ll.addView(again, lp(M, dp(58), 0, dp(8), 0, dp(10)));
        Button back = pill("Back to quiz", "#2B2560");
        back.setOnClickListener(v -> {
            animateNext = true;
            showQuiz();
        });
        ll.addView(back, lp(M, dp(58), 0, 0, 0, 0));
    }

    // ---------------- NOTES ----------------
    void showNotes() {
        LinearLayout ll = page();
        ll.addView(subjectBar(() -> showNotes()), lp(M, W, 0, 0, 0, dp(14)));
        ll.addView(text("Notes \u2022 " + sub, 22, TX, true), lp(M, W, 0, 0, 0, dp(12)));
        int shown = 0;
        for (final String[] n : notes) {
            if (!n[0].equals(sub)) continue;
            shown++;
            final boolean hasImg = n.length > 3 && !n[3].isEmpty();
            LinearLayout item = new LinearLayout(this);
            item.setOrientation(LinearLayout.VERTICAL);
            item.setPadding(dp(18), dp(16), dp(18), dp(16));
            item.setBackground(rounded(c(GLASS), 22));
            item.setElevation(dark ? 0 : dp(3));
            if (hasImg) {
                Bitmap bm = loadBmp(n[3], 600);
                if (bm != null) {
                    ImageView iv = new ImageView(this);
                    iv.setImageBitmap(bm);
                    iv.setScaleType(ImageView.ScaleType.CENTER_CROP);
                    roundView(iv, 14);
                    item.addView(iv, lp(M, dp(170), 0, 0, 0, dp(10)));
                }
            }
            item.addView(text((hasImg ? "\uD83D\uDCF7 " : "") + n[1], 18, TX, true));
            if (!n[2].isEmpty()) {
                TextView p = text(n[2], 14, SUB, false);
                p.setMaxLines(2);
                p.setEllipsize(TextUtils.TruncateAt.END);
                item.addView(p, lp(M, W, 0, dp(4), 0, 0));
            }
            item.setOnClickListener(v -> {
                if (hasImg) photoViewer(n); else noteDialog(n);
            });
            ll.addView(item, lp(M, W, 0, 0, 0, dp(10)));
        }
        if (shown == 0) {
            ll.addView(text("No notes in " + sub + " yet. Write one or add a photo!", 15, SUB, false),
                lp(M, W, 0, 0, 0, dp(10)));
        }
        LinearLayout row = new LinearLayout(this);
        Button add = pill("+ New note", "#7C3AED");
        add.setOnClickListener(v -> noteDialog(null));
        Button ph = pill("\uD83D\uDCF7 Photo note", "#FF4F9A");
        ph.setOnClickListener(v -> pickPhoto());
        LinearLayout.LayoutParams p1 = lp(0, dp(58), 0, 0, dp(6), 0);
        p1.weight = 1f;
        LinearLayout.LayoutParams p2 = lp(0, dp(58), dp(6), 0, 0, 0);
        p2.weight = 1f;
        row.addView(add, p1);
        row.addView(ph, p2);
        ll.addView(row, lp(M, W, 0, dp(10), 0, 0));
    }

    void noteDialog(final String[] n) {
        final EditText t = field("Title");
        final EditText b = field("Write your note...");
        b.setMinLines(6);
        b.setGravity(Gravity.TOP);
        b.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_FLAG_MULTI_LINE
            | InputType.TYPE_TEXT_FLAG_CAP_SENTENCES);
        if (n != null) {
            t.setText(n[1]);
            b.setText(n[2]);
        }
        AlertDialog.Builder bd = new AlertDialog.Builder(this)
            .setTitle(n != null ? "Edit note" : "New note in " + sub)
            .setView(dialogBox(t, b))
            .setPositiveButton("Save", (d, x) -> {
                String ts = t.getText().toString().trim();
                String bs = b.getText().toString().trim();
                if (ts.isEmpty() && bs.isEmpty()) return;
                if (ts.isEmpty()) ts = "Untitled";
                if (n != null) {
                    n[1] = ts;
                    n[2] = bs;
                } else {
                    notes.add(0, new String[]{sub, ts, bs});
                }
                write("n4", notes);
                showNotes();
            })
            .setNegativeButton("Cancel", null);
        if (n != null) {
            bd.setNeutralButton("Delete", (d, x) -> {
                notes.remove(n);
                write("n4", notes);
                showNotes();
            });
        }
        bd.show();
    }

    void pickPhoto() {
        Intent i = new Intent(Intent.ACTION_GET_CONTENT);
        i.setType("image/*");
        startActivityForResult(Intent.createChooser(i, "Pick a photo of your notes"), REQ_IMG);
    }

    @Override
    protected void onActivityResult(int rc, int res, Intent data) {
        super.onActivityResult(rc, res, data);
        if (rc == REQ_IMG && res == RESULT_OK && data != null && data.getData() != null) {
            try {
                InputStream in = getContentResolver().openInputStream(data.getData());
                File f = new File(getFilesDir(), "note_" + System.currentTimeMillis() + ".jpg");
                OutputStream out = new FileOutputStream(f);
                byte[] buf = new byte[8192];
                int len;
                while ((len = in.read(buf)) > 0) out.write(buf, 0, len);
                out.close();
                in.close();
                askPhotoTitle(f.getAbsolutePath());
            } catch (Exception e) {
                Toast.makeText(this, "Could not save the photo", Toast.LENGTH_SHORT).show();
            }
        }
    }

    void askPhotoTitle(final String path) {
        final EditText t = field("Title (e.g. Chapter 3 notes)");
        new AlertDialog.Builder(this).setTitle("Name this photo note").setView(dialogBox(t))
            .setCancelable(false)
            .setPositiveButton("Save", (d, x) -> {
                String ts = t.getText().toString().trim();
                if (ts.isEmpty()) ts = "Photo note";
                notes.add(0, new String[]{sub, ts, "", path});
                write("n4", notes);
                selectTab(2);
            })
            .setNegativeButton("Cancel", (d, x) -> new File(path).delete())
            .show();
    }

    void photoViewer(final String[] n) {
        Bitmap bm = loadBmp(n[3], 1400);
        ScrollView sv = new ScrollView(this);
        ImageView iv = new ImageView(this);
        iv.setAdjustViewBounds(true);
        if (bm != null) iv.setImageBitmap(bm);
        sv.addView(iv, new FrameLayout.LayoutParams(M, W));
        new AlertDialog.Builder(this).setTitle(n[1]).setView(sv)
            .setPositiveButton("Close", null)
            .setNeutralButton("Delete", (d, x) -> {
                new File(n[3]).delete();
                notes.remove(n);
                write("n4", notes);
                showNotes();
            }).show();
    }    // ---------------- FOCUS ----------------
    String fmt(long ms) {
        long s = ms / 1000;
        return String.format(Locale.US, "%02d:%02d", s / 60, s % 60);
    }

    void startTimer() {
        if (running) return;
        if (Build.VERSION.SDK_INT >= 33
            && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"}, 7);
        }
        running = true;
        lastSlot = (int) ((totalMs - leftMs) / 300000L);
        setAlarm(leftMs);
        timer = new CountDownTimer(leftMs, 500) {
            @Override public void onTick(long ms) {
                leftMs = ms;
                if (tvTimer != null) tvTimer.setText(fmt(ms));
                int slot = (int) ((totalMs - ms) / 300000L);
                if (slot > lastSlot) {
                    lastSlot = slot;
                    if (!fg && screenOn()) {
                        buzz(MainActivity.this);
                        notifyUser(MainActivity.this, 2, "Eyes off the phone \uD83D\uDCF5",
                            "Your focus session is running. Put the phone down and keep going!");
                    }
                }
            }
            @Override public void onFinish() {
                running = false;
                leftMs = totalMs;
                sp.edit().putInt("sessions", sp.getInt("sessions", 0) + 1).apply();
                bump();
                if (tab == 3 && fg) showFocus();
            }
        }.start();
    }

    void pauseTimer() {
        if (timer != null) timer.cancel();
        running = false;
        cancelAlarm();
    }

    void showFocus() {
        LinearLayout ll = page();
        ll.setGravity(Gravity.CENTER_HORIZONTAL);
        ll.addView(text("Deep focus \uD83E\uDDE0", 22, TX, true));
        ll.addView(text("Phone down. Brain on. Repeat.", 14, SUB, false), lp(W, W, 0, 0, 0, dp(20)));

        LinearLayout ring = new LinearLayout(this);
        ring.setGravity(Gravity.CENTER);
        GradientDrawable og = new GradientDrawable(GradientDrawable.Orientation.TL_BR,
            new int[]{c("#FF4F9A"), c("#7C3AED")});
        og.setShape(GradientDrawable.OVAL);
        ring.setBackground(og);
        ring.setElevation(dp(12));
        tvTimer = text(fmt(leftMs), 52, "#FFFFFF", true);
        ring.addView(tvTimer);
        ll.addView(ring, lp(dp(250), dp(250), 0, 0, 0, dp(24)));

        LinearLayout presets = new LinearLayout(this);
        final int[] mins = {15, 25, 50};
        boolean custom = true;
        for (int k = 0; k < 3; k++) {
            final int m = mins[k];
            boolean on = totalMs == m * 60000L;
            if (on) custom = false;
            Button pb = pill(m + " min", on ? "#FF4F9A" : "#3A3380");
            pb.setOnClickListener(v -> {
                pauseTimer();
                totalMs = m * 60000L;
                leftMs = totalMs;
                showFocus();
            });
            LinearLayout.LayoutParams p = lp(0, W, dp(4), 0, dp(4), 0);
            p.weight = 1f;
            presets.addView(pb, p);
        }
        ll.addView(presets, lp(M, W, 0, 0, 0, dp(10)));

        Button cus = pill("Custom time: " + (totalMs / 60000) + " min", custom ? "#FF4F9A" : "#3A3380");
        cus.setOnClickListener(v -> {
            final EditText e = field("Minutes (1 to 300)");
            e.setInputType(InputType.TYPE_CLASS_NUMBER);
            new AlertDialog.Builder(this).setTitle("Custom timer").setView(dialogBox(e))
                .setPositiveButton("Set", (d, x) -> {
                    try {
                        int mnt = Integer.parseInt(e.getText().toString().trim());
                        if (mnt < 1 || mnt > 300) {
                            Toast.makeText(this, "Pick between 1 and 300", Toast.LENGTH_SHORT).show();
                            return;
                        }
                        pauseTimer();
                        totalMs = mnt * 60000L;
                        leftMs = totalMs;
                        showFocus();
                    } catch (Exception ex) {
                        Toast.makeText(this, "Type a number", Toast.LENGTH_SHORT).show();
                    }
                }).setNegativeButton("Cancel", null).show();
        });
        ll.addView(cus, lp(M, W, 0, 0, 0, dp(16)));

        Button start = pill(running ? "Pause" : "Start focus \uD83D\uDE80", running ? "#FF5C7A" : "#14B8A6");
        start.setOnClickListener(v -> {
            if (running) pauseTimer(); else startTimer();
            showFocus();
        });
        ll.addView(start, lp(M, dp(58), 0, 0, 0, dp(10)));

        Button reset = pill("Reset", "#2B2560");
        reset.setOnClickListener(v -> {
            pauseTimer();
            leftMs = totalMs;
            showFocus();
        });
        ll.addView(reset, lp(M, dp(58), 0, 0, 0, dp(14)));

        ll.addView(text("Sessions completed: " + sp.getInt("sessions", 0), 14, SUB, true));
        TextView info = text("You get a buzz and a sound when time is up. If you leave the app and keep using your phone, you get a nudge every 5 minutes.",
            12, MUTE, false);
        info.setGravity(Gravity.CENTER);
        ll.addView(info, lp(M, W, 0, dp(10), 0, 0));
    }

    // ---------------- TASKS ----------------
    void showTasks() {
        LinearLayout ll = page();
        int left = 0;
        for (String[] s : tasks) if (s[1].equals("0")) left++;
        ll.addView(text("Study plan \u26A1", 22, TX, true));
        ll.addView(text(left + " left   \u2022   tap to tick, press and hold to delete", 13, SUB, false),
            lp(M, W, 0, 0, 0, dp(12)));
        if (tasks.isEmpty()) ll.addView(text("Nothing planned. Add a task!", 15, SUB, false));
        for (int i = 0; i < tasks.size(); i++) {
            final int pos = i;
            boolean done = tasks.get(i)[1].equals("1");
            TextView tv = text((done ? "\u2611   " : "\u2610   ") + tasks.get(i)[0], 17,
                done ? MUTE : TX, true);
            if (done) tv.setPaintFlags(tv.getPaintFlags() | Paint.STRIKE_THRU_TEXT_FLAG);
            tv.setPadding(dp(18), dp(16), dp(18), dp(16));
            tv.setBackground(rounded(c(GLASS), 20));
            tv.setElevation(dark ? 0 : dp(3));
            tv.setOnClickListener(v -> {
                tasks.get(pos)[1] = tasks.get(pos)[1].equals("1") ? "0" : "1";
                if (tasks.get(pos)[1].equals("1")) bump();
                write("t4", tasks);
                showTasks();
            });
            tv.setOnLongClickListener(v -> {
                tasks.remove(pos);
                write("t4", tasks);
                showTasks();
                return true;
            });
            ll.addView(tv, lp(M, W, 0, 0, 0, dp(10)));
        }
        Button add = pill("+ Add task", "#7C3AED");
        add.setOnClickListener(v -> {
            final EditText e = field("e.g. Finish chapter 4");
            new AlertDialog.Builder(this).setTitle("New task").setView(dialogBox(e))
                .setPositiveButton("Add", (d, x) -> {
                    String s = e.getText().toString().trim();
                    if (s.isEmpty()) return;
                    tasks.add(new String[]{s, "0"});
                    write("t4", tasks);
                    showTasks();
                }).setNegativeButton("Cancel", null).show();
        });
        ll.addView(add, lp(M, dp(58), 0, dp(10), 0, 0));
    }

    // ---------------- APP ----------------
    void selectTab(int t) {
        tvTimer = null;
        animateNext = true;
        tvHello.setText(greet());
        if (name == null) {
            showNamePage();
            return;
        }
        if (cls == null) {
            showClassPicker();
            return;
        }
        tab = t;
        ensureSub();
        for (int i = 0; i < 5; i++) {
            boolean on = i == t;
            int col = c(on ? "#FF4F9A" : OFF);
            tabs[i].setTextColor(col);
            icons[i].setTint(col);
            tabs[i].setCompoundDrawables(null, icons[i], null, null);
            tabs[i].setBackground(on ? rounded(c(dark ? "#33FF4F9A" : "#1AFF4F9A"), 18) : null);
        }
        if (t == 0) { animMode = 0; showCards(); }
        else if (t == 1) showQuiz();
        else if (t == 2) showNotes();
        else if (t == 3) showFocus();
        else showTasks();
    }

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        initTheme();
        sp = getSharedPreferences("recallo", MODE_PRIVATE);
        cls = sp.getString("cls", null);
        name = sp.getString("name", null);
        cards = read("c4");
        notes = read("n4");
        tasks = read("t4");
        subs = read("s4");
        if (cls != null && subs.isEmpty()) {
            for (String s : defaultSubs(cls)) subs.add(new String[]{s});
            write("s4", subs);
        }
        if (!subs.isEmpty()) sub = subs.get(0)[0];

        getWindow().setStatusBarColor(c(BG1));
        getWindow().setNavigationBarColor(c(BG3));
        if (!dark) {
            int f = View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR;
            if (Build.VERSION.SDK_INT >= 26) f |= View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;
            getWindow().getDecorView().setSystemUiVisibility(f);
        }

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackground(new GradientDrawable(GradientDrawable.Orientation.TL_BR,
            new int[]{c(BG1), c(BG2), c(BG3)}));

        LinearLayout header = new LinearLayout(this);
        header.setGravity(Gravity.CENTER_VERTICAL);
        header.setPadding(dp(20), dp(22), dp(20), dp(10));
        LinearLayout titles = new LinearLayout(this);
        titles.setOrientation(LinearLayout.VERTICAL);
        tvHello = text(greet(), 22, TX, true);
        titles.addView(tvHello);
        tvQuote = text(quote(), 12, SUB, false);
        tvQuote.setTypeface(Typeface.DEFAULT, Typeface.ITALIC);
        titles.addView(tvQuote, lp(M, W, 0, dp(2), 0, 0));
        tvClass = text(cls == null ? "Pick your class" : cls + " \u25BE", 14, ACC, true);
        tvClass.setPadding(0, dp(4), 0, dp(4));
        tvClass.setOnClickListener(v -> showClassPicker());
        titles.addView(tvClass);
        LinearLayout.LayoutParams tp = new LinearLayout.LayoutParams(0, W, 1f);
        header.addView(titles, tp);
        TextView gear = text("\u2699", 26, TX, false);
        gear.setPadding(dp(12), dp(6), dp(12), dp(6));
        gear.setOnClickListener(v -> showSettings());
        header.addView(gear);
        tvStreak = text("", 16, TX, true);
        tvStreak.setPadding(dp(14), dp(8), dp(14), dp(8));
        tvStreak.setBackground(rounded(c(dark ? "#26FFFFFF" : "#14000000"), 18));
        header.addView(tvStreak);
        root.addView(header, lp(M, W, 0, 0, 0, 0));

        content = new ScrollView(this);
        root.addView(content, new LinearLayout.LayoutParams(M, 0, 1f));

        LinearLayout nav = new LinearLayout(this);
        nav.setPadding(dp(6), dp(6), dp(6), dp(6));
        nav.setBackground(rounded(c(NAVBG), 26));
        nav.setElevation(dp(10));
        String[] labels = {"Cards", "Quiz", "Notes", "Focus", "Tasks"};
        int[] res = {R.drawable.ic_cards, R.drawable.ic_quiz, R.drawable.ic_notes,
            R.drawable.ic_focus, R.drawable.ic_tasks};
        for (int i = 0; i < 5; i++) {
            final int pos = i;
            TextView tv = text(labels[i], 11, OFF, true);
            tv.setGravity(Gravity.CENTER);
            tv.setPadding(0, dp(8), 0, dp(8));
            Drawable d = getResources().getDrawable(res[i], getTheme()).mutate();
            d.setBounds(0, 0, dp(24), dp(24));
            icons[i] = d;
            tv.setCompoundDrawables(null, d, null, null);
            tv.setCompoundDrawablePadding(dp(3));
            tv.setOnClickListener(v -> selectTab(pos));
            tabs[i] = tv;
            nav.addView(tv, new LinearLayout.LayoutParams(0, W, 1f));
        }
        root.addView(nav, lp(M, W, dp(12), dp(4), dp(12), dp(12)));

        final FrameLayout frame = new FrameLayout(this);
        frame.addView(root, new FrameLayout.LayoutParams(M, M));
        final LinearLayout splash = new LinearLayout(this);
        splash.setOrientation(LinearLayout.VERTICAL);
        splash.setGravity(Gravity.CENTER);
        splash.setClickable(true);
        splash.setBackground(new GradientDrawable(GradientDrawable.Orientation.TL_BR,
            new int[]{c(BG1), c(BG2), c(BG3)}));
        ImageView logo = new ImageView(this);
        logo.setImageResource(R.drawable.ic_logo);
        roundView(logo, 28);
        logo.setScaleX(0.6f);
        logo.setScaleY(0.6f);
        logo.animate().scaleX(1f).scaleY(1f).setDuration(700).setInterpolator(new DecelerateInterpolator()).start();
        splash.addView(logo, lp(dp(120), dp(120), 0, 0, 0, dp(18)));
        splash.addView(text("Recallo", 34, TX, true));
        splash.addView(text("Study smarter. Feel better. \u2728", 14, SUB, false), lp(W, W, 0, dp(6), 0, 0));
        frame.addView(splash, new FrameLayout.LayoutParams(M, M));
        frame.postDelayed(() -> splash.animate().alpha(0f).setDuration(450)
            .withEndAction(() -> frame.removeView(splash)).start(), 1500);

        setContentView(frame);
        refreshStreak();
        selectTab(0);
    }

    @Override
    protected void onResume() {
        super.onResume();
        fg = true;
        if (tab == 3 && tvTimer != null) tvTimer.setText(fmt(leftMs));
    }

    @Override
    protected void onPause() {
        super.onPause();
        fg = false;
    }

    @Override
    protected void onDestroy() {
        super.onDestroy();
        if (timer != null) timer.cancel();
    }
}
""")