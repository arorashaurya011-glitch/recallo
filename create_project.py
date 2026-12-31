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
    // ---------------- TASKS ----------------
    void showTasks() {
        LinearLayout ll = page();
        ll.addView(text("Tasks \u2705", 24, TX, true), lp(M, W, 0, 0, 0, dp(14)));
        if (tasks.isEmpty()) {
            ll.addView(text("No tasks yet. Add one!", 15, SUB, false), lp(M, W, 0, 0, 0, dp(10)));
        }
        for (final String[] t : tasks) {
            final boolean done = t[1].equals("1");
            TextView item = text((done ? "\u2611  " : "\u2610  ") + t[0], 17, done ? MUTE : TX, true);
            if (done) item.setPaintFlags(item.getPaintFlags() | Paint.STRIKE_THRU_TEXT_FLAG);
            item.setPadding(dp(18), dp(16), dp(18), dp(16));
            item.setBackground(rounded(c(GLASS), 20));
            item.setElevation(dark ? 0 : dp(3));
            item.setOnClickListener(v -> {
                t[1] = done ? "0" : "1";
                if (!done) addXp(3);
                write("t4", tasks);
                showTasks();
            });
            item.setOnLongClickListener(v -> {
                new AlertDialog.Builder(this).setTitle("Delete this task?")
                    .setPositiveButton("Delete", (d, x) -> {
                        tasks.remove(t);
                        write("t4", tasks);
                        showTasks();
                    }).setNegativeButton("Cancel", null).show();
                return true;
            });
            ll.addView(item, lp(M, W, 0, 0, 0, dp(10)));
        }
        Button add = pill("+ Add task", "#10B981");
        add.setOnClickListener(v -> {
            final EditText e = field("What do you need to do?");
            new AlertDialog.Builder(this).setTitle("New task").setView(dialogBox(e))
                .setPositiveButton("Add", (d, x) -> {
                    String s = e.getText().toString().trim();
                    if (s.isEmpty()) return;
                    tasks.add(new String[]{s, "0"});
                    write("t4", tasks);
                    showTasks();
                }).setNegativeButton("Cancel", null).show();
        });
        ll.addView(add, lp(M, dp(58), 0, dp(6), 0, 0));
        ll.addView(text("Tap to tick. Long-press to delete.", 12, MUTE, false), lp(M, W, 0, dp(10), 0, 0));
    }

    // ---------------- FOCUS ----------------
    String fmt(long ms) {
        long s = ms / 1000;
        return String.format(Locale.US, "%02d:%02d", s / 60, s % 60);
    }

    void setDuration(int min) {
        totalMs = min * 60000L;
        leftMs = totalMs;
        lastSlot = 0;
        showFocus();
    }

    void startTimer() {
        if (running) return;
        running = true;
        setAlarm(leftMs);
        timer = new CountDownTimer(leftMs, 1000) {
            @Override
            public void onTick(long ms) {
                leftMs = ms;
                if (tab == 3 && tvTimer != null) tvTimer.setText(fmt(ms));
                if (!fg && screenOn()) {
                    int slot = (int) ((totalMs - ms) / 300000L);
                    if (slot > lastSlot) {
                        lastSlot = slot;
                        buzz(MainActivity.this);
                        notifyUser(MainActivity.this, 2, "Still on your phone? \uD83D\uDCF5",
                            "5 minutes passed. Come back to your focus session.");
                    }
                }
            }

            @Override
            public void onFinish() {
                running = false;
                leftMs = totalMs;
                lastSlot = 0;
                addXp(20);
                bump();
                if (tab == 3) showFocus();
            }
        }.start();
    }

    void pauseTimer() {
        if (timer != null) timer.cancel();
        cancelAlarm();
        running = false;
    }

    void showFocus() {
        LinearLayout ll = page();
        ll.addView(text("Focus \u23F1", 24, TX, true), lp(M, W, 0, 0, 0, dp(14)));
        if (!running) {
            LinearLayout row = new LinearLayout(this);
            int[] opts = {15, 25, 45};
            for (final int m : opts) {
                boolean on = totalMs == m * 60000L;
                TextView chip = text(m + " min", 15, on ? "#FFFFFF" : SUB, true);
                chip.setPadding(dp(18), dp(10), dp(18), dp(10));
                chip.setBackground(on ? grad("#10B981", "#065F46", 20) : rounded(c(CHIP), 20));
                chip.setOnClickListener(v -> setDuration(m));
                row.addView(chip, lp(W, W, 0, 0, dp(8), 0));
            }
            ll.addView(row, lp(M, W, 0, 0, 0, dp(18)));
        }
        LinearLayout big = new LinearLayout(this);
        big.setGravity(Gravity.CENTER);
        big.setPadding(dp(20), dp(40), dp(20), dp(40));
        big.setBackground(grad("#10B981", "#065F46", 30));
        big.setElevation(dp(10));
        tvTimer = text(fmt(leftMs), 56, "#FFFFFF", true);
        big.addView(tvTimer);
        ll.addView(big, lp(M, W, 0, 0, 0, dp(18)));

        Button go = pill(running ? "Pause" : "Start focus", running ? "#E5484D" : "#10B981");
        go.setOnClickListener(v -> {
            if (running) pauseTimer(); else startTimer();
            showFocus();
        });
        ll.addView(go, lp(M, dp(58), 0, 0, 0, dp(10)));

        Button reset = pill("Reset", "#4B8B72");
        reset.setOnClickListener(v -> {
            pauseTimer();
            leftMs = totalMs;
            lastSlot = 0;
            showFocus();
        });
        ll.addView(reset, lp(M, dp(58), 0, 0, 0, dp(14)));

        ll.addView(text("If you use your phone for 5 minutes during a session, Recallo nudges you back. You get 20 XP when a session ends.",
            13, SUB, false));
    }

    // ---------------- NAVIGATION ----------------
    void selectTab(int t) {
        tab = t;
        animateNext = true;
        for (int i = 0; i < 5; i++) {
            boolean on = i == t;
            tabs[i].setTextColor(c(on ? ACC : OFF));
            icons[i].mutate().setTint(c(on ? ACC : OFF));
        }
        if (name == null) {
            showNamePage();
            return;
        }
        ensureSub();
        if (t == 0) showCards();
        else if (t == 1) showProgress();
        else if (t == 2) showNotes();
        else if (t == 3) showFocus();
        else showTasks();
    }

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        sp = getSharedPreferences("recallo", MODE_PRIVATE);
        initTheme();
        cards = read("c8");
        notes = read("n4");
        tasks = read("t4");
        subs = read("s4");
        cls = sp.getString("cls", null);
        name = sp.getString("name", null);

        if (Build.VERSION.SDK_INT >= 33
            && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"}, 1);
        }

        final FrameLayout frame = new FrameLayout(this);
        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setFitsSystemWindows(true);
        GradientDrawable bg = new GradientDrawable(GradientDrawable.Orientation.TOP_BOTTOM,
            new int[]{c(BG1), c(BG2), c(BG3)});
        root.setBackground(bg);

        LinearLayout head = new LinearLayout(this);
        head.setOrientation(LinearLayout.VERTICAL);
        head.setPadding(dp(20), dp(12), dp(20), dp(8));
        LinearLayout top = new LinearLayout(this);
        top.setGravity(Gravity.CENTER_VERTICAL);
        tvHello = text(greet(), 20, TX, true);
        tvHello.setOnClickListener(v -> showSettings());
        top.addView(tvHello, new LinearLayout.LayoutParams(0, W, 1f));
        tvStreak = text("", 14, ACC, true);
        top.addView(tvStreak);
        head.addView(top);
        tvClass = text((cls == null ? "Choose class" : cls) + " \u25BE", 14, SUB, true);
        tvClass.setOnClickListener(v -> showClassPicker());
        head.addView(tvClass, lp(W, W, 0, dp(4), 0, 0));
        tvQuote = text(quote(), 13, SUB, false);
        tvQuote.setTypeface(Typeface.DEFAULT, Typeface.ITALIC);
        head.addView(tvQuote, lp(M, W, 0, dp(6), 0, 0));
        root.addView(head);

        content = new ScrollView(this);
        content.setFillViewport(true);
        root.addView(content, new LinearLayout.LayoutParams(M, 0, 1f));

        LinearLayout nav = new LinearLayout(this);
        nav.setBackgroundColor(c(NAVBG));
        nav.setElevation(dp(12));
        String[] names = {"Cards", "Progress", "Notes", "Focus", "Tasks"};
        int[] ids = {R.drawable.ic_cards, R.drawable.ic_progress, R.drawable.ic_notes,
            R.drawable.ic_focus, R.drawable.ic_tasks};
        for (int i = 0; i < 5; i++) {
            final int k = i;
            TextView tv = text(names[i], 11, OFF, true);
            tv.setGravity(Gravity.CENTER);
            tv.setPadding(0, dp(10), 0, dp(10));
            icons[i] = getResources().getDrawable(ids[i], null);
            icons[i].setBounds(0, 0, dp(24), dp(24));
            tv.setCompoundDrawables(null, icons[i], null, null);
            tv.setCompoundDrawablePadding(dp(2));
            tv.setOnClickListener(v -> selectTab(k));
            tabs[i] = tv;
            nav.addView(tv, new LinearLayout.LayoutParams(0, W, 1f));
        }
        root.addView(nav, new LinearLayout.LayoutParams(M, W));
        frame.addView(root, new FrameLayout.LayoutParams(M, M));

        final LinearLayout splash = new LinearLayout(this);
        splash.setOrientation(LinearLayout.VERTICAL);
        splash.setGravity(Gravity.CENTER);
        splash.setBackgroundColor(Color.WHITE);
        ImageView logo = new ImageView(this);
        logo.setImageResource(R.drawable.ic_logo);
        splash.addView(logo, new LinearLayout.LayoutParams(dp(160), dp(160)));
        TextView sn = text("Recallo", 32, "#065F46", true);
        splash.addView(sn, lp(W, W, 0, dp(8), 0, 0));
        splash.addView(text("Study smarter. Remember more.", 14, "#5B7266", false), lp(W, W, 0, dp(4), 0, 0));
        frame.addView(splash, new FrameLayout.LayoutParams(M, M));
        setContentView(frame);

        splash.animate().alpha(0f).setStartDelay(1100).setDuration(500)
            .withEndAction(() -> frame.removeView(splash)).start();

        refreshStreak();
        if (cls == null) {
            showClassPicker();
        } else {
            if (subs.isEmpty()) {
                for (String s : defaultSubs(cls)) subs.add(new String[]{s});
                write("s4", subs);
            }
            sub = subs.get(0)[0];
            seedFor(cls);
            selectTab(0);
        }
    }

    @Override
    protected void onResume() {
        super.onResume();
        fg = true;
        refreshStreak();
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
""")# ===== BUG FIXES =====
J = "app/src/main/java/com/recallo/app/MainActivity.java"
MF = "app/src/main/AndroidManifest.xml"

def fix(path, old, new):
    text = open(path, encoding="utf-8").read()
    if text.count(old) != 1:
        raise SystemExit("Could not apply fix at: " + old)
    open(path, "w", encoding="utf-8").write(text.replace(old, new))

# 1. Rotating the phone no longer kills the focus timer
fix(MF, 'android:windowSoftInputMode="adjustResize">',
    'android:windowSoftInputMode="adjustResize"\n            android:configChanges="orientation|screenSize|screenLayout|keyboardHidden">')

# 2. Ticking and unticking a task no longer gives endless XP
fix(J, 'if (!done) addXp(3);', 'addXp(done ? -3 : 3);')

# 3. Streak shows 0 after a missed day
fix(J, 'void refreshStreak() {', '''int streak() {
        return sp.getLong("last8", -5) >= day() - 1 ? sp.getInt("streak8", 0) : 0;
    }

    void refreshStreak() {''')
fix(J, 'sp.getInt("streak8", 0) + "   ', 'streak() + "   ')
fix(J, 'sp.getInt("streak8", 0) + " days"', 'streak() + " days"')

# 4. Tapping outside a note no longer throws away what you typed
fix(J, 'bd.show();', 'bd.show().setCanceledOnTouchOutside(false);')

# 5. No duplicate subjects
fix(J, 'subs.add(new String[]{n});', '''for (String[] s : subs) if (s[0].equalsIgnoreCase(n)) return;
                    subs.add(new String[]{n});''')

# 6. Changing class keeps the subjects you added
fix(J, 'cls = cl;', '''List<String[]> keep = new ArrayList<>();
        if (cls != null) for (String[] s : subs)
            if (!java.util.Arrays.asList(defaultSubs(cls)).contains(s[0])
                && !java.util.Arrays.asList(defaultSubs(cl)).contains(s[0])) keep.add(s);
        cls = cl;''')
fix(J, 'for (String s : defaultSubs(cl)) subs.add(new String[]{s});',
    'for (String s : defaultSubs(cl)) subs.add(new String[]{s});\n        subs.addAll(keep);')

# 7. Tabs cannot be opened before a class is chosen
fix(J, 'if (t == 0) showCards();', 'if (cls == null) { showClassPicker(); return; }\n        if (t == 0) showCards();')

# 8. Back button returns to Cards instead of closing the app
fix(J, 'int lastSlot = 0;', 'int lastSlot = 0;\n    boolean overlay = false;')
fix(J, 'void showSettings() {', 'void showSettings() {\n        overlay = true;')
fix(J, 'void showClassPicker() {', 'void showClassPicker() {\n        overlay = true;')
fix(J, 'void selectTab(int t) {', '''@Override
    public void onBackPressed() {
        if (name != null && cls != null && (overlay || tab != 0)) selectTab(overlay ? tab : 0);
        else super.onBackPressed();
    }

    void selectTab(int t) {
        overlay = false;''')
print("All fixes applied")# Run after create_project.py (and fix.py, if you use it).
import glob
J = "app/src/main/java/com/recallo/app/MainActivity.java"

def fix(old, new):
    text = open(J, encoding="utf-8").read()
    if text.count(old) != 1:
        raise SystemExit("Could not apply upgrade at: " + old)
    open(J, "w", encoding="utf-8").write(text.replace(old, new))

FEATURES = r'''// ---------------- EXTRAS ----------------
    void extraButtons(LinearLayout ll) {
        String[] names = {"\uD83E\uDDE0 Quiz me", "\u2728 Make cards from notes",
            "\uD83D\uDD0D Search", "\uD83D\uDCC5 Set exam date"};
        for (int i = 0; i < names.length; i++) {
            final int k = i;
            Button b = pill(names[i], "#4B8B72");
            b.setOnClickListener(v -> {
                if (k == 0) startQuiz();
                else if (k == 1) cardsFromNotes();
                else if (k == 2) search();
                else examDate();
            });
            ll.addView(b, lp(M, dp(58), 0, dp(10), 0, 0));
        }
    }

    void toast(String s) { Toast.makeText(this, s, Toast.LENGTH_LONG).show(); }

    void startQuiz() {
        List<String[]> q = subjCards();
        java.util.HashSet<String> answers = new java.util.HashSet<>();
        for (String[] s : q) answers.add(s[2]);
        if (answers.size() < 4) { toast("Add at least 4 different cards first"); return; }
        Collections.shuffle(q);
        quizStep(q, 0, 0);
    }

    void quizStep(final List<String[]> q, final int i, final int score) {
        final int total = Math.min(10, q.size());
        if (i >= total) {
            new AlertDialog.Builder(this).setTitle("Score: " + score + " / " + total)
                .setPositiveButton("Done", null).show();
            showCards();
            return;
        }
        final String[] cd = q.get(i);
        List<String> wrong = new ArrayList<>();
        for (String[] s : q) if (!s[2].equals(cd[2]) && !wrong.contains(s[2])) wrong.add(s[2]);
        Collections.shuffle(wrong);
        final List<String> o = new ArrayList<>(wrong.subList(0, 3));
        o.add(cd[2]);
        Collections.shuffle(o);
        TextView title = text((i + 1) + ". " + cd[1], 18, TX, true);
        title.setPadding(dp(24), dp(20), dp(24), dp(8));
        new AlertDialog.Builder(this).setCustomTitle(title)
            .setItems(o.toArray(new String[0]), (d, x) -> {
                boolean ok = o.get(x).equals(cd[2]);
                recordCard(sub, ok);
                reviewBar(ok);
                toast(ok ? "Correct! \u2705" : "Answer: " + cd[2]);
                quizStep(q, i + 1, score + (ok ? 1 : 0));
            }).show();
    }

    void cardsFromNotes() {
        int made = 0;
        for (String[] n : notes) {
            if (!n[0].equals(sub)) continue;
            for (String line : n[2].split("\n")) {
                String[] p = line.trim().split("\\s*(=|:| - )\\s*", 2);
                if (p.length < 2 || p[0].isEmpty() || p[1].isEmpty()) continue;
                boolean has = false;
                for (String[] s : subjCards()) if (s[1].equals(p[0])) has = true;
                if (!has) { cards.add(new String[]{sub, p[0], p[1], "0"}); made++; }
            }
        }
        write("c8", cards);
        review = null;
        deckDone = false;
        toast(made == 0 ? "Write note lines like: Osmosis = movement of water" : made + " cards made");
        showCards();
    }

    void search() {
        final EditText e = field("Word to find");
        new AlertDialog.Builder(this).setTitle("Search notes and cards").setView(dialogBox(e))
            .setPositiveButton("Search", (d, x) -> {
                String q = e.getText().toString().trim().toLowerCase();
                if (q.isEmpty()) return;
                StringBuilder r = new StringBuilder();
                for (String[] n : notes)
                    if ((n[1] + " " + n[2]).toLowerCase().contains(q))
                        r.append("\uD83D\uDCDD ").append(n[0]).append(": ").append(n[1]).append("\n").append(n[2]).append("\n\n");
                for (String[] s : cards)
                    if ((s[1] + " " + s[2]).toLowerCase().contains(q))
                        r.append("\uD83C\uDCCF ").append(s[0]).append(": ").append(s[1]).append("\n").append(s[2]).append("\n\n");
                new AlertDialog.Builder(this).setTitle("Results")
                    .setMessage(r.length() == 0 ? "Nothing found" : r.toString())
                    .setPositiveButton("Close", null).show();
            }).setNegativeButton("Cancel", null).show();
    }

    void examDate() {
        Calendar now = Calendar.getInstance();
        new android.app.DatePickerDialog(this, (v, y, mo, da) -> {
            Calendar t = Calendar.getInstance();
            t.set(y, mo, da, 12, 0);
            long ms = t.getTimeInMillis();
            sp.edit().putLong("exam", (ms + TimeZone.getDefault().getOffset(ms)) / 86400000L).apply();
            tvQuote.setText(examLine());
        }, now.get(Calendar.YEAR), now.get(Calendar.MONTH), now.get(Calendar.DAY_OF_MONTH)).show();
    }

    String examLine() {
        long left = sp.getLong("exam", -1) - day();
        if (left < 0) return quote();
        return (left == 0 ? "\uD83C\uDF40 Exam today. You can do it!" : "\uD83D\uDCC5 Days to your exam: " + left)
            + "\n" + quote();
    }

    View lastBar;

    void reviewBar(boolean ok) {
        try {
            Vibrator v = (Vibrator) getSystemService(Context.VIBRATOR_SERVICE);
            if (Build.VERSION.SDK_INT >= 26)
                v.vibrate(VibrationEffect.createOneShot(ok ? 40 : 180, VibrationEffect.DEFAULT_AMPLITUDE));
            else v.vibrate(ok ? 40 : 180);
        } catch (Exception e) { }
        final FrameLayout host = findViewById(android.R.id.content);
        if (lastBar != null) host.removeView(lastBar);
        final LinearLayout bar = new LinearLayout(this);
        bar.setOrientation(LinearLayout.VERTICAL);
        bar.setPadding(dp(18), dp(14), dp(18), dp(14));
        GradientDrawable g = rounded(c("#F2111118"), 20);
        g.setStroke(dp(1), c("#C6FF3D"));
        bar.setBackground(g);
        bar.setElevation(dp(16));
        int today = countOn("a_", day());
        bar.addView(text(ok ? "\u2728 Great recall!  +5 XP" : "\uD83D\uDD01 You'll get it next time  +1 XP", 16, "#FFFFFF", true));
        bar.addView(text("Today: " + today + " / " + DAILY_GOAL, 12, "#C6FF3D", false));
        bar.addView(progBar(Math.min(100, today * 100 / DAILY_GOAL), "#C6FF3D", "#33FFFFFF"), lp(M, dp(8), 0, dp(8), 0, 0));
        FrameLayout.LayoutParams p = new FrameLayout.LayoutParams(M, W, Gravity.BOTTOM);
        p.setMargins(dp(16), 0, dp(16), dp(88));
        host.addView(bar, p);
        lastBar = bar;
        bar.setTranslationY(dp(60));
        bar.setAlpha(0f);
        bar.animate().translationY(0f).alpha(1f).setDuration(250).start();
        bar.postDelayed(() -> host.removeView(bar), 1600);
    }

    // ---------------- PROGRESS ----------------'''

fix("// ---------------- PROGRESS ----------------", FEATURES)
fix("ll.addView(add, lp(M, dp(58), 0, dp(16), 0, 0));",
    "ll.addView(add, lp(M, dp(58), 0, dp(16), 0, 0));\n        extraButtons(ll);")
fix("tvQuote = text(quote(), 13, SUB, false);", "tvQuote = text(examLine(), 13, SUB, false);")

# Premium buttons, gold-edged cards, buzz and bar on review
fix("recordCard(cd[0], got);", "recordCard(cd[0], got);\n        reviewBar(got);")
fix("b.setBackground(rounded(c(color), 30));",
    "GradientDrawable g = new GradientDrawable(GradientDrawable.Orientation.TOP_BOTTOM,\n"
    "            new int[]{c(color), android.graphics.Color.rgb(Color.red(c(color)) * 3 / 4,\n"
    "                Color.green(c(color)) * 3 / 4, Color.blue(c(color)) * 3 / 4)});\n"
    "        g.setCornerRadius(dp(30));\n"
    "        g.setStroke(dp(1), c(\"#80C6FF3D\"));\n"
    "        b.setBackground(g);")
fix("b.setStateListAnimator(null);", "b.setStateListAnimator(null);\n        b.setElevation(dp(6));")
fix("new int[]{c(a), c(b)});", "new int[]{c(a), c(b)});\n        g.setStroke(dp(1), c(\"#80C6FF3D\"));")
fix("f.setBackground(rounded(c(fill), 6));",
    'f.setBackground(rounded(c(fill.equals("#10B981") ? "#C6FF3D" : fill), 6));')

# New animated opening screen
fix("splash.setBackgroundColor(Color.WHITE);", 'splash.setBackgroundColor(c("#0B0B12"));')
fix("splash.addView(logo, new LinearLayout.LayoutParams(dp(160), dp(160)));",
    r"""TextView boom = text("\uD83E\uDDE0\u26A1", 76, "#FFFFFF", false);
        splash.addView(boom, lp(W, W, 0, 0, 0, 0));
        boom.setScaleX(0f);
        boom.setScaleY(0f);
        boom.setRotation(-30f);
        boom.animate().scaleX(1f).scaleY(1f).rotation(0f).setDuration(650)
            .setInterpolator(new android.view.animation.OvershootInterpolator(3f)).start();""")
fix('text("Recallo", 32, "#065F46", true)', 'text("recallo", 54, "#C6FF3D", true)')
fix('text("Study smarter. Remember more.", 14, "#5B7266", false)',
    r'text("lock in. level up. \uD83D\uDD25", 17, "#FFFFFF", true)')
fix("splash.addView(sn, lp(W, W, 0, dp(8), 0, 0));",
    "splash.addView(sn, lp(W, W, 0, dp(8), 0, 0));\n"
    "        sn.setAlpha(0f);\n"
    "        sn.setTranslationY(dp(50));\n"
    "        sn.animate().alpha(1f).translationY(0f).setStartDelay(300).setDuration(450).start();")
fix("setStartDelay(1100)", "setStartDelay(1700)")

# Gen Z colours
COLORS = {"10B981": "FF3D81", "065F46": "FF7A1A", "0B6B4F": "E6286E", "4B8B72": "3A3A48",
    "0E9F6E": "E6286E", "2EE59D": "C6FF3D", "34D399": "C6FF3D", "0B7A5E": "1F1F2B",
    "064E3B": "0B0B12", "6EE7B7": "C6FF3D", "4D9B87": "5A5A70", "B9F5DD": "D9FF8A",
    "1A2A20": "1E1E28", "E3F5EB": "FFEAF2", "D5EDE0": "F3DCE6", "141C17": "15151D",
    "0E1511": "101016", "050A07": "08080C", "F2FBF6": "FFF7FA", "0F2A1D": "17171F",
    "5B7266": "5F5F6E", "A8B8AE": "B8B8C6"}
for path in [J] + glob.glob("app/src/main/res/**/*.xml", recursive=True):
    text = open(path, encoding="utf-8").read()
    for old, new in COLORS.items():
        text = text.replace(old, new)
    open(path, "w", encoding="utf-8").write(text)
print("Upgrade applied")# Run after create_project.py and the upgrade.
J = "app/src/main/java/com/recallo/app/MainActivity.java"

def fix(old, new):
    text = open(J, encoding="utf-8").read()
    if text.count(old) != 1:
        raise SystemExit("Could not apply focus update at: " + old)
    open(J, "w", encoding="utf-8").write(text.replace(old, new))

# 1. Choose any focus time from 1 to 180 minutes
fix("ll.addView(row, lp(M, W, 0, 0, 0, dp(18)));", r'''ll.addView(row, lp(M, W, 0, 0, 0, dp(18)));
            Button own = pill("\u270F Set my own time", "#3A3A48");
            own.setOnClickListener(v -> {
                final EditText e = field("Minutes (1 to 180)");
                e.setInputType(InputType.TYPE_CLASS_NUMBER);
                new AlertDialog.Builder(this).setTitle("Focus time").setView(dialogBox(e))
                    .setPositiveButton("Set", (d, x) -> {
                        int min = 0;
                        try { min = Integer.parseInt(e.getText().toString().trim()); }
                        catch (Exception ex) { }
                        if (min < 1 || min > 180) {
                            Toast.makeText(this, "Enter 1 to 180", Toast.LENGTH_SHORT).show();
                            return;
                        }
                        pauseTimer();
                        setDuration(min);
                    }).setNegativeButton("Cancel", null).show();
            });
            ll.addView(own, lp(M, dp(58), 0, 0, 0, dp(14)));''')

# 2. A message every 2 minutes while you use other apps during focus
fix("int lastSlot = 0;", "int lastSlot = 0;\n    int awaySec = 0;")
fix("if (!fg && screenOn()) {", r'''if (fg) awaySec = 0;
                else if (screenOn() && ++awaySec % 120 == 0) {
                    buzz(MainActivity.this);
                    notifyUser(MainActivity.this, 2, "Still on your phone? \uD83D\uDCF5",
                        (awaySec / 60) + " minutes away. Come back to your focus session.");
                }
                if (false) {''')
fix("for 5 minutes during", "for 2 minutes during")

# 3. Quiz: 5 questions, starting with ones that were not in the last quiz
fix("Math.min(10, q.size())", "Math.min(5, q.size())")
fix("quizStep(q, 0, 0);", r'''final java.util.Set<String> last = sp.getStringSet("lq_" + sub, new java.util.HashSet<String>());
        Collections.sort(q, (a, b) -> Boolean.compare(last.contains(a[1]), last.contains(b[1])));
        java.util.HashSet<String> now = new java.util.HashSet<>();
        for (int k = 0; k < Math.min(5, q.size()); k++) now.add(q.get(k)[1]);
        sp.edit().putStringSet("lq_" + sub, now).apply();
        quizStep(q, 0, 0);''')
print("Focus update applied")

# ===== STEP 2 PATCH =====
import re
_p = "app/src/main/java/com/recallo/app/MainActivity.java"
_r = "app/src/main/java/com/recallo/app/FocusReceiver.java"
_t = open(_p).read()

def _sub(pat, new, s, label):
    s2, n = re.subn(pat, lambda m: new, s, count=1, flags=re.S)
    if n == 0:
        print("PATCH2 WARNING:", label)
    return s2

def _rep(old, new, s, label):
    if old in s:
        return s.replace(old, new, 1)
    print("PATCH2 WARNING:", label)
    return s

w("app/src/main/res/drawable/ic_fire.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#F59E0B" android:pathData="M12,1.5 C12.8,5 17.5,8 17.5,13.5 C17.5,18 15,21.5 12,21.5 C9,21.5 6.5,18 6.5,13.5 C6.5,11 7.6,9.2 9,8 C9.2,9.8 10,10.8 11,11 C10.8,7.5 11,4 12,1.5 Z" />
    <path android:fillColor="#FDE68A" android:pathData="M12,21.5 C10.2,21.5 9,19.6 9,17.5 C9,15.5 10.5,14 12,12.5 C13.5,14 15,15.5 15,17.5 C15,19.6 13.8,21.5 12,21.5 Z" />
</vector>
""")

w("app/src/main/res/drawable/ic_bolt.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FACC15" android:pathData="M13,2 L5,13.5 L11,13.5 L10,22 L19,10 L13,10 Z" />
</vector>
""")

w("app/src/main/res/drawable/ic_check_on.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#38BDF8" android:pathData="M12,2 C6.48,2 2,6.48 2,12 C2,17.52 6.48,22 12,22 C17.52,22 22,17.52 22,12 C22,6.48 17.52,2 12,2 Z" />
    <path android:strokeColor="#FFFFFF" android:strokeWidth="2.2" android:strokeLineCap="round" android:strokeLineJoin="round" android:pathData="M7,12.5 L10.5,16 L17,9" />
</vector>
""")

w("app/src/main/res/drawable/ic_check_off.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:strokeColor="#6F82B0" android:strokeWidth="2" android:pathData="M12,2 C6.48,2 2,6.48 2,12 C2,17.52 6.48,22 12,22 C17.52,22 22,17.52 22,12 C22,6.48 17.52,2 12,2 Z" />
</vector>
""")

_buzz = r'''    static void buzz(Context ctx) {
        try {
            Vibrator v = (Vibrator) ctx.getSystemService(Context.VIBRATOR_SERVICE);
            long[] p = {0, 600, 250, 600, 250, 1000};
            android.media.AudioAttributes aa = new android.media.AudioAttributes.Builder()
                .setUsage(android.media.AudioAttributes.USAGE_ALARM)
                .setContentType(android.media.AudioAttributes.CONTENT_TYPE_SONIFICATION).build();
            if (Build.VERSION.SDK_INT >= 26) v.vibrate(VibrationEffect.createWaveform(p, -1), aa);
            else v.vibrate(p, -1);
        } catch (Exception e) { }
    }
'''
_t = _sub(r"    static void buzz\(Context ctx\) \{.*?\n    \}\n", _buzz, _t, "buzz")

_notify = r'''    static void notifyUser(Context ctx, int id, String title, String msg) {
        try {
            NotificationManager nm = (NotificationManager) ctx.getSystemService(Context.NOTIFICATION_SERVICE);
            Notification.Builder nb;
            if (Build.VERSION.SDK_INT >= 26) {
                NotificationChannel ch = new NotificationChannel("recallo2", "Recallo alerts",
                    NotificationManager.IMPORTANCE_HIGH);
                ch.setSound(null, null);
                ch.enableVibration(false);
                nm.createNotificationChannel(ch);
                nb = new Notification.Builder(ctx, "recallo2");
            } else {
                nb = new Notification.Builder(ctx);
            }
            Intent open = new Intent(ctx, MainActivity.class);
            PendingIntent pi = PendingIntent.getActivity(ctx, 0, open,
                PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
            nb.setSmallIcon(R.drawable.ic_cards).setContentTitle(title).setContentText(msg)
                .setPriority(Notification.PRIORITY_HIGH).setAutoCancel(true).setContentIntent(pi);
            nm.notify(id, nb.build());
        } catch (Exception e) { }
    }
'''
_t = _sub(r"    static void notifyUser\(Context ctx, int id, String title, String msg\) \{.*?\n    \}\n", _notify, _t, "notifyUser")

_fmt = r'''    String fmt(long ms) {
        long s = ms / 1000;
        if (s >= 3600) return String.format(Locale.US, "%d:%02d:%02d", s / 3600, (s % 3600) / 60, s % 60);
        return String.format(Locale.US, "%02d:%02d", s / 60, s % 60);
    }

    long num(EditText e) {
        try {
            return Long.parseLong(e.getText().toString().trim());
        } catch (Exception ex) {
            return 0;
        }
    }

    void setDurationMs(long ms) {
        totalMs = ms;
        leftMs = ms;
        lastSlot = 0;
        showFocus();
    }

    void askNotifPermission() {
        if (Build.VERSION.SDK_INT >= 33
            && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"}, 1);
        }
    }
'''
_t = _sub(r"    String fmt\(long ms\) \{.*?\n    \}\n", _fmt, _t, "fmt")

_t = _rep("    void startTimer() {\n        if (running) return;\n",
          "    void startTimer() {\n        if (running) return;\n        askNotifPermission();\n", _t, "startTimer")

_t = re.sub(r'            TextView custom = text\("Custom".*?            row\.addView\(custom\);\n', "", _t, flags=re.S)

_chip = r'''            TextView custom = text("Custom", 14, SUB, true);
            custom.setPadding(dp(14), dp(10), dp(14), dp(10));
            custom.setBackground(rounded(c(CHIP), 20));
            custom.setOnClickListener(v -> {
                final EditText eh = field("Hours");
                final EditText em = field("Minutes");
                final EditText es = field("Seconds");
                eh.setInputType(InputType.TYPE_CLASS_NUMBER);
                em.setInputType(InputType.TYPE_CLASS_NUMBER);
                es.setInputType(InputType.TYPE_CLASS_NUMBER);
                new AlertDialog.Builder(this).setTitle("Custom focus time")
                    .setView(dialogBox(eh, em, es))
                    .setPositiveButton("Set", (d, x) -> {
                        long total = num(eh) * 3600 + num(em) * 60 + num(es);
                        if (total >= 5 && total <= 12 * 3600) setDurationMs(total * 1000L);
                        else Toast.makeText(this, "Pick between 5 seconds and 12 hours", Toast.LENGTH_SHORT).show();
                    }).setNegativeButton("Cancel", null).show();
            });
            row.addView(custom);
'''
_t = _rep("            ll.addView(row, lp(M, W, 0, 0, 0, dp(18)));\n",
          _chip + "            ll.addView(row, lp(M, W, 0, 0, 0, dp(18)));\n", _t, "custom chip")

_test = r'''        ll.addView(reset, lp(M, dp(58), 0, 0, 0, dp(10)));
        Button test = pill("Test buzz + alert", "#2563EB");
        test.setOnClickListener(v -> {
            askNotifPermission();
            buzz(this);
            notifyUser(this, 3, "Recallo test", "If you can see this, alerts work.");
        });
        ll.addView(test, lp(M, dp(58), 0, 0, 0, dp(14)));
'''
_t = _rep("        ll.addView(reset, lp(M, dp(58), 0, 0, 0, dp(14)));\n", _test, _t, "test button")

_t = _rep("    int lastSlot = 0;\n", "    int lastSlot = 0;\n    String noteQ = \"\";\n", _t, "noteQ field")

_search = r'''        ll.addView(text("Notes \u2022 " + sub, 22, TX, true), lp(M, W, 0, 0, 0, dp(12)));
        final EditText sq = field("Search all notes...");
        sq.setText(noteQ);
        sq.setSingleLine(true);
        sq.setImeOptions(android.view.inputmethod.EditorInfo.IME_ACTION_SEARCH);
        sq.setTextColor(c(TX));
        sq.setHintTextColor(c(MUTE));
        sq.setPadding(dp(18), dp(12), dp(18), dp(12));
        sq.setBackground(rounded(c(CHIP), 26));
        sq.setOnEditorActionListener((tv, actionId, ev) -> {
            noteQ = sq.getText().toString().trim();
            showNotes();
            return true;
        });
        ll.addView(sq, lp(M, W, 0, 0, 0, dp(12)));
        if (!noteQ.isEmpty()) {
            TextView clr = text("Showing results for \"" + noteQ + "\"   \u2715 Clear", 13, ACC, true);
            clr.setOnClickListener(v -> {
                noteQ = "";
                showNotes();
            });
            ll.addView(clr, lp(M, W, 0, 0, 0, dp(12)));
        }
'''
_t = _rep(r'''        ll.addView(text("Notes \u2022 " + sub, 22, TX, true), lp(M, W, 0, 0, 0, dp(12)));
''', _search, _t, "notes search bar")

_filter = r'''            if (noteQ.isEmpty()) {
                if (!n[0].equals(sub)) continue;
            } else {
                String hay = (n[1] + " " + n[2] + " " + n[0]).toLowerCase();
                if (!hay.contains(noteQ.toLowerCase())) continue;
            }
'''
_t = _rep("            if (!n[0].equals(sub)) continue;\n", _filter, _t, "notes filter")

_streak = r'''    void refreshStreak() {
        if (tvStreak == null) return;
        android.text.SpannableStringBuilder sb = new android.text.SpannableStringBuilder();
        sb.append(" ");
        Drawable f = getResources().getDrawable(R.drawable.ic_fire, null);
        f.setBounds(0, 0, dp(18), dp(18));
        sb.setSpan(new android.text.style.ImageSpan(f, android.text.style.ImageSpan.ALIGN_BOTTOM), 0, 1, 0);
        sb.append(" " + sp.getInt("streak8", 0) + "   ");
        int q = sb.length();
        sb.append(" ");
        Drawable bo = getResources().getDrawable(R.drawable.ic_bolt, null);
        bo.setBounds(0, 0, dp(18), dp(18));
        sb.setSpan(new android.text.style.ImageSpan(bo, android.text.style.ImageSpan.ALIGN_BOTTOM), q, q + 1, 0);
        sb.append(" " + sp.getInt("xp8", 0));
        tvStreak.setText(sb);
    }
'''
_t = _sub(r"    void refreshStreak\(\) \{.*?\n    \}\n", _streak, _t, "refreshStreak")

_t = _rep(r'''(done ? "\u2611  " : "\u2610  ") + t[0]''', "t[0]", _t, "task text")
_t = _rep("if (done) item.setPaintFlags(item.getPaintFlags() | Paint.STRIKE_THRU_TEXT_FLAG);",
          "if (done) item.setPaintFlags(item.getPaintFlags() | Paint.STRIKE_THRU_TEXT_FLAG);\n"
          "            item.setGravity(Gravity.CENTER_VERTICAL);\n"
          "            item.setCompoundDrawablesWithIntrinsicBounds(done ? R.drawable.ic_check_on : R.drawable.ic_check_off, 0, 0, 0);\n"
          "            item.setCompoundDrawablePadding(dp(14));", _t, "task icon")

_name = r'''    void showNamePage() {
        LinearLayout ll = page();
        ll.setGravity(Gravity.CENTER_HORIZONTAL);
        ImageView lg = new ImageView(this);
        lg.setImageResource(R.drawable.ic_logo);
        roundView(lg, 28);
        lg.setElevation(dp(10));
        ll.addView(lg, lp(dp(96), dp(96), 0, dp(24), 0, dp(20)));
        TextView h = text(name == null ? "Welcome to Recallo" : "Change your name", 28, TX, true);
        h.setGravity(Gravity.CENTER);
        ll.addView(h, lp(M, W, 0, 0, 0, 0));
        TextView sub2 = text("Let's make studying feel easy. What should we call you?", 15, SUB, false);
        sub2.setGravity(Gravity.CENTER);
        ll.addView(sub2, lp(M, W, dp(8), dp(8), dp(8), dp(24)));
        final EditText e = field("Your first name");
        e.setTextColor(c(TX));
        e.setHintTextColor(c(MUTE));
        e.setTextSize(20);
        e.setGravity(Gravity.CENTER);
        e.setSingleLine(true);
        e.setBackground(rounded(c(GLASS), 26));
        e.setPadding(dp(20), dp(16), dp(20), dp(16));
        e.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_FLAG_CAP_WORDS);
        if (name != null) e.setText(name);
        ll.addView(e, lp(M, W, 0, 0, 0, dp(22)));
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
'''
_t = _sub(r"    void showNamePage\(\) \{.*?\n    \}\n", _name, _t, "showNamePage")

_cls = r'''    void showClassPicker() {
        animateNext = true;
        LinearLayout ll = page();
        ll.addView(text("Pick your class", 28, TX, true));
        ll.addView(text("We'll load subjects and cards made for you.", 15, SUB, false),
            lp(M, W, 0, dp(6), 0, dp(20)));
        String[] desc = {"Maths, Science, English, Social, Hindi", "Board-exam focused cards",
            "Physics, Chemistry, Maths, Biology", "Accounts, Business, Economics",
            "Maths, coding, economics, writing"};
        for (int i = 0; i < CLASSES.length; i++) {
            final String cl = CLASSES[i];
            LinearLayout cv = new LinearLayout(this);
            cv.setOrientation(LinearLayout.VERTICAL);
            cv.setPadding(dp(20), dp(16), dp(20), dp(16));
            cv.setBackground(rounded(c(GLASS), 22));
            cv.setElevation(dark ? 0 : dp(3));
            cv.addView(text(cl, 18, TX, true));
            cv.addView(text(desc[i], 13, SUB, false), lp(M, W, 0, dp(2), 0, 0));
            cv.setOnClickListener(v -> setClass(cl));
            cv.setAlpha(0f);
            cv.setTranslationY(dp(30));
            cv.animate().alpha(1f).translationY(0f).setStartDelay(80L * i).setDuration(380).start();
            ll.addView(cv, lp(M, W, 0, 0, 0, dp(12)));
        }
    }
'''
_t = _sub(r"    void showClassPicker\(\) \{.*?\n    \}\n", _cls, _t, "showClassPicker")

if "h < 5" not in _t:
    _t = _rep("String g = h < 12 ?", 'String g = h < 5 ? "Good night" : h < 12 ?', _t, "greeting")

_emoji = [r"\uD83D\uDD25", r"\u26A1", r"\uD83D\uDC4B", r"\u2728", r"\u2699", r"\uD83C\uDF89",
          r"\uD83D\uDD01", r"\uD83D\uDCC8", r"\uD83C\uDFAF", r"\uD83D\uDCF7", r"\u2705",
          r"\u23F1", r"\uD83D\uDCF5", r"\u2713"]
for _e in _emoji:
    _t = _t.replace(_e + " ", "").replace(" " + _e, "").replace(_e, "")

open(_p, "w").write(_t)

_rc = open(_r).read()
for _e in _emoji:
    _rc = _rc.replace(" " + _e, "").replace(_e, "")
open(_r, "w").write(_rc)

# ===== STEP 3 PATCH: quiz + progress =====
import re
_p3 = "app/src/main/java/com/recallo/app/MainActivity.java"
_u = open(_p3).read()

def _sub3(pat, new, s, label):
    s2, n = re.subn(pat, lambda m: new, s, count=1, flags=re.S)
    if n == 0:
        print("PATCH3 WARNING:", label)
    return s2

def _rep3(old, new, s, label):
    if old in s:
        return s.replace(old, new, 1)
    print("PATCH3 WARNING:", label)
    return s

_u = _rep3("    int lastSlot = 0;\n",
           "    int lastSlot = 0;\n"
           "    List<String[]> quizQs = new ArrayList<>();\n"
           "    List<String[]> quizWrong = new ArrayList<>();\n"
           "    int qi = 0, qScore = 0;\n", _u, "quiz fields")

_u = _rep3("        ll.addView(add, lp(M, dp(58), 0, dp(16), 0, 0));\n",
           "        ll.addView(add, lp(M, dp(58), 0, dp(16), 0, 0));\n"
           "        Button quizBtn = pill(\"Test yourself\", \"#2563EB\");\n"
           "        quizBtn.setOnClickListener(v -> startQuiz());\n"
           "        ll.addView(quizBtn, lp(M, dp(58), 0, dp(12), 0, 0));\n", _u, "quiz button")

_progress = r'''    void showProgress() {
        LinearLayout ll = page();
        ll.addView(text("Your progress", 26, TX, true), lp(M, W, 0, 0, 0, dp(4)));
        ll.addView(text("Last 7 days", 13, SUB, false), lp(M, W, 0, 0, 0, dp(14)));
        long d = day();
        String[] dn = {"Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"};
        int sumR = 0, sumA = 0;
        int[] val = new int[7];
        String[] lab = new String[7];
        for (int i = 6; i >= 0; i--) {
            int r = countOn("r_", d - i);
            int a = countOn("a_", d - i);
            val[6 - i] = r;
            sumR += r;
            sumA += a;
            Calendar cal = Calendar.getInstance();
            cal.add(Calendar.DAY_OF_YEAR, -i);
            lab[6 - i] = dn[cal.get(Calendar.DAY_OF_WEEK) - 1];
        }
        int acc = sumA == 0 ? 0 : sumR * 100 / sumA;
        int xp = sp.getInt("xp8", 0);
        int streak = sp.getInt("streak8", 0);

        LinearLayout hero = new LinearLayout(this);
        hero.setGravity(Gravity.CENTER_VERTICAL);
        hero.setPadding(dp(18), dp(18), dp(18), dp(18));
        hero.setBackground(grad("#10B981", "#065F46", 28));
        hero.setElevation(dp(8));
        hero.addView(new RingView(this, acc, "accuracy"), new LinearLayout.LayoutParams(dp(130), dp(130)));
        LinearLayout right = new LinearLayout(this);
        right.setOrientation(LinearLayout.VERTICAL);
        right.setPadding(dp(18), 0, 0, 0);
        right.addView(text("Reviewed", 12, "#BFD7FF", true));
        right.addView(text(sumA + " cards", 18, "#FFFFFF", true), lp(M, W, 0, 0, 0, dp(8)));
        right.addView(text("Correct", 12, "#BFD7FF", true));
        right.addView(text(sumR + " answers", 18, "#FFFFFF", true), lp(M, W, 0, 0, 0, dp(8)));
        right.addView(text("Streak", 12, "#BFD7FF", true));
        right.addView(text(streak + " days", 18, "#FFFFFF", true));
        hero.addView(right, new LinearLayout.LayoutParams(0, W, 1f));
        ll.addView(hero, lp(M, W, 0, 0, 0, dp(14)));

        LinearLayout chartCard = new LinearLayout(this);
        chartCard.setOrientation(LinearLayout.VERTICAL);
        chartCard.setPadding(dp(18), dp(16), dp(18), dp(10));
        chartCard.setBackground(rounded(c(GLASS), 24));
        chartCard.setElevation(dark ? 0 : dp(3));
        chartCard.addView(text("Correct answers per day", 15, TX, true), lp(M, W, 0, 0, 0, dp(6)));
        chartCard.addView(new BarChart(this, val, lab), new LinearLayout.LayoutParams(M, dp(170)));
        ll.addView(chartCard, lp(M, W, 0, 0, 0, dp(14)));

        LinearLayout lv = new LinearLayout(this);
        lv.setOrientation(LinearLayout.VERTICAL);
        lv.setPadding(dp(18), dp(16), dp(18), dp(16));
        lv.setBackground(rounded(c(GLASS), 24));
        lv.setElevation(dark ? 0 : dp(3));
        lv.addView(text("Level " + (xp / 100 + 1) + "   |   " + xp + " XP", 16, TX, true));
        lv.addView(progBar(xp % 100, "#10B981", dark ? "#1A2A20" : "#D5EDE0"), lp(M, dp(10), 0, dp(10), 0, dp(6)));
        lv.addView(text((100 - xp % 100) + " XP to next level", 12, SUB, false));
        ll.addView(lv, lp(M, W, 0, 0, 0, dp(14)));

        int todayN = countOn("a_", d);
        LinearLayout goal = new LinearLayout(this);
        goal.setOrientation(LinearLayout.VERTICAL);
        goal.setPadding(dp(18), dp(16), dp(18), dp(16));
        goal.setBackground(rounded(c(GLASS), 24));
        goal.setElevation(dark ? 0 : dp(3));
        goal.addView(text("Daily goal   " + Math.min(todayN, DAILY_GOAL) + " / " + DAILY_GOAL + " cards", 16, TX, true));
        goal.addView(progBar(Math.min(100, todayN * 100 / DAILY_GOAL), "#10B981", dark ? "#1A2A20" : "#D5EDE0"),
            lp(M, dp(10), 0, dp(10), 0, 0));
        ll.addView(goal, lp(M, W, 0, 0, 0, dp(14)));

        int worst = 101;
        String worstName = null;
        ll.addView(text("Subject mastery", 18, TX, true), lp(M, W, 0, dp(4), 0, dp(10)));
        for (String[] s : subs) {
            int sa = sp.getInt("sa_" + s[0], 0);
            int sr = sp.getInt("sr_" + s[0], 0);
            int p = sa == 0 ? 0 : sr * 100 / sa;
            String st, col;
            if (sa == 0) { st = "No data yet"; col = MUTE; }
            else if (p >= 80) { st = "Strong"; col = "#22C55E"; }
            else if (p >= 50) { st = "Improving"; col = "#F59E0B"; }
            else { st = "Fading"; col = "#F43F5E"; }
            if (sa > 0 && p < worst) { worst = p; worstName = s[0]; }
            LinearLayout item = new LinearLayout(this);
            item.setOrientation(LinearLayout.VERTICAL);
            item.setPadding(dp(18), dp(14), dp(18), dp(14));
            item.setBackground(rounded(c(GLASS), 20));
            item.setElevation(dark ? 0 : dp(3));
            LinearLayout top = new LinearLayout(this);
            top.addView(text(s[0], 16, TX, true), new LinearLayout.LayoutParams(0, W, 1f));
            top.addView(text(sa == 0 ? st : p + "%  " + st, 13, col, true));
            item.addView(top);
            item.addView(progBar(p, col, dark ? "#1A2A20" : "#D5EDE0"), lp(M, dp(8), 0, dp(8), 0, 0));
            ll.addView(item, lp(M, W, 0, 0, 0, dp(10)));
        }
        LinearLayout tip = new LinearLayout(this);
        tip.setOrientation(LinearLayout.VERTICAL);
        tip.setPadding(dp(18), dp(14), dp(18), dp(14));
        tip.setBackground(rounded(c(CHIP), 20));
        tip.addView(text("Insight", 12, ACC, true));
        tip.addView(text(worstName == null
            ? "Review some cards or take a quiz to unlock insights."
            : "Revise " + worstName + " today. You are at " + worst + "% there.", 14, TX, false),
            lp(M, W, 0, dp(2), 0, 0));
        ll.addView(tip, lp(M, W, 0, dp(4), 0, 0));
    }
'''
_u = _sub3(r"    void showProgress\(\) \{.*?\n    \}\n", _progress, _u, "showProgress")

_quiz = r'''    // ---------------- QUIZ ----------------
    void startQuiz() {
        List<String[]> pool = subjCards();
        if (pool.size() < 2) {
            Toast.makeText(this, "Add at least 2 cards in " + sub + " first", Toast.LENGTH_SHORT).show();
            return;
        }
        Collections.shuffle(pool, rnd);
        quizQs = new ArrayList<>(pool.subList(0, Math.min(10, pool.size())));
        quizWrong = new ArrayList<>();
        qi = 0;
        qScore = 0;
        animateNext = true;
        showQuizQ();
    }

    void showQuizQ() {
        if (qi >= quizQs.size()) {
            showQuizResult();
            return;
        }
        LinearLayout ll = page();
        final String[] cd = quizQs.get(qi);
        ll.addView(text("Quiz  |  " + sub, 13, SUB, true));
        ll.addView(text("Question " + (qi + 1) + " of " + quizQs.size(), 13, SUB, false),
            lp(M, W, 0, dp(2), 0, dp(8)));
        ll.addView(progBar(qi * 100 / quizQs.size(), "#10B981", dark ? "#1A2A20" : "#D5EDE0"),
            lp(M, dp(8), 0, 0, 0, dp(16)));

        LinearLayout qb = new LinearLayout(this);
        qb.setGravity(Gravity.CENTER);
        qb.setPadding(dp(22), dp(28), dp(22), dp(28));
        qb.setBackground(grad("#10B981", "#065F46", 26));
        qb.setElevation(dp(8));
        TextView qt = text(cd[1], 22, "#FFFFFF", true);
        qt.setGravity(Gravity.CENTER);
        qb.addView(qt);
        ll.addView(qb, lp(M, W, 0, 0, 0, dp(18)));

        List<String> opts = new ArrayList<>();
        opts.add(cd[2]);
        List<String[]> others = new ArrayList<>(subjCards());
        Collections.shuffle(others, rnd);
        for (String[] o1 : others) {
            if (opts.size() >= 4) break;
            if (!opts.contains(o1[2])) opts.add(o1[2]);
        }
        if (opts.size() < 4) {
            List<String[]> any = new ArrayList<>(cards);
            Collections.shuffle(any, rnd);
            for (String[] o2 : any) {
                if (opts.size() >= 4) break;
                if (!opts.contains(o2[2])) opts.add(o2[2]);
            }
        }
        Collections.shuffle(opts, rnd);

        final TextView[] ob = new TextView[opts.size()];
        final boolean[] done = {false};
        final Button next = pill(qi + 1 >= quizQs.size() ? "See results" : "Next", "#10B981");
        next.setVisibility(View.GONE);
        for (int i = 0; i < opts.size(); i++) {
            final String o = opts.get(i);
            final TextView ot = text(o, 16, TX, true);
            ot.setPadding(dp(18), dp(16), dp(18), dp(16));
            ot.setBackground(rounded(c(GLASS), 20));
            ot.setElevation(dark ? 0 : dp(3));
            ob[i] = ot;
            ot.setOnClickListener(v -> {
                if (done[0]) return;
                done[0] = true;
                boolean ok = o.equals(cd[2]);
                if (ok) qScore++; else quizWrong.add(cd);
                recordCard(cd[0], ok);
                for (TextView t2 : ob) {
                    String s2 = t2.getText().toString();
                    if (s2.equals(cd[2])) {
                        t2.setBackground(rounded(Color.parseColor("#22C55E"), 20));
                        t2.setTextColor(Color.WHITE);
                    } else if (t2 == ot) {
                        t2.setBackground(rounded(Color.parseColor("#F43F5E"), 20));
                        t2.setTextColor(Color.WHITE);
                    }
                }
                next.setAlpha(0f);
                next.setVisibility(View.VISIBLE);
                next.animate().alpha(1f).setDuration(250).start();
            });
            ll.addView(ot, lp(M, W, 0, 0, 0, dp(10)));
        }
        next.setOnClickListener(v -> {
            qi++;
            animateNext = true;
            showQuizQ();
        });
        ll.addView(next, lp(M, dp(58), 0, dp(6), 0, 0));
        TextView quit = text("Quit quiz", 13, MUTE, false);
        quit.setGravity(Gravity.CENTER);
        quit.setPadding(0, dp(16), 0, dp(8));
        quit.setOnClickListener(v -> selectTab(0));
        ll.addView(quit, lp(M, W, 0, 0, 0, 0));
    }

    void showQuizResult() {
        animateNext = true;
        LinearLayout ll = page();
        int total = quizQs.size();
        int pct = total == 0 ? 0 : qScore * 100 / total;
        addXp(10 + qScore * 2);
        String msg = pct >= 80 ? "Excellent work!" : (pct >= 50 ? "Good effort, keep going." : "Time to revise these.");
        LinearLayout hero = new LinearLayout(this);
        hero.setOrientation(LinearLayout.VERTICAL);
        hero.setGravity(Gravity.CENTER);
        hero.setPadding(dp(24), dp(28), dp(24), dp(28));
        hero.setBackground(grad("#10B981", "#065F46", 28));
        hero.setElevation(dp(8));
        hero.addView(text("Quiz complete", 14, "#BFD7FF", true));
        hero.addView(text(qScore + " / " + total, 44, "#FFFFFF", true));
        hero.addView(text(pct + "%  |  " + msg, 15, "#FFFFFF", false));
        hero.addView(text("+" + (10 + qScore * 2) + " XP", 13, "#BFD7FF", true), lp(W, W, 0, dp(6), 0, 0));
        ll.addView(hero, lp(M, W, 0, 0, 0, dp(16)));

        if (!quizWrong.isEmpty()) {
            ll.addView(text("Review your misses", 18, TX, true), lp(M, W, 0, 0, 0, dp(10)));
            for (String[] wq : quizWrong) {
                LinearLayout it = new LinearLayout(this);
                it.setOrientation(LinearLayout.VERTICAL);
                it.setPadding(dp(18), dp(14), dp(18), dp(14));
                it.setBackground(rounded(c(GLASS), 20));
                it.setElevation(dark ? 0 : dp(3));
                it.addView(text(wq[1], 15, TX, true));
                it.addView(text("Answer: " + wq[2], 14, "#22C55E", true), lp(M, W, 0, dp(4), 0, 0));
                ll.addView(it, lp(M, W, 0, 0, 0, dp(10)));
            }
            Button rv = pill("Practise missed cards", "#2563EB");
            rv.setOnClickListener(v -> {
                review = new ArrayList<>(quizWrong);
                idx = 0;
                showAns = false;
                deckDone = false;
                selectTab(0);
            });
            ll.addView(rv, lp(M, dp(58), 0, dp(6), 0, dp(10)));
        }
        Button again = pill("Retake quiz", "#10B981");
        again.setOnClickListener(v -> startQuiz());
        ll.addView(again, lp(M, dp(58), 0, 0, 0, dp(10)));
        Button back = pill("Back to cards", "#4B8B72");
        back.setOnClickListener(v -> selectTab(0));
        ll.addView(back, lp(M, dp(58), 0, 0, 0, 0));
    }

    class BarChart extends View {
        int[] vals;
        String[] labs;
        float prog = 0f;
        Paint pt = new Paint(Paint.ANTI_ALIAS_FLAG);

        BarChart(Context ctx, int[] v, String[] l) {
            super(ctx);
            vals = v;
            labs = l;
            android.animation.ValueAnimator va = android.animation.ValueAnimator.ofFloat(0f, 1f);
            va.setDuration(900);
            va.setInterpolator(new DecelerateInterpolator());
            va.addUpdateListener(a -> {
                prog = (Float) a.getAnimatedValue();
                invalidate();
            });
            va.start();
        }

        @Override
        protected void onDraw(android.graphics.Canvas cv) {
            super.onDraw(cv);
            int w = getWidth(), h = getHeight();
            int max = 5;
            for (int x : vals) if (x > max) max = x;
            float slot = w / 7f;
            float barW = slot * 0.46f;
            float base = h - dp(22);
            float top = dp(18);
            for (int i = 0; i < 7; i++) {
                float cx = slot * i + slot / 2f;
                float bh = Math.max(dp(5), (base - top) * vals[i] / (float) max * prog);
                android.graphics.RectF rf = new android.graphics.RectF(cx - barW / 2, base - bh, cx + barW / 2, base);
                pt.setStyle(Paint.Style.FILL);
                pt.setShader(new android.graphics.LinearGradient(0, base - bh, 0, base,
                    c(i == 6 ? "#7DD3FC" : "#3B82F6"), c(i == 6 ? "#2563EB" : "#1E3A8A"),
                    android.graphics.Shader.TileMode.CLAMP));
                cv.drawRoundRect(rf, dp(8), dp(8), pt);
                pt.setShader(null);
                pt.setColor(c(SUB));
                pt.setTextSize(dp(11));
                pt.setTextAlign(Paint.Align.CENTER);
                cv.drawText(labs[i], cx, h - dp(5), pt);
                if (vals[i] > 0) {
                    pt.setColor(c(TX));
                    cv.drawText(String.valueOf(vals[i]), cx, base - bh - dp(5), pt);
                }
            }
        }
    }

    class RingView extends View {
        int pct;
        String caption;
        float prog = 0f;
        Paint pt = new Paint(Paint.ANTI_ALIAS_FLAG);

        RingView(Context ctx, int p, String cap) {
            super(ctx);
            pct = p;
            caption = cap;
            android.animation.ValueAnimator va = android.animation.ValueAnimator.ofFloat(0f, 1f);
            va.setDuration(1000);
            va.setInterpolator(new DecelerateInterpolator());
            va.addUpdateListener(a -> {
                prog = (Float) a.getAnimatedValue();
                invalidate();
            });
            va.start();
        }

        @Override
        protected void onDraw(android.graphics.Canvas cv) {
            super.onDraw(cv);
            float w = getWidth(), h = getHeight();
            float s = Math.min(w, h);
            float sw = dp(12);
            android.graphics.RectF r = new android.graphics.RectF(w / 2 - s / 2 + sw, h / 2 - s / 2 + sw,
                w / 2 + s / 2 - sw, h / 2 + s / 2 - sw);
            pt.setStyle(Paint.Style.STROKE);
            pt.setStrokeWidth(sw);
            pt.setStrokeCap(Paint.Cap.ROUND);
            pt.setColor(0x33FFFFFF);
            cv.drawArc(r, 0, 360, false, pt);
            pt.setColor(Color.WHITE);
            cv.drawArc(r, -90, 360f * pct / 100f * prog, false, pt);
            pt.setStyle(Paint.Style.FILL);
            pt.setTextAlign(Paint.Align.CENTER);
            pt.setColor(Color.WHITE);
            pt.setTextSize(dp(28));
            pt.setTypeface(Typeface.DEFAULT_BOLD);
            cv.drawText(Math.round(pct * prog) + "%", w / 2, h / 2 + dp(6), pt);
            pt.setTextSize(dp(11));
            pt.setTypeface(Typeface.DEFAULT);
            pt.setColor(0xCCFFFFFF);
            cv.drawText(caption, w / 2, h / 2 + dp(24), pt);
        }
    }

'''
_u = _rep3("    // ---------------- PROGRESS ----------------\n",
           _quiz + "    // ---------------- PROGRESS ----------------\n", _u, "quiz methods")

open(_p3, "w").write(_u)

# ===== STEP 4 PATCH: premium buttons + focus time customiser =====
import re
_p4 = "app/src/main/java/com/recallo/app/MainActivity.java"
_v = open(_p4).read()

def _sub4(pat, new, s, label):
    s2, n = re.subn(pat, lambda m: new, s, count=1, flags=re.S)
    if n == 0:
        print("PATCH4 WARNING:", label)
    return s2

def _rep4(old, new, s, label):
    if old in s:
        return s.replace(old, new, 1)
    print("PATCH4 WARNING:", label)
    return s

_pill = r'''    Button pill(String t, String color) {
        Button b = new Button(this);
        b.setText(t);
        b.setAllCaps(false);
        b.setTextColor(Color.WHITE);
        b.setTextSize(16);
        b.setLetterSpacing(0.03f);
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setShadowLayer(dp(2), 0, dp(1), 0x55000000);
        int base = c(color);
        int topC = mixC(base, Color.WHITE, 0.20f);
        int botC = mixC(base, Color.BLACK, 0.32f);
        GradientDrawable g = new GradientDrawable(GradientDrawable.Orientation.TOP_BOTTOM,
            new int[]{topC, base, botC});
        g.setCornerRadius(dp(30));
        g.setStroke(dp(1), 0x40FFFFFF);
        GradientDrawable shine = new GradientDrawable(GradientDrawable.Orientation.TOP_BOTTOM,
            new int[]{0x44FFFFFF, 0x00FFFFFF});
        shine.setCornerRadius(dp(30));
        android.graphics.drawable.LayerDrawable ld =
            new android.graphics.drawable.LayerDrawable(new Drawable[]{g, shine});
        ld.setLayerInset(1, dp(3), dp(2), dp(3), dp(26));
        GradientDrawable mask = new GradientDrawable();
        mask.setColor(Color.WHITE);
        mask.setCornerRadius(dp(30));
        b.setBackground(new android.graphics.drawable.RippleDrawable(
            android.content.res.ColorStateList.valueOf(0x44FFFFFF), ld, mask));
        b.setStateListAnimator(null);
        b.setElevation(dp(10));
        b.setMinHeight(dp(58));
        b.setOutlineProvider(new ViewOutlineProvider() {
            @Override
            public void getOutline(View view, Outline o) {
                o.setRoundRect(0, 0, view.getWidth(), view.getHeight(), dp(30));
            }
        });
        if (Build.VERSION.SDK_INT >= 28) {
            b.setOutlineSpotShadowColor(base);
            b.setOutlineAmbientShadowColor(base);
        }
        pressFx(b);
        return b;
    }
'''
_v = _sub4(r"    Button pill\(String t, String color\) \{.*?\n    \}\n", _pill, _v, "pill")

_focus = r'''    void showFocus() {
        LinearLayout ll = page();
        ll.addView(text("Focus", 26, TX, true), lp(M, W, 0, 0, 0, dp(14)));
        LinearLayout big = new LinearLayout(this);
        big.setOrientation(LinearLayout.VERTICAL);
        big.setGravity(Gravity.CENTER);
        big.setPadding(dp(20), dp(34), dp(20), dp(34));
        big.setBackground(grad("#10B981", "#065F46", 30));
        big.setElevation(dp(10));
        big.addView(text(running ? "Stay with it" : "Session length", 12, "#BFD7FF", true));
        tvTimer = text(fmt(leftMs), 54, "#FFFFFF", true);
        big.addView(tvTimer, lp(W, W, 0, dp(4), 0, 0));
        ll.addView(big, lp(M, W, 0, 0, 0, dp(16)));

        if (!running) {
            LinearLayout steps = new LinearLayout(this);
            LinearLayout sh = stepBox("HOURS", totalMs / 3600000L, 3600000L);
            LinearLayout sm = stepBox("MINUTES", (totalMs / 60000L) % 60, 60000L);
            LinearLayout ss = stepBox("SECONDS", (totalMs / 1000L) % 60, 5000L);
            LinearLayout.LayoutParams a1 = lp(0, W, 0, 0, dp(5), 0);
            a1.weight = 1f;
            LinearLayout.LayoutParams a2 = lp(0, W, dp(5), 0, dp(5), 0);
            a2.weight = 1f;
            LinearLayout.LayoutParams a3 = lp(0, W, dp(5), 0, 0, 0);
            a3.weight = 1f;
            steps.addView(sh, a1);
            steps.addView(sm, a2);
            steps.addView(ss, a3);
            ll.addView(steps, lp(M, W, 0, 0, 0, dp(6)));
            ll.addView(text("Tap + or -. Long-press to jump 10 steps.", 12, MUTE, false), lp(M, W, 0, 0, 0, dp(12)));

            int[] pre = {5, 10, 15, 25, 45, 60, 90};
            HorizontalScrollView hs = new HorizontalScrollView(this);
            hs.setHorizontalScrollBarEnabled(false);
            LinearLayout pr = new LinearLayout(this);
            for (final int m : pre) {
                boolean on = totalMs == m * 60000L;
                TextView chip = text(m + " min", 14, on ? "#FFFFFF" : SUB, true);
                chip.setPadding(dp(16), dp(10), dp(16), dp(10));
                chip.setBackground(on ? grad("#10B981", "#065F46", 20) : rounded(c(CHIP), 20));
                chip.setOnClickListener(v -> focusSet(m * 60000L));
                pressFx(chip);
                pr.addView(chip, lp(W, W, 0, 0, dp(8), 0));
            }
            hs.addView(pr);
            ll.addView(hs, lp(M, W, 0, 0, 0, dp(16)));
        }

        Button go = pill(running ? "Pause" : "Start focus", running ? "#F43F5E" : "#10B981");
        go.setOnClickListener(v -> {
            if (running) {
                pauseTimer();
            } else {
                ensureNotif();
                startTimer();
            }
            showFocus();
        });
        ll.addView(go, lp(M, dp(58), 0, 0, 0, dp(12)));

        Button reset = pill("Reset", "#4B8B72");
        reset.setOnClickListener(v -> {
            pauseTimer();
            leftMs = totalMs;
            lastSlot = 0;
            showFocus();
        });
        ll.addView(reset, lp(M, dp(58), 0, 0, 0, dp(12)));

        Button test = pill("Test buzz + alert", "#2563EB");
        test.setOnClickListener(v -> {
            ensureNotif();
            buzz(this);
            notifyUser(this, 3, "Recallo test", "If you can see this, alerts work.");
        });
        ll.addView(test, lp(M, dp(58), 0, 0, 0, dp(14)));

        ll.addView(text("If you use your phone for 5 minutes during a session, Recallo nudges you back. You get 20 XP when a session ends.",
            13, SUB, false));
    }
'''
_v = _sub4(r"    void showFocus\(\) \{.*?\n    \}\n", _focus, _v, "showFocus")

_helpers = r'''    // ---------------- BUTTON + FOCUS HELPERS ----------------
    int mixC(int a, int b, float t) {
        return Color.rgb((int) (Color.red(a) + (Color.red(b) - Color.red(a)) * t),
            (int) (Color.green(a) + (Color.green(b) - Color.green(a)) * t),
            (int) (Color.blue(a) + (Color.blue(b) - Color.blue(a)) * t));
    }

    void pressFx(View target) {
        target.setOnTouchListener((vw, ev) -> {
            int a = ev.getAction();
            if (a == MotionEvent.ACTION_DOWN) {
                vw.animate().scaleX(0.94f).scaleY(0.94f).setDuration(90).start();
                vw.performHapticFeedback(android.view.HapticFeedbackConstants.KEYBOARD_TAP);
            } else if (a == MotionEvent.ACTION_UP || a == MotionEvent.ACTION_CANCEL) {
                vw.animate().scaleX(1f).scaleY(1f).setDuration(260)
                    .setInterpolator(new android.view.animation.OvershootInterpolator(3f)).start();
            }
            return false;
        });
    }

    void ensureNotif() {
        if (Build.VERSION.SDK_INT >= 33
            && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"}, 1);
        }
    }

    void focusSet(long ms) {
        if (ms < 5000L) ms = 5000L;
        if (ms > 12 * 3600000L) ms = 12 * 3600000L;
        totalMs = ms;
        leftMs = ms;
        lastSlot = 0;
        sp.edit().putLong("focusMs", ms).apply();
        showFocus();
    }

    LinearLayout stepBox(String label, long value, final long stepMs) {
        LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setGravity(Gravity.CENTER_HORIZONTAL);
        box.setPadding(dp(6), dp(14), dp(6), dp(12));
        box.setBackground(rounded(c(GLASS), 22));
        box.setElevation(dark ? 0 : dp(3));
        box.addView(text(label, 11, SUB, true));
        box.addView(text(String.format(Locale.US, "%02d", value), 30, TX, true), lp(W, W, 0, dp(2), 0, dp(8)));
        LinearLayout row = new LinearLayout(this);
        row.setGravity(Gravity.CENTER);
        row.addView(roundBtn("\u2212", -stepMs), lp(dp(40), dp(40), 0, 0, dp(8), 0));
        row.addView(roundBtn("+", stepMs), lp(dp(40), dp(40), 0, 0, 0, 0));
        box.addView(row);
        return box;
    }

    TextView roundBtn(String label, final long deltaMs) {
        TextView b = text(label, 22, "#FFFFFF", true);
        b.setGravity(Gravity.CENTER);
        b.setBackground(grad("#10B981", "#065F46", 20));
        b.setElevation(dp(4));
        b.setClickable(true);
        b.setOnClickListener(v -> focusSet(totalMs + deltaMs));
        b.setOnLongClickListener(v -> {
            focusSet(totalMs + deltaMs * 10);
            return true;
        });
        pressFx(b);
        return b;
    }

'''
_v = _rep4("    // ---------------- NAVIGATION ----------------\n",
           _helpers + "    // ---------------- NAVIGATION ----------------\n", _v, "helpers")

_v = _rep4('        sp = getSharedPreferences("recallo", MODE_PRIVATE);\n',
           '        sp = getSharedPreferences("recallo", MODE_PRIVATE);\n'
           '        totalMs = sp.getLong("focusMs", 25 * 60000L);\n'
           '        leftMs = totalMs;\n', _v, "load saved focus time")

_v = _rep4("            tv.setOnClickListener(v -> selectTab(k));\n",
           "            tv.setOnClickListener(v -> selectTab(k));\n            pressFx(tv);\n", _v, "tab press")

open(_p4, "w").write(_v)

