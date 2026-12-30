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
        versionCode 2
        versionName '2.0'
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }
}
""")

w("app/src/main/AndroidManifest.xml", """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <application
        android:label="Recallo"
        android:icon="@drawable/ic_logo"
        android:theme="@android:style/Theme.Material.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
""")

w("app/src/main/res/drawable/ic_logo.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp"
    android:viewportWidth="108" android:viewportHeight="108">
    <path android:fillColor="#7C3AED"
        android:pathData="M24,0 h60 a24,24 0 0 1 24,24 v60 a24,24 0 0 1 -24,24 h-60 a24,24 0 0 1 -24,-24 v-60 a24,24 0 0 1 24,-24 z" />
    <path android:fillColor="#FF4F9A"
        android:pathData="M108,40 L108,84 a24,24 0 0 1 -24,24 L40,108 Z" />
    <path android:fillColor="#FFFFFF"
        android:pathData="M36,22 h36 a8,8 0 0 1 8,8 v48 a8,8 0 0 1 -8,8 h-36 a8,8 0 0 1 -8,-8 v-48 a8,8 0 0 1 8,-8 z" />
    <path android:fillColor="#7C3AED"
        android:pathData="M58,30 L42,57 L52,57 L48,78 L66,49 L56,49 Z" />
</vector>
""")

w("app/src/main/java/com/recallo/app/MainActivity.java", r"""package com.recallo.app;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.SharedPreferences;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.os.Bundle;
import android.view.Gravity;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;
import org.json.JSONArray;
import org.json.JSONObject;
import java.util.ArrayList;
import java.util.List;

public class MainActivity extends Activity {

    static class Card {
        String q, a;
        boolean known;
        Card(String q, String a, boolean k) { this.q = q; this.a = a; this.known = k; }
    }

    List<Card> cards = new ArrayList<>();
    int idx = 0;
    boolean showAnswer = false;
    SharedPreferences sp;
    TextView tvLabel, tvText, tvHint, tvStreak, tvProgress;
    LinearLayout cardBox;

    int dp(int v) { return (int) (v * getResources().getDisplayMetrics().density); }
    int c(String s) { return Color.parseColor(s); }

    GradientDrawable rounded(int color, int r) {
        GradientDrawable g = new GradientDrawable();
        g.setColor(color);
        g.setCornerRadius(dp(r));
        return g;
    }

    void load() {
        try {
            JSONArray arr = new JSONArray(sp.getString("cards", "[]"));
            for (int i = 0; i < arr.length(); i++) {
                JSONObject o = arr.getJSONObject(i);
                cards.add(new Card(o.getString("q"), o.getString("a"), o.optBoolean("k", false)));
            }
        } catch (Exception e) { }
        if (cards.isEmpty()) {
            cards.add(new Card("Capital of Japan?", "Tokyo", false));
            cards.add(new Card("What is 12 x 12?", "144", false));
            cards.add(new Card("Powerhouse of the cell?", "Mitochondria", false));
            cards.add(new Card("Chemical symbol for gold?", "Au", false));
            cards.add(new Card("Who wrote Romeo and Juliet?", "William Shakespeare", false));
            save();
        }
    }

    void save() {
        try {
            JSONArray arr = new JSONArray();
            for (Card cd : cards) {
                JSONObject o = new JSONObject();
                o.put("q", cd.q);
                o.put("a", cd.a);
                o.put("k", cd.known);
                arr.put(o);
            }
            sp.edit().putString("cards", arr.toString()).apply();
        } catch (Exception e) { }
    }

    void refresh() {
        if (cards.isEmpty()) {
            tvLabel.setText("EMPTY");
            tvText.setText("No cards yet. Tap + Add card to start!");
            tvHint.setText("");
        } else {
            if (idx >= cards.size()) idx = 0;
            Card cd = cards.get(idx);
            tvLabel.setText(showAnswer ? "ANSWER" : "QUESTION");
            tvText.setText(showAnswer ? cd.a : cd.q);
            tvHint.setText("tap the card to flip");
        }
        int known = 0;
        for (Card cd : cards) if (cd.known) known++;
        tvProgress.setText("\u2705  " + known + "/" + cards.size() + " mastered");
        tvStreak.setText("\uD83D\uDD25  " + sp.getInt("streak", 0) + " day streak");
    }

    void flip() {
        if (cards.isEmpty()) return;
        cardBox.animate().rotationY(90f).setDuration(140).withEndAction(() -> {
            showAnswer = !showAnswer;
            refresh();
            cardBox.setRotationY(-90f);
            cardBox.animate().rotationY(0f).setDuration(140).start();
        }).start();
    }

    void bumpStreak() {
        long day = System.currentTimeMillis() / 86400000L;
        long last = sp.getLong("last", -5);
        int s = sp.getInt("streak", 0);
        if (day != last) {
            s = (day == last + 1) ? s + 1 : 1;
            sp.edit().putInt("streak", s).putLong("last", day).apply();
        }
    }

    void answer(boolean got) {
        if (cards.isEmpty()) return;
        cards.get(idx).known = got;
        if (got) bumpStreak();
        save();
        int n = cards.size();
        for (int i = 0; i < n; i++) {
            idx = (idx + 1) % n;
            if (!cards.get(idx).known) break;
        }
        showAnswer = false;
        cardBox.setAlpha(0f);
        refresh();
        cardBox.animate().alpha(1f).setDuration(220).start();
    }

    void addDialog() {
        LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setPadding(dp(24), dp(8), dp(24), 0);
        final EditText q = new EditText(this);
        q.setHint("Question");
        final EditText a = new EditText(this);
        a.setHint("Answer");
        box.addView(q);
        box.addView(a);
        new AlertDialog.Builder(this)
            .setTitle("New card")
            .setView(box)
            .setPositiveButton("Add", (d, which) -> {
                String qs = q.getText().toString().trim();
                String as = a.getText().toString().trim();
                if (qs.isEmpty() || as.isEmpty()) {
                    Toast.makeText(this, "Fill both fields", Toast.LENGTH_SHORT).show();
                    return;
                }
                cards.add(new Card(qs, as, false));
                idx = cards.size() - 1;
                showAnswer = false;
                save();
                refresh();
            })
            .setNegativeButton("Cancel", null)
            .show();
    }

    void deleteDialog() {
        if (cards.isEmpty()) return;
        new AlertDialog.Builder(this)
            .setTitle("Delete this card?")
            .setPositiveButton("Delete", (d, which) -> {
                cards.remove(idx);
                if (idx >= cards.size()) idx = 0;
                showAnswer = false;
                save();
                refresh();
            })
            .setNegativeButton("Cancel", null)
            .show();
    }

    Button pill(String t, String color) {
        Button b = new Button(this);
        b.setText(t);
        b.setAllCaps(false);
        b.setTextColor(Color.WHITE);
        b.setTextSize(17);
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setBackground(rounded(c(color), 30));
        b.setStateListAnimator(null);
        return b;
    }

    TextView text(String t, int sp, String color, boolean bold) {
        TextView tv = new TextView(this);
        tv.setText(t);
        tv.setTextSize(sp);
        tv.setTextColor(c(color));
        if (bold) tv.setTypeface(Typeface.DEFAULT_BOLD);
        return tv;
    }

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        sp = getSharedPreferences("recallo", MODE_PRIVATE);
        load();
        getWindow().setStatusBarColor(c("#0F0C29"));
        getWindow().setNavigationBarColor(c("#24243E"));

        ScrollView sv = new ScrollView(this);
        sv.setFillViewport(true);
        sv.setBackground(new GradientDrawable(GradientDrawable.Orientation.TL_BR,
            new int[]{c("#0F0C29"), c("#302B63"), c("#24243E")}));

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(dp(20), dp(28), dp(20), dp(24));
        sv.addView(root);

        TextView title = text("Recallo \u26A1", 34, "#FFFFFF", true);
        TextView tag = text("Study smarter, not longer.", 14, "#B8B5D9", false);
        root.addView(title);
        root.addView(tag);

        LinearLayout stats = new LinearLayout(this);
        stats.setOrientation(LinearLayout.HORIZONTAL);
        LinearLayout.LayoutParams sp1 = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
        sp1.setMargins(0, 0, dp(8), 0);
        LinearLayout.LayoutParams sp2 = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
        sp2.setMargins(dp(8), 0, 0, 0);
        tvStreak = text("", 14, "#FFFFFF", true);
        tvProgress = text("", 14, "#FFFFFF", true);
        for (TextView tv : new TextView[]{tvStreak, tvProgress}) {
            tv.setGravity(Gravity.CENTER);
            tv.setPadding(dp(10), dp(12), dp(10), dp(12));
            tv.setBackground(rounded(c("#26FFFFFF"), 18));
        }
        stats.addView(tvStreak, sp1);
        stats.addView(tvProgress, sp2);
        LinearLayout.LayoutParams statsLp = new LinearLayout.LayoutParams(
            LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        statsLp.setMargins(0, dp(20), 0, dp(20));
        root.addView(stats, statsLp);

        cardBox = new LinearLayout(this);
        cardBox.setOrientation(LinearLayout.VERTICAL);
        cardBox.setGravity(Gravity.CENTER);
        cardBox.setPadding(dp(26), dp(30), dp(26), dp(30));
        cardBox.setMinimumHeight(dp(300));
        cardBox.setElevation(dp(12));
        cardBox.setCameraDistance(12000f * getResources().getDisplayMetrics().density);
        cardBox.setBackground(new GradientDrawable(GradientDrawable.Orientation.TL_BR,
            new int[]{c("#FF4F9A"), c("#7C3AED")}) {{ setCornerRadius(dp(30)); }});
        tvLabel = text("", 12, "#D9FFFFFF", true);
        tvLabel.setLetterSpacing(0.25f);
        tvText = text("", 26, "#FFFFFF", true);
        tvText.setGravity(Gravity.CENTER);
        tvHint = text("", 12, "#A6FFFFFF", false);
        LinearLayout.LayoutParams tl = new LinearLayout.LayoutParams(
            LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        tl.setMargins(0, dp(24), 0, dp(24));
        cardBox.addView(tvLabel);
        cardBox.addView(tvText, tl);
        cardBox.addView(tvHint);
        cardBox.setOnClickListener(v -> flip());
        LinearLayout.LayoutParams cl = new LinearLayout.LayoutParams(
            LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        cl.setMargins(0, 0, 0, dp(20));
        root.addView(cardBox, cl);

        LinearLayout row = new LinearLayout(this);
        row.setOrientation(LinearLayout.HORIZONTAL);
        Button again = pill("Again", "#FF5C7A");
        Button got = pill("Got it \u2713", "#14B8A6");
        LinearLayout.LayoutParams b1 = new LinearLayout.LayoutParams(0, dp(58), 1f);
        b1.setMargins(0, 0, dp(8), 0);
        LinearLayout.LayoutParams b2 = new LinearLayout.LayoutParams(0, dp(58), 1f);
        b2.setMargins(dp(8), 0, 0, 0);
        row.addView(again, b1);
        row.addView(got, b2);
        again.setOnClickListener(v -> answer(false));
        got.setOnClickListener(v -> answer(true));
        root.addView(row);

        Button add = pill("+ Add card", "#7C3AED");
        add.setOnClickListener(v -> addDialog());
        LinearLayout.LayoutParams al = new LinearLayout.LayoutParams(
            LinearLayout.LayoutParams.MATCH_PARENT, dp(58));
        al.setMargins(0, dp(16), 0, 0);
        root.addView(add, al);

        TextView del = text("Delete this card", 13, "#8E8BB5", false);
        del.setGravity(Gravity.CENTER);
        del.setPadding(0, dp(18), 0, dp(8));
        del.setOnClickListener(v -> deleteDialog());
        root.addView(del);

        setContentView(sv);
        refresh();
    }
}
""")