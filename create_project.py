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
        versionCode 8
        versionName '8.0'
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
        <item name="android:colorAccent">#0E9F6E</item>
        <item name="android:colorControlNormal">#8AA095</item>
        <item name="android:colorControlActivated">#0E9F6E</item>
        <item name="android:textColorPrimary">#0F2A1D</item>
        <item name="android:textColorSecondary">#5B7266</item>
        <item name="android:textColorHint">#8AA095</item>
        <item name="android:textColor">#0F2A1D</item>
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
        <item name="android:colorAccent">#2EE59D</item>
        <item name="android:colorControlNormal">#6F7F75</item>
        <item name="android:colorControlActivated">#2EE59D</item>
        <item name="android:textColorPrimary">#FFFFFF</item>
        <item name="android:textColorSecondary">#A8B8AE</item>
        <item name="android:textColorHint">#6F7F75</item>
        <item name="android:textColor">#FFFFFF</item>
    </style>
</resources>
""")

w("app/src/main/res/drawable/dialog_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#FFFFFF" />
    <corners android:radius="28dp" />
    <stroke android:width="1.5dp" android:color="#6610B981" />
</shape>
""")

w("app/src/main/res/drawable-night/dialog_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#0E1511" />
    <corners android:radius="28dp" />
    <stroke android:width="1.5dp" android:color="#662EE59D" />
</shape>
""")

w("app/src/main/res/drawable/ic_logo.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp"
    android:viewportWidth="108" android:viewportHeight="108">
    <path android:fillColor="#FFFFFF" android:pathData="M0,0 h108 v108 h-108 z" />
    <path android:fillColor="#10B981" android:pathData="M54,70 C44,62 30,60 18,62 L18,28 C30,26 44,28 54,36 Z" />
    <path android:fillColor="#065F46" android:pathData="M54,70 C64,62 78,60 90,62 L90,28 C78,26 64,28 54,36 Z" />
    <path android:strokeColor="#FFFFFF" android:strokeWidth="1.5" android:pathData="M54,36 L54,70" />
    <path android:strokeColor="#FFFFFF" android:strokeWidth="1.8" android:strokeLineCap="round" android:pathData="M25,38 L46,43 M25,46 L46,51 M25,54 L46,59 M62,43 L83,38 M62,51 L83,46 M62,59 L83,54" />
    <path android:fillColor="#34D399" android:pathData="M54,6 C55,11 57,13 62,14 C57,15 55,17 54,22 C53,17 51,15 46,14 C51,13 53,11 54,6 Z" />
    <path android:strokeColor="#0F2A1D" android:strokeWidth="1.8" android:strokeLineCap="round" android:strokeLineJoin="round" android:pathData="M15,95 L15,84 L21,84 L23,86 L23,89 L21,91 L15,91 M19,91 L23,95 M34.7,84 L26.7,84 L26.7,95 L34.7,95 M26.7,89.5 L32.7,89.5 M46.4,84 L38.4,84 L38.4,95 L46.4,95 M50.1,95 L54.1,84 L58.1,95 M51.9,91 L56.3,91 M61.8,84 L61.8,95 L69.8,95 M73.5,84 L73.5,95 L81.5,95 M85.2,84 L93.2,84 L93.2,95 L85.2,95 Z" />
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

w("app/src/main/res/drawable/ic_progress.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFF" android:pathData="M4,12 h4 v8 h-4 z M10,4 h4 v16 h-4 z M16,9 h4 v11 h-4 z" />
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
import java.util.TimeZone;

public class MainActivity extends Activity {

    static final int M = LinearLayout.LayoutParams.MATCH_PARENT;
    static final int W = LinearLayout.LayoutParams.WRAP_CONTENT;
    static final int REQ_IMG = 11;
    static final int DAILY_GOAL = 10;
    static final String[] CLASSES = {"Class 6-8", "Class 9-10", "Class 11-12 Science",
        "Class 11-12 Commerce", "College"};

    SharedPreferences sp;
    List<String[]> cards, notes, tasks, subs;
    List<String[]> review = null;
    String cls, sub = "", name = null;
    ScrollView content;
    TextView[] tabs = new TextView[5];
    Drawable[] icons = new Drawable[5];
    TextView tvStreak, tvTimer, tvClass, tvHello, tvQuote;
    int tab = 0, idx = 0, animMode = 0;
    boolean showAns = false, animateNext = false, fg = true, dark = true, deckDone = false;
    String TX, SUB, GLASS, CHIP, NAVBG, OFF, MUTE, ACC, BG1, BG2, BG3;
    Random rnd = new Random();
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
            TX = "#FFFFFF"; SUB = "#A8B8AE"; GLASS = "#141C17"; CHIP = "#1A2A20";
            NAVBG = "#0E1511"; OFF = "#7C8C82"; MUTE = "#6F7F75"; ACC = "#2EE59D";
            BG1 = "#000000"; BG2 = "#050A07"; BG3 = "#000000";
        } else {
            TX = "#0F2A1D"; SUB = "#5B7266"; GLASS = "#FFFFFF"; CHIP = "#E3F5EB";
            NAVBG = "#FFFFFF"; OFF = "#8AA095"; MUTE = "#8AA095"; ACC = "#0E9F6E";
            BG1 = "#FFFFFF"; BG2 = "#F2FBF6"; BG3 = "#FFFFFF";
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

    // ---------------- STATS, XP, STREAK ----------------
    long day() {
        long now = System.currentTimeMillis();
        return (now + TimeZone.getDefault().getOffset(now)) / 86400000L;
    }

    void bump() {
        long d = day();
        long last = sp.getLong("last8", -5);
        int s = sp.getInt("streak8", 0);
        if (d != last) {
            s = (d == last + 1) ? s + 1 : 1;
            sp.edit().putInt("streak8", s).putLong("last8", d).apply();
        }
        refreshStreak();
    }

    void addXp(int n) {
        sp.edit().putInt("xp8", sp.getInt("xp8", 0) + n).apply();
        refreshStreak();
    }

    void recordCard(String subject, boolean ok) {
        long d = day();
        SharedPreferences.Editor e = sp.edit();
        e.putInt("a_" + d, sp.getInt("a_" + d, 0) + 1);
        e.putInt("sa_" + subject, sp.getInt("sa_" + subject, 0) + 1);
        if (ok) {
            e.putInt("r_" + d, sp.getInt("r_" + d, 0) + 1);
            e.putInt("sr_" + subject, sp.getInt("sr_" + subject, 0) + 1);
        }
        e.apply();
        addXp(ok ? 5 : 1);
        bump();
    }

    int countOn(String prefix, long d) {
        return sp.getInt(prefix + d, 0);
    }

    void refreshStreak() {
        if (tvStreak == null) return;
        tvStreak.setText("\uD83D\uDD25 " + sp.getInt("streak8", 0) + "   \u26A1 " + sp.getInt("xp8", 0));
    }

    String quote() {
        String[] q = {
            "Rest today, shine tomorrow. A calm mind remembers more.",
            "Small steps every day beat big plans someday.",
            "You don't have to be perfect. Just keep showing up.",
            "Every card you review makes you stronger.",
            "Focus on progress, not on pressure.",
            "Hard work feels heavy now and light on result day.",
            "Today's effort is tomorrow's confidence."
        };
        int d = Calendar.getInstance().get(Calendar.DAY_OF_WEEK) - 1;
        return "\u201C" + q[d] + "\u201D";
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

    Bitmap loadBmp(String path, int max) {
        try {
            BitmapFactory.Options o = new BitmapFactory.Options();
            o.inJustDecodeBounds = true;
            BitmapFactory.decodeFile(path, o);
            int s = 1;
            while (o.outWidth / s > max * 2 || o.outHeight / s > max * 2) s *= 2;
            BitmapFactory.Options o2 = new BitmapFactory.Options();
            o2.inSampleSize = s;
            Bitmap bm = BitmapFactory.decodeFile(path, o2);
            if (bm == null) return null;
            int rot = 0;
            try {
                int ori = new ExifInterface(path).getAttributeInt(ExifInterface.TAG_ORIENTATION, 1);
                if (ori == 6) rot = 90; else if (ori == 3) rot = 180; else if (ori == 8) rot = 270;
            } catch (Exception e) { }
            if (rot != 0) {
                Matrix m = new Matrix();
                m.postRotate(rot);
                bm = Bitmap.createBitmap(bm, 0, 0, bm.getWidth(), bm.getHeight(), m, true);
            }
            return bm;
        } catch (Exception e) {
            return null;
        }
    }
    // ---------------- CLASS + SUBJECTS ----------------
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

    void ac(String s, String... qa) {
        for (int i = 0; i + 1 < qa.length; i += 2) cards.add(new String[]{s, qa[i], qa[i + 1], "0"});
    }

    void seedFor(String cl) {
        if (sp.getBoolean("seed8_" + cl, false)) return;
        if (cl.equals("Class 6-8")) {
            ac("Maths",
                "Value of \u03C0 (approx)?", "3.14",
                "What is \u221A144?", "12",
                "What is 7\u00B2?", "49",
                "LCM of 12 and 18?", "36",
                "HCF of 24 and 36?", "12",
                "Sum of the angles of a triangle?", "180\u00B0",
                "Area of a rectangle?", "length \u00D7 breadth",
                "25% as a fraction?", "1/4",
                "Perimeter of a square with side a?", "4a",
                "What is 5\u00B3?", "125");
            ac("Science",
                "Which gas do plants absorb?", "Carbon dioxide (CO\u2082)",
                "Chemical formula of water?", "H\u2082O",
                "Which part of a plant cell makes food?", "Chloroplast",
                "Force that pulls objects towards Earth?", "Gravity",
                "SI unit of force?", "Newton (N)",
                "Boiling point of water?", "100\u00B0C",
                "Water vapour turning into liquid is called?", "Condensation",
                "Planet closest to the Sun?", "Mercury",
                "Which organ pumps blood?", "Heart",
                "Which gas do we breathe in?", "Oxygen (O\u2082)");
            ac("English",
                "Synonym of 'big'?", "Large",
                "Antonym of 'ancient'?", "Modern",
                "Plural of 'criterion'?", "Criteria",
                "What is a noun?", "Name of a person, place or thing",
                "Past tense of 'go'?", "Went",
                "What is an adjective?", "A word that describes a noun",
                "Plural of 'child'?", "Children",
                "Opposite of 'brave'?", "Cowardly",
                "Correct word: She ___ to school (go/goes)?", "goes",
                "A word with the same meaning as another is a?", "Synonym");
            ac("Social Science",
                "First Prime Minister of India?", "Jawaharlal Nehru",
                "Longest river in India?", "Ganga",
                "Who built the Red Fort?", "Shah Jahan (Mughal Empire)",
                "Capital of India?", "New Delhi",
                "How many states does India have?", "28 (plus 8 Union Territories)",
                "First President of India?", "Dr Rajendra Prasad",
                "The Himalayas lie in which direction of India?", "North",
                "The Gateway of India is in which city?", "Mumbai",
                "The outermost layer of the Earth?", "Crust",
                "Who wrote the Indian national anthem?", "Rabindranath Tagore");
            ac("Hindi",
                "Hindi word for 'sun'?", "Suraj",
                "Hindi word for 'water'?", "Paani / Jal",
                "Opposite of 'din' (day)?", "Raat (night)",
                "Hindi word for 'mother'?", "Maa",
                "Hindi word for 'book'?", "Kitaab / Pustak",
                "What does 'gyaan' mean?", "Knowledge",
                "Hindi word for 'tree'?", "Ped / Vriksh",
                "Hindi word for 'fire'?", "Aag",
                "Hindi word for 'moon'?", "Chaand / Chandra",
                "Hindi word for 'sky'?", "Aakaash");
        } else if (cl.equals("Class 9-10")) {
            ac("Maths",
                "Area of a circle?", "\u03C0r\u00B2",
                "(a + b)\u00B2 = ?", "a\u00B2 + 2ab + b\u00B2",
                "Quadratic formula?", "x = (\u2212b \u00B1 \u221A(b\u00B2 \u2212 4ac)) / 2a",
                "sin\u00B2\u03B8 + cos\u00B2\u03B8 = ?", "1",
                "Sum of first n natural numbers?", "n(n + 1) / 2",
                "Volume of a sphere?", "(4/3)\u03C0r\u00B3",
                "Pythagoras theorem?", "a\u00B2 + b\u00B2 = c\u00B2",
                "nth term of an AP?", "a + (n \u2212 1)d",
                "tan 45\u00B0 = ?", "1",
                "Discriminant of a quadratic?", "b\u00B2 \u2212 4ac");
            ac("Science",
                "SI unit of force?", "Newton (N)",
                "Formula for speed?", "Distance \u00F7 Time",
                "Newton's second law?", "F = m \u00D7 a",
                "SI unit of work?", "Joule (J)",
                "Chemical formula of common salt?", "NaCl",
                "pH of pure water?", "7",
                "Acceleration due to gravity on Earth?", "9.8 m/s\u00B2",
                "Ohm's law?", "V = I \u00D7 R",
                "Gas released when a metal reacts with an acid?", "Hydrogen (H\u2082)",
                "Powerhouse of the cell?", "Mitochondria");
            ac("Social Science",
                "Year India became independent?", "1947",
                "Chairman of the Drafting Committee of the Constitution?", "Dr B. R. Ambedkar",
                "The French Revolution began in?", "1789",
                "Who led the Dandi (Salt) March in 1930?", "Mahatma Gandhi",
                "World War I began in?", "1914",
                "Largest Indian state by area?", "Rajasthan",
                "Which soil is best for cotton?", "Black soil",
                "Constitutional head of the Indian state?", "The President",
                "The Tropic of Cancer passes through how many Indian states?", "8",
                "The RBI was founded in?", "1935");
            ac("English",
                "Past tense of 'go'?", "Went",
                "'As brave as a lion' is which figure of speech?", "Simile",
                "A metaphor is?", "A direct comparison without 'like' or 'as'",
                "Passive voice of 'She writes a letter'?", "A letter is written by her",
                "Synonym of 'abundant'?", "Plentiful",
                "Antonym of 'generous'?", "Stingy",
                "Correct form: He (don't / doesn't) like tea?", "doesn't",
                "Plural of 'phenomenon'?", "Phenomena",
                "Who wrote 'Gitanjali'?", "Rabindranath Tagore",
                "What is an oxymoron?", "Two opposite words together, like 'deafening silence'");
            ac("Hindi",
                "What does 'Alankar' mean?", "Figure of speech (ornament)",
                "Who wrote 'Godaan'?", "Premchand",
                "What is 'Sandhi'?", "Joining of two words or sounds",
                "What is 'Samaas'?", "Compounding of words",
                "What does 'Vilom' mean?", "Opposite word (antonym)",
                "What does 'Paryayvachi' mean?", "Synonym",
                "Who wrote 'Kamayani'?", "Jaishankar Prasad",
                "What is a 'Muhavra'?", "Idiom",
                "What is 'Sarvanaam'?", "Pronoun",
                "What is 'Kriya'?", "Verb");
        } else if (cl.equals("Class 11-12 Science")) {
            ac("Physics",
                "SI unit of power?", "Watt (W)",
                "Kinetic energy formula?", "\u00BD m v\u00B2",
                "Ohm's law?", "V = I R",
                "Escape velocity of Earth (approx)?", "11.2 km/s",
                "Speed of light in vacuum?", "3 \u00D7 10\u2078 m/s",
                "SI unit of capacitance?", "Farad (F)",
                "SI unit of frequency?", "Hertz (Hz)",
                "Work done by a force?", "W = F d cos\u03B8",
                "Lens formula?", "1/v \u2212 1/u = 1/f",
                "Momentum formula?", "p = m v");
            ac("Chemistry",
                "Atomic number of Carbon?", "6",
                "Avogadro's number?", "6.022 \u00D7 10\u00B2\u00B3",
                "Hybridisation of carbon in CH\u2084?", "sp\u00B3",
                "A solution with pH less than 7 is?", "Acidic",
                "Noble gases belong to which group?", "Group 18",
                "Chemical formula of ammonia?", "NH\u2083",
                "Shape of a methane molecule?", "Tetrahedral",
                "Ideal gas equation?", "PV = nRT",
                "Molar mass of water?", "18 g/mol",
                "Which element has the symbol Fe?", "Iron");
            ac("Maths",
                "d/dx (sin x) = ?", "cos x",
                "\u222B (1/x) dx = ?", "ln|x| + C",
                "lim (x\u21920) sin x / x = ?", "1",
                "e^(i\u03C0) + 1 = ?", "0",
                "d/dx (e^x) = ?", "e^x",
                "\u222B x dx = ?", "x\u00B2/2 + C",
                "sin 2\u03B8 = ?", "2 sin\u03B8 cos\u03B8",
                "d/dx (ln x) = ?", "1/x",
                "Determinant of [[a, b], [c, d]]?", "ad \u2212 bc",
                "nCr = ?", "n! / (r! (n \u2212 r)!)");
            ac("Biology",
                "Powerhouse of the cell?", "Mitochondria",
                "Number of chromosomes in a human cell?", "46",
                "Enzyme that unwinds DNA?", "Helicase",
                "DNA stands for?", "Deoxyribonucleic acid",
                "Site of photosynthesis?", "Chloroplast",
                "Universal blood donor?", "O negative",
                "Basic unit of heredity?", "Gene",
                "Hormone that lowers blood sugar?", "Insulin",
                "Cell division that produces gametes?", "Meiosis",
                "Main pigment of photosynthesis?", "Chlorophyll");
            ac("English",
                "Who wrote Hamlet?", "William Shakespeare",
                "Meaning of 'ephemeral'?", "Lasting a very short time",
                "Who wrote 'Pride and Prejudice'?", "Jane Austen",
                "What is a soliloquy?", "A character speaking thoughts aloud, alone",
                "Synonym of 'benevolent'?", "Kind",
                "What is irony?", "Saying the opposite of what you mean",
                "Who wrote '1984'?", "George Orwell",
                "What is hyperbole?", "Deliberate exaggeration",
                "What is alliteration?", "Repeated starting consonant sounds",
                "Antonym of 'verbose'?", "Concise");
        } else if (cl.equals("Class 11-12 Commerce")) {
            ac("Accountancy",
                "Accounting equation?", "Assets = Liabilities + Equity",
                "Straight-line depreciation?", "(Cost \u2212 Scrap value) \u00F7 Useful life",
                "Principle of double entry?", "Every debit has an equal credit",
                "Which type of account is Land?", "Real account",
                "Purpose of a trial balance?", "Check that debit and credit totals match",
                "Goodwill is what kind of asset?", "Intangible asset",
                "Closing stock appears under?", "Current assets",
                "Gross profit = ?", "Net sales \u2212 Cost of goods sold",
                "Current ratio formula?", "Current assets \u00F7 Current liabilities",
                "Capital minus liabilities leaves?", "Net assets (owner's equity)");
            ac("Business Studies",
                "SWOT stands for?", "Strengths, Weaknesses, Opportunities, Threats",
                "Who gave the 14 principles of management?", "Henri Fayol",
                "What is planning?", "Deciding in advance what to do and how",
                "Father of scientific management?", "F. W. Taylor",
                "The 4 Ps of marketing?", "Product, Price, Place, Promotion",
                "SEBI regulates which market?", "Securities market",
                "Sole proprietorship means?", "A business owned and run by one person",
                "Maximum members in a private company?", "200",
                "Minimum members in a public company?", "7",
                "Controlling means?", "Comparing actual results with plans");
            ac("Economics",
                "What is GDP?", "Total value of goods and services produced in a country",
                "Law of demand?", "Price \u2191, quantity demanded \u2193",
                "Price elasticity of demand?", "% change in quantity \u00F7 % change in price",
                "What is inflation?", "Sustained rise in the general price level",
                "Central bank of India?", "Reserve Bank of India (RBI)",
                "What is opportunity cost?", "Value of the next best alternative given up",
                "Law of supply?", "Price \u2191, quantity supplied \u2191",
                "What does scarcity mean?", "Limited resources but unlimited wants",
                "GDP per capita = ?", "GDP \u00F7 Population",
                "Fiscal policy is made by?", "The government (taxes and spending)");
            ac("Maths",
                "15% of 200?", "30",
                "Compound interest amount?", "A = P(1 + r/n)^(nt)",
                "Simple interest?", "SI = (P \u00D7 R \u00D7 T) / 100",
                "Profit percentage?", "(Profit \u00F7 Cost price) \u00D7 100",
                "Mean of 2, 4, 6?", "4",
                "Selling price if CP = 200 and profit = 10%?", "220",
                "\u221A169 = ?", "13",
                "20% of 50?", "10",
                "2\u00B3 \u00D7 2\u00B2 = ?", "2\u2075 = 32",
                "Average formula?", "Sum of values \u00F7 Number of values");
            ac("English",
                "Who wrote Hamlet?", "William Shakespeare",
                "Synonym of 'concise'?", "Brief",
                "A formal letter ends with?", "Yours faithfully / Yours sincerely",
                "Passive of 'He wrote a letter'?", "A letter was written by him",
                "Plural of 'analysis'?", "Analyses",
                "Antonym of 'expand'?", "Contract",
                "Meaning of 'ubiquitous'?", "Found everywhere",
                "What is a memo?", "A short written message within an office",
                "Noun form of 'decide'?", "Decision",
                "Neither of them (is / are) ready?", "is");
        } else {
            ac("Maths",
                "\u222B (1/x) dx = ?", "ln|x| + C",
                "d/dx (e^x) = ?", "e^x",
                "Determinant of [[a, b], [c, d]]?", "ad \u2212 bc",
                "Eigenvalue equation?", "A v = \u03BB v",
                "What is variance?", "Average of squared deviations from the mean",
                "d/dx (x^n) = ?", "n x^(n \u2212 1)",
                "Infinite geometric series sum (|r| < 1)?", "a / (1 \u2212 r)",
                "Bayes' theorem?", "P(A|B) = P(B|A) P(A) / P(B)",
                "\u222B cos x dx = ?", "sin x + C",
                "Standard deviation is?", "The square root of variance");
            ac("Programming",
                "CPU stands for?", "Central Processing Unit",
                "Time complexity of binary search?", "O(log n)",
                "HTML stands for?", "HyperText Markup Language",
                "Which data structure is LIFO?", "Stack",
                "Which data structure is FIFO?", "Queue",
                "What is encapsulation?", "Bundling data with the methods that use it",
                "Time complexity of linear search?", "O(n)",
                "SQL stands for?", "Structured Query Language",
                "What is recursion?", "A function that calls itself",
                "Decimal 5 in binary?", "101");
            ac("Economics",
                "Law of demand?", "Price \u2191, quantity demanded \u2193",
                "What is opportunity cost?", "Value of the next best alternative given up",
                "What is GDP?", "Total value of goods and services produced in a country",
                "What is inflation?", "Sustained rise in the general price level",
                "What is a monopoly?", "A market with a single seller",
                "Perfect competition means?", "Many sellers with identical products",
                "Slope of a normal demand curve?", "Downward",
                "What is a recession?", "A period of falling economic activity",
                "Fiscal policy means?", "Government taxes and spending",
                "Monetary policy is run by?", "The central bank");
            ac("English",
                "What is a thesis statement?", "The main argument of an essay",
                "What is plagiarism?", "Using someone's work without credit",
                "APA stands for?", "American Psychological Association",
                "What is a citation?", "A credit that points to your source",
                "What is an abstract?", "A short summary of a paper",
                "What is paraphrasing?", "Restating an idea in your own words",
                "Synonym of 'meticulous'?", "Careful",
                "What is active voice?", "The subject does the action",
                "What is a topic sentence?", "The main idea of a paragraph",
                "What is proofreading?", "Checking for errors before submitting");
            ac("General",
                "GPA stands for?", "Grade Point Average",
                "CGPA stands for?", "Cumulative Grade Point Average",
                "What is the Pomodoro technique?", "25 min focus, then a 5 min break",
                "What is active recall?", "Testing yourself from memory",
                "What is spaced repetition?", "Reviewing at growing time gaps",
                "Recommended sleep for adults?", "7 to 9 hours",
                "CV stands for?", "Curriculum Vitae",
                "RAM stands for?", "Random Access Memory",
                "PDF stands for?", "Portable Document Format",
                "What does Ctrl + C do?", "Copy");
        }
        if (notes.isEmpty()) {
            notes.add(new String[]{defaultSubs(cl)[0], "Welcome to Recallo",
                "Write notes here, or add a photo of your handwritten notes. Tap a note to open it."});
            write("n4", notes);
        }
        if (tasks.isEmpty()) {
            tasks.add(new String[]{"Review 10 flashcards", "0"});
            tasks.add(new String[]{"Finish one focus session", "0"});
            write("t4", tasks);
        }
        write("c8", cards);
        sp.edit().putBoolean("seed8_" + cl, true).apply();
    }

    List<String[]> subjCards() {
        List<String[]> l = new ArrayList<>();
        for (String[] s : cards) if (s[0].equals(sub)) l.add(s);
        return l;
    }

    List<String[]> deck() {
        return review != null ? review : subjCards();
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
            chip.setBackground(on ? grad("#10B981", "#065F46", 20) : rounded(c(CHIP), 20));
            chip.setOnClickListener(v -> {
                sub = s[0];
                idx = 0;
                showAns = false;
                review = null;
                deckDone = false;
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
                        review = null;
                        deckDone = false;
                        idx = 0;
                        onPick.run();
                    }).setNegativeButton("Cancel", null).show();
                return true;
            });
            row.addView(chip, lp(W, W, 0, 0, dp(8), 0));
        }
        TextView plus = text("+ Subject", 14, ACC, true);
        plus.setPadding(dp(16), dp(9), dp(16), dp(9));
        plus.setBackground(rounded(c(dark ? "#332EE59D" : "#2210B981"), 20));
        plus.setOnClickListener(v -> {
            final EditText e = field("Subject name");
            new AlertDialog.Builder(this).setTitle("New subject").setView(dialogBox(e))
                .setPositiveButton("Add", (d, x) -> {
                    String n = e.getText().toString().trim();
                    if (n.isEmpty()) return;
                    subs.add(new String[]{n});
                    sub = n;
                    idx = 0;
                    review = null;
                    deckDone = false;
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
        Button go = pill(name == null ? "Continue" : "Save name", "#10B981");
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
        Button en = pill("Change name", "#4B8B72");
        en.setOnClickListener(v -> showNamePage());
        ll.addView(en, lp(M, dp(58), 0, 0, 0, dp(20)));
        ll.addView(text("Class", 13, SUB, true));
        ll.addView(text(cls == null ? "-" : cls, 20, TX, true), lp(M, W, 0, 0, 0, dp(8)));
        Button ec = pill("Change class", "#0B6B4F");
        ec.setOnClickListener(v -> showClassPicker());
        ll.addView(ec, lp(M, dp(58), 0, 0, 0, dp(20)));
        ll.addView(text("Theme follows your phone: white and green in light mode, black and green in dark mode.",
            13, SUB, false), lp(M, W, 0, 0, 0, dp(20)));
        Button back = pill("Back to study", "#10B981");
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
            Button b = pill(cl, "#4B8B72");
            b.setOnClickListener(v -> setClass(cl));
            ll.addView(b, lp(M, W, 0, 0, 0, dp(10)));
        }
    }
    // ---------------- CARDS ----------------
    void showCards() {
        LinearLayout ll = page();
        ll.addView(subjectBar(() -> showCards()), lp(M, W, 0, 0, 0, dp(12)));
        final List<String[]> list = deck();
        if (!list.isEmpty() && deckDone) {
            showDeckDone(ll);
            return;
        }
        if (idx >= list.size()) idx = 0;
        String info = list.isEmpty() ? "0 cards"
            : "Card " + (idx + 1) + " of " + list.size() + "   \u2022   tap the card to flip";
        if (review != null) info = "\uD83D\uDD01 Reviewing your 'Again' cards   \u2022   " + info;
        ll.addView(text(info, 13, SUB, false), lp(M, W, 0, 0, 0, dp(12)));
        ll.addView(progBar(list.isEmpty() ? 0 : idx * 100 / list.size(), "#10B981", dark ? "#1A2A20" : "#D5EDE0"),
            lp(M, dp(8), 0, 0, 0, dp(14)));

        final LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setGravity(Gravity.CENTER);
        box.setPadding(dp(26), dp(30), dp(26), dp(30));
        box.setMinimumHeight(dp(280));
        box.setElevation(dp(12));
        box.setCameraDistance(12000f * getResources().getDisplayMetrics().density);
        box.setBackground(grad("#10B981", "#065F46", 30));
        TextView label = text("", 12, "#D9FFFFFF", true);
        label.setLetterSpacing(0.2f);
        TextView body = text("", 26, "#FFFFFF", true);
        body.setGravity(Gravity.CENTER);
        if (list.isEmpty()) {
            label.setText(sub.toUpperCase());
            body.setText("No cards in " + sub + " yet. Tap + Add card!");
        } else {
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
        Button again = pill("Again", "#E5484D");
        Button got = pill("Got it \u2713", "#10B981");
        LinearLayout.LayoutParams pa = lp(0, dp(58), 0, 0, dp(8), 0);
        pa.weight = 1f;
        LinearLayout.LayoutParams pg = lp(0, dp(58), dp(8), 0, 0, 0);
        pg.weight = 1f;
        row.addView(again, pa);
        row.addView(got, pg);
        again.setOnClickListener(v -> answerCard(false));
        got.setOnClickListener(v -> answerCard(true));
        ll.addView(row);

        Button add = pill("+ Add card", "#0B6B4F");
        add.setOnClickListener(v -> cardDialog());
        ll.addView(add, lp(M, dp(58), 0, dp(16), 0, 0));

        TextView del = text("Delete this card", 13, MUTE, false);
        del.setGravity(Gravity.CENTER);
        del.setPadding(0, dp(16), 0, dp(8));
        del.setOnClickListener(v -> {
            final List<String[]> l = deck();
            if (l.isEmpty() || idx >= l.size()) return;
            new AlertDialog.Builder(this).setTitle("Delete this card?")
                .setPositiveButton("Delete", (d, x) -> {
                    cards.remove(l.get(idx));
                    idx = 0;
                    showAns = false;
                    review = null;
                    deckDone = false;
                    write("c8", cards);
                    showCards();
                }).setNegativeButton("Cancel", null).show();
        });
        ll.addView(del, lp(M, W, 0, 0, 0, 0));
    }

    void answerCard(boolean got) {
        List<String[]> l = deck();
        if (l.isEmpty()) return;
        if (idx >= l.size()) idx = 0;
        String[] cd = l.get(idx);
        cd[3] = got ? "1" : "0";
        recordCard(cd[0], got);
        write("c8", cards);
        idx++;
        showAns = false;
        if (idx >= l.size()) {
            deckDone = true;
            addXp(10);
        }
        animMode = 2;
        showCards();
    }

    void showDeckDone(LinearLayout ll) {
        List<String[]> all = subjCards();
        int known = 0;
        for (String[] s : all) if (s[3].equals("1")) known++;
        final int missed = all.size() - known;
        int pct = all.isEmpty() ? 0 : known * 100 / all.size();

        LinearLayout card = new LinearLayout(this);
        card.setOrientation(LinearLayout.VERTICAL);
        card.setGravity(Gravity.CENTER);
        card.setPadding(dp(24), dp(30), dp(24), dp(30));
        card.setBackground(grad("#10B981", "#065F46", 30));
        card.setElevation(dp(10));
        card.addView(text("\uD83C\uDF89 Deck finished!", 24, "#FFFFFF", true));
        card.addView(text(known + " / " + all.size() + " mastered", 34, "#FFFFFF", true), lp(W, W, 0, dp(10), 0, 0));
        card.addView(text(pct + "%   \u2022   +10 XP", 16, "#D9FFFFFF", true), lp(W, W, 0, dp(6), 0, 0));
        ll.addView(card, lp(M, W, 0, 0, 0, dp(18)));

        if (missed > 0) {
            Button rv = pill("Review my 'Again' cards (" + missed + ")", "#10B981");
            rv.setOnClickListener(v -> {
                review = new ArrayList<>();
                for (String[] s : subjCards()) if (s[3].equals("0")) review.add(s);
                idx = 0;
                showAns = false;
                deckDone = false;
                animateNext = true;
                showCards();
            });
            ll.addView(rv, lp(M, dp(58), 0, 0, 0, dp(10)));
        }
        Button rs = pill("Restart deck", "#0B6B4F");
        rs.setOnClickListener(v -> {
            for (String[] s : subjCards()) s[3] = "0";
            write("c8", cards);
            review = null;
            idx = 0;
            showAns = false;
            deckDone = false;
            animateNext = true;
            showCards();
        });
        ll.addView(rs, lp(M, dp(58), 0, 0, 0, dp(10)));
        Button pr = pill("See my progress", "#4B8B72");
        pr.setOnClickListener(v -> selectTab(1));
        ll.addView(pr, lp(M, dp(58), 0, 0, 0, 0));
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
                review = null;
                deckDone = false;
                idx = subjCards().size() - 1;
                showAns = false;
                write("c8", cards);
                showCards();
            }).setNegativeButton("Cancel", null).show();
    }

    View progBar(int pct, String fill, String bg) {
        LinearLayout b = new LinearLayout(this);
        b.setBackground(rounded(c(bg), 6));
        View f = new View(this);
        f.setBackground(rounded(c(fill), 6));
        b.addView(f, new LinearLayout.LayoutParams(0, dp(8), Math.max(pct, 0)));
        b.addView(new View(this), new LinearLayout.LayoutParams(0, dp(8), Math.max(100 - pct, 0)));
        return b;
    }

    // ---------------- PROGRESS ----------------
    void showProgress() {
        LinearLayout ll = page();
        ll.addView(text("Your Progress \uD83D\uDCC8", 24, TX, true), lp(M, W, 0, 0, 0, dp(14)));
        long d = day();
        String[] dn = {"Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"};
        int sumR = 0, sumA = 0, max = 5;
        int[] val = new int[7];
        String[] lab = new String[7];
        for (int i = 6; i >= 0; i--) {
            int r = countOn("r_", d - i);
            int a = countOn("a_", d - i);
            val[6 - i] = r;
            sumR += r;
            sumA += a;
            if (r > max) max = r;
            Calendar cal = Calendar.getInstance();
            cal.add(Calendar.DAY_OF_YEAR, -i);
            lab[6 - i] = dn[cal.get(Calendar.DAY_OF_WEEK) - 1];
        }
        int acc = sumA == 0 ? 0 : sumR * 100 / sumA;

        LinearLayout hero = new LinearLayout(this);
        hero.setOrientation(LinearLayout.VERTICAL);
        hero.setPadding(dp(20), dp(18), dp(20), dp(16));
        hero.setBackground(grad("#0B7A5E", "#064E3B", 26));
        hero.setElevation(dp(8));
        hero.addView(text("RECALL ACCURACY \u2022 LAST 7 DAYS", 11, "#B9F5DD", true));
        hero.addView(text(acc + "%", 40, "#FFFFFF", true));
        hero.addView(text(sumA + " cards reviewed, " + sumR + " correct", 13, "#D9FFFFFF", false));
        LinearLayout chart = new LinearLayout(this);
        chart.setGravity(Gravity.BOTTOM);
        for (int i = 0; i < 7; i++) {
            LinearLayout col = new LinearLayout(this);
            col.setOrientation(LinearLayout.VERTICAL);
            col.setGravity(Gravity.CENTER_HORIZONTAL | Gravity.BOTTOM);
            col.addView(text(val[i] == 0 ? "" : String.valueOf(val[i]), 11, "#FFFFFF", true));
            View bar = new View(this);
            bar.setBackground(rounded(c(i == 6 ? "#6EE7B7" : "#4D9B87"), 6));
            int h = Math.max(dp(4), (int) (dp(80) * val[i] / (float) max));
            col.addView(bar, lp(dp(18), h, 0, dp(3), 0, dp(4)));
            col.addView(text(lab[i], 11, "#B9F5DD", true));
            chart.addView(col, new LinearLayout.LayoutParams(0, M, 1f));
        }
        hero.addView(chart, lp(M, dp(140), 0, dp(12), 0, 0));
        ll.addView(hero, lp(M, W, 0, 0, 0, dp(14)));

        int xp = sp.getInt("xp8", 0);
        LinearLayout stats = new LinearLayout(this);
        LinearLayout s1 = statCard("CURRENT STREAK", sp.getInt("streak8", 0) + " days", "Keep it going \uD83D\uDD25");
        LinearLayout s2 = statCard("LEVEL " + (xp / 100 + 1), xp + " XP", (100 - xp % 100) + " XP to next level");
        LinearLayout.LayoutParams p1 = lp(0, W, 0, 0, dp(6), 0);
        p1.weight = 1f;
        LinearLayout.LayoutParams p2 = lp(0, W, dp(6), 0, 0, 0);
        p2.weight = 1f;
        stats.addView(s1, p1);
        stats.addView(s2, p2);
        ll.addView(stats, lp(M, W, 0, 0, 0, dp(14)));

        int todayN = countOn("a_", d);
        LinearLayout goal = new LinearLayout(this);
        goal.setOrientation(LinearLayout.VERTICAL);
        goal.setPadding(dp(18), dp(16), dp(18), dp(16));
        goal.setBackground(rounded(c(GLASS), 22));
        goal.setElevation(dark ? 0 : dp(3));
        goal.addView(text("\uD83C\uDFAF Daily goal: " + Math.min(todayN, DAILY_GOAL) + " / " + DAILY_GOAL + " cards", 16, TX, true));
        goal.addView(progBar(Math.min(100, todayN * 100 / DAILY_GOAL), "#10B981", dark ? "#1A2A20" : "#D5EDE0"),
            lp(M, dp(8), 0, dp(10), 0, 0));
        if (todayN >= DAILY_GOAL) {
            goal.addView(text("Goal complete. Great job! \uD83C\uDF89", 13, ACC, true), lp(M, W, 0, dp(8), 0, 0));
        }
        ll.addView(goal, lp(M, W, 0, 0, 0, dp(14)));

        ll.addView(text("Subject health", 18, TX, true), lp(M, W, 0, 0, 0, dp(10)));
        for (String[] s : subs) {
            int sa = sp.getInt("sa_" + s[0], 0);
            int sr = sp.getInt("sr_" + s[0], 0);
            int p = sa == 0 ? 0 : sr * 100 / sa;
            String st, col;
            if (sa == 0) { st = "No data yet"; col = MUTE; }
            else if (p >= 80) { st = "Strong"; col = "#10B981"; }
            else if (p >= 50) { st = "Improving"; col = "#F59E0B"; }
            else { st = "Fading"; col = "#E5484D"; }
            LinearLayout item = new LinearLayout(this);
            item.setOrientation(LinearLayout.VERTICAL);
            item.setPadding(dp(18), dp(14), dp(18), dp(14));
            item.setBackground(rounded(c(GLASS), 20));
            item.setElevation(dark ? 0 : dp(3));
            LinearLayout top = new LinearLayout(this);
            TextView nm = text(s[0], 16, TX, true);
            top.addView(nm, new LinearLayout.LayoutParams(0, W, 1f));
            top.addView(text(sa == 0 ? st : p + "%  " + st, 13, col, true));
            item.addView(top);
            item.addView(progBar(p, col, dark ? "#1A2A20" : "#D5EDE0"), lp(M, dp(8), 0, dp(8), 0, 0));
            ll.addView(item, lp(M, W, 0, 0, 0, dp(10)));
        }
    }

    LinearLayout statCard(String top, String big, String small) {
        LinearLayout c1 = new LinearLayout(this);
        c1.setOrientation(LinearLayout.VERTICAL);
        c1.setPadding(dp(16), dp(14), dp(16), dp(14));
        c1.setBackground(rounded(c(GLASS), 22));
        c1.setElevation(dark ? 0 : dp(3));
        c1.addView(text(top, 11, SUB, true));
        c1.addView(text(big, 22, TX, true), lp(M, W, 0, dp(4), 0, dp(2)));
        c1.addView(text(small, 12, SUB, false));
        return c1;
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
        Button add = pill("+ New note", "#0B6B4F");
        add.setOnClickListener(v -> noteDialog(null));
        Button ph = pill("\uD83D\uDCF7 Photo note", "#10B981");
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
    }
    // ---------------- FOCUS ----------------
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
                addXp(20);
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
            new int[]{c("#10B981"), c("#065F46")});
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
            Button pb = pill(m + " min", on ? "#10B981" : "#4B8B72");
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

        Button cus = pill("Custom time: " + (totalMs / 60000) + " min", custom ? "#10B981" : "#4B8B72");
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

        Button start = pill(running ? "Pause" : "Start focus \uD83D\uDE80", running ? "#E5484D" : "#0B6B4F");
        start.setOnClickListener(v -> {
            if (running) pauseTimer(); else startTimer();
            showFocus();
        });
        ll.addView(start, lp(M, dp(58), 0, 0, 0, dp(10)));

        Button reset = pill("Reset", "#4B8B72");
        reset.setOnClickListener(v -> {
            pauseTimer();
            leftMs = totalMs;
            showFocus();
        });
        ll.addView(reset, lp(M, dp(58), 0, 0, 0, dp(14)));

        ll.addView(text("Sessions completed: " + sp.getInt("sessions", 0) + "   (+20 XP each)", 14, SUB, true));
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
                if (tasks.get(pos)[1].equals("1")) {
                    addXp(3);
                    bump();
                }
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
        Button add = pill("+ Add task", "#0B6B4F");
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
            int col = c(on ? ACC : OFF);
            tabs[i].setTextColor(col);
            icons[i].setTint(col);
            tabs[i].setCompoundDrawables(null, icons[i], null, null);
            tabs[i].setBackground(on ? rounded(c(dark ? "#222EE59D" : "#1A10B981"), 18) : null);
        }
        if (t == 0) { animMode = 0; showCards(); }
        else if (t == 1) showProgress();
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
        cards = read("c8");
        notes = read("n4");
        tasks = read("t4");
        subs = read("s4");
        if (cls != null && subs.isEmpty()) {
            for (String s : defaultSubs(cls)) subs.add(new String[]{s});
            write("s4", subs);
        }
        if (cls != null) seedFor(cls);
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
        header.addView(titles, new LinearLayout.LayoutParams(0, W, 1f));
        TextView gear = text("\u2699", 26, TX, false);
        gear.setPadding(dp(10), dp(6), dp(10), dp(6));
        gear.setOnClickListener(v -> showSettings());
        header.addView(gear);
        tvStreak = text("", 14, TX, true);
        tvStreak.setPadding(dp(12), dp(8), dp(12), dp(8));
        tvStreak.setBackground(rounded(c(dark ? "#1A2A20" : "#E3F5EB"), 18));
        header.addView(tvStreak);
        root.addView(header, lp(M, W, 0, 0, 0, 0));

        content = new ScrollView(this);
        root.addView(content, new LinearLayout.LayoutParams(M, 0, 1f));

        LinearLayout nav = new LinearLayout(this);
        nav.setPadding(dp(6), dp(6), dp(6), dp(6));
        nav.setBackground(rounded(c(NAVBG), 26));
        nav.setElevation(dp(10));
        String[] labels = {"Cards", "Progress", "Notes", "Focus", "Tasks"};
        int[] res = {R.drawable.ic_cards, R.drawable.ic_progress, R.drawable.ic_notes,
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
    
    void setClass(String cl) {
        cls = cl;
        sp.edit().putString("cls", cl).apply();
        subs = new ArrayList<>();
        for (String s : defaultSubs(cl)) subs.add(new String[]{s});
        write("s4", subs);
        sub = subs.get(0)[0];
        seedFor(cl);
        tvClass.setText(cl + " \u25BE");
        review = null;
        deckDone = false;
        idx = 0;
        showAns = false;
        selectTab(0);
    }
}
""")

    