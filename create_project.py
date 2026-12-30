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
        versionCode 3
        versionName '3.0'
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

w("app/src/main/res/drawable/ic_logo.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp"
    android:viewportWidth="108" android:viewportHeight="108">
    <group>
        <clip-path android:pathData="M28,0 h52 a28,28 0 0 1 28,28 v52 a28,28 0 0 1 -28,28 h-52 a28,28 0 0 1 -28,-28 v-52 a28,28 0 0 1 28,-28 z" />
        <path android:fillColor="#14102E" android:pathData="M0,0 h108 v108 h-108 z" />
        <path android:fillColor="#FF3CAC" android:pathData="M-22,24 a46,46 0 1 0 92,0 a46,46 0 1 0 -92,0" />
        <path android:fillColor="#2BD2FF" android:pathData="M44,92 a44,44 0 1 0 88,0 a44,44 0 1 0 -88,0" />
        <path android:fillColor="#FFFFFF" android:pathData="M54,18 C56,40 62,46 86,54 C62,62 56,68 54,92 C52,68 46,62 22,54 C46,46 52,40 54,18 Z" />
        <path android:fillColor="#FFFFFF" android:pathData="M86,14 C87,20 89,22 95,23 C89,24 87,26 86,32 C85,26 83,24 77,23 C83,22 85,20 86,14 Z" />
    </group>
</vector>
""")

w("app/src/main/java/com/recallo/app/MainActivity.java", r"""package com.recallo.app;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.SharedPreferences;
import android.graphics.Color;
import android.graphics.Paint;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.os.Bundle;
import android.os.CountDownTimer;
import android.text.InputType;
import android.text.TextUtils;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;
import org.json.JSONArray;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Locale;
import java.util.Random;

public class MainActivity extends Activity {

    static final int M = LinearLayout.LayoutParams.MATCH_PARENT;
    static final int W = LinearLayout.LayoutParams.WRAP_CONTENT;

    SharedPreferences sp;
    List<String[]> cards, notes, tasks;
    ScrollView content;
    TextView[] tabs = new TextView[5];
    TextView tvStreak, tvTimer;
    int tab = 0, idx = 0, animMode = 0;
    boolean showAns = false;
    Random rnd = new Random();
    int qIdx = -1, quizScore = 0, quizTotal = 0;
    String picked = null;
    boolean answered = false;
    List<String> opts = new ArrayList<>();
    CountDownTimer timer;
    long totalMs = 25 * 60000L, leftMs = 25 * 60000L;
    boolean running = false;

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
        return ll;
    }

    // ---------------- CARDS ----------------
    void showCards() {
        LinearLayout ll = page();
        int known = 0;
        for (String[] s : cards) if (s[2].equals("1")) known++;
        ll.addView(text("\u2705  " + known + "/" + cards.size() + " mastered   \u2022   tap the card to flip",
            13, "#B8B5D9", false), lp(M, W, 0, 0, 0, dp(12)));

        final LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setGravity(Gravity.CENTER);
        box.setPadding(dp(26), dp(30), dp(26), dp(30));
        box.setMinimumHeight(dp(300));
        box.setElevation(dp(12));
        box.setCameraDistance(12000f * getResources().getDisplayMetrics().density);
        box.setBackground(grad("#FF4F9A", "#7C3AED", 30));
        TextView label = text("", 12, "#D9FFFFFF", true);
        label.setLetterSpacing(0.25f);
        TextView body = text("", 26, "#FFFFFF", true);
        body.setGravity(Gravity.CENTER);
        if (cards.isEmpty()) {
            label.setText("EMPTY");
            body.setText("No cards yet. Tap + Add card!");
        } else {
            if (idx >= cards.size()) idx = 0;
            String[] cd = cards.get(idx);
            label.setText(showAns ? "ANSWER" : "QUESTION");
            body.setText(showAns ? cd[1] : cd[0]);
        }
        box.addView(label);
        box.addView(body, lp(M, W, 0, dp(24), 0, dp(8)));
        box.setOnClickListener(v -> {
            if (cards.isEmpty()) return;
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

        TextView del = text("Delete this card", 13, "#8E8BB5", false);
        del.setGravity(Gravity.CENTER);
        del.setPadding(0, dp(16), 0, dp(8));
        del.setOnClickListener(v -> {
            if (cards.isEmpty()) return;
            new AlertDialog.Builder(this).setTitle("Delete this card?")
                .setPositiveButton("Delete", (d, x) -> {
                    cards.remove(idx);
                    if (idx >= cards.size()) idx = 0;
                    showAns = false;
                    qIdx = -1;
                    write("c3", cards);
                    showCards();
                }).setNegativeButton("Cancel", null).show();
        });
        ll.addView(del, lp(M, W, 0, 0, 0, 0));
    }

    void answerCard(boolean got) {
        if (cards.isEmpty()) return;
        cards.get(idx)[2] = got ? "1" : "0";
        if (got) bump();
        write("c3", cards);
        int n = cards.size();
        for (int i = 0; i < n; i++) {
            idx = (idx + 1) % n;
            if (cards.get(idx)[2].equals("0")) break;
        }
        showAns = false;
        animMode = 2;
        showCards();
    }

    void cardDialog() {
        final EditText q = field("Question");
        final EditText a = field("Answer");
        new AlertDialog.Builder(this).setTitle("New card").setView(dialogBox(q, a))
            .setPositiveButton("Add", (d, x) -> {
                String qs = q.getText().toString().trim();
                String as = a.getText().toString().trim();
                if (qs.isEmpty() || as.isEmpty()) {
                    Toast.makeText(this, "Fill both fields", Toast.LENGTH_SHORT).show();
                    return;
                }
                cards.add(new String[]{qs, as, "0"});
                idx = cards.size() - 1;
                showAns = false;
                qIdx = -1;
                write("c3", cards);
                showCards();
            }).setNegativeButton("Cancel", null).show();
    }

    // ---------------- QUIZ ----------------
    void newQuiz() {
        qIdx = rnd.nextInt(cards.size());
        String right = cards.get(qIdx)[1];
        List<String> pool = new ArrayList<>();
        for (int i = 0; i < cards.size(); i++) {
            String a = cards.get(i)[1];
            if (i != qIdx && !a.equals(right) && !pool.contains(a)) pool.add(a);
        }
        Collections.shuffle(pool);
        opts = new ArrayList<>();
        opts.add(right);
        for (int i = 0; i < pool.size() && i < 3; i++) opts.add(pool.get(i));
        Collections.shuffle(opts);
        answered = false;
        picked = null;
    }

    void showQuiz() {
        LinearLayout ll = page();
        if (cards.size() < 3) {
            ll.addView(text("Add at least 3 flashcards to unlock Quiz mode.", 18, "#FFFFFF", true));
            return;
        }
        if (qIdx < 0 || qIdx >= cards.size() || opts.isEmpty()) newQuiz();
        final String right = cards.get(qIdx)[1];

        ll.addView(text("\uD83C\uDFAF  Score " + quizScore + "/" + quizTotal, 14, "#B8B5D9", true),
            lp(M, W, 0, 0, 0, dp(12)));
        TextView qv = text(cards.get(qIdx)[0], 24, "#FFFFFF", true);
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
                showQuiz();
            });
            ll.addView(next, lp(M, W, 0, dp(8), 0, 0));
        }
    }

    // ---------------- NOTES ----------------
    void showNotes() {
        LinearLayout ll = page();
        ll.addView(text("My notes", 22, "#FFFFFF", true), lp(M, W, 0, 0, 0, dp(12)));
        if (notes.isEmpty()) {
            ll.addView(text("No notes yet. Write your first one!", 15, "#B8B5D9", false));
        }
        for (int i = 0; i < notes.size(); i++) {
            final int pos = i;
            LinearLayout item = new LinearLayout(this);
            item.setOrientation(LinearLayout.VERTICAL);
            item.setPadding(dp(18), dp(16), dp(18), dp(16));
            item.setBackground(rounded(c("#1FFFFFFF"), 22));
            TextView t = text(notes.get(i)[0], 18, "#FFFFFF", true);
            TextView p = text(notes.get(i)[1], 14, "#B8B5D9", false);
            p.setMaxLines(2);
            p.setEllipsize(TextUtils.TruncateAt.END);
            item.addView(t);
            item.addView(p, lp(M, W, 0, dp(4), 0, 0));
            item.setOnClickListener(v -> noteDialog(pos));
            ll.addView(item, lp(M, W, 0, 0, 0, dp(10)));
        }
        Button add = pill("+ New note", "#7C3AED");
        add.setOnClickListener(v -> noteDialog(-1));
        ll.addView(add, lp(M, dp(58), 0, dp(10), 0, 0));
    }

    void noteDialog(final int i) {
        final EditText t = field("Title");
        final EditText b = field("Write your note...");
        b.setMinLines(6);
        b.setGravity(Gravity.TOP);
        b.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_FLAG_MULTI_LINE
            | InputType.TYPE_TEXT_FLAG_CAP_SENTENCES);
        if (i >= 0) {
            t.setText(notes.get(i)[0]);
            b.setText(notes.get(i)[1]);
        }
        AlertDialog.Builder bd = new AlertDialog.Builder(this)
            .setTitle(i >= 0 ? "Edit note" : "New note")
            .setView(dialogBox(t, b))
            .setPositiveButton("Save", (d, x) -> {
                String ts = t.getText().toString().trim();
                String bs = b.getText().toString().trim();
                if (ts.isEmpty() && bs.isEmpty()) return;
                if (ts.isEmpty()) ts = "Untitled";
                if (i >= 0) notes.set(i, new String[]{ts, bs});
                else notes.add(0, new String[]{ts, bs});
                write("n3", notes);
                showNotes();
            })
            .setNegativeButton("Cancel", null);
        if (i >= 0) {
            bd.setNeutralButton("Delete", (d, x) -> {
                notes.remove(i);
                write("n3", notes);
                showNotes();
            });
        }
        bd.show();
    }

    // ---------------- FOCUS ----------------
    String fmt(long ms) {
        long s = ms / 1000;
        return String.format(Locale.US, "%02d:%02d", s / 60, s % 60);
    }

    void startTimer() {
        if (running) return;
        running = true;
        timer = new CountDownTimer(leftMs, 500) {
            @Override public void onTick(long ms) {
                leftMs = ms;
                if (tvTimer != null) tvTimer.setText(fmt(ms));
            }
            @Override public void onFinish() {
                running = false;
                leftMs = totalMs;
                sp.edit().putInt("sessions", sp.getInt("sessions", 0) + 1).apply();
                bump();
                Toast.makeText(MainActivity.this, "Focus session done! \uD83C\uDF89", Toast.LENGTH_LONG).show();
                if (tab == 3) showFocus();
            }
        }.start();
    }

    void pauseTimer() {
        if (timer != null) timer.cancel();
        running = false;
    }

    void showFocus() {
        LinearLayout ll = page();
        ll.setGravity(Gravity.CENTER_HORIZONTAL);
        ll.addView(text("Deep focus", 22, "#FFFFFF", true));
        ll.addView(text("Phone down. Brain on. Repeat.", 14, "#B8B5D9", false), lp(W, W, 0, 0, 0, dp(20)));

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
        for (int k = 0; k < 3; k++) {
            final int m = mins[k];
            boolean on = totalMs == m * 60000L;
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
        ll.addView(presets, lp(M, W, 0, 0, 0, dp(16)));

        Button start = pill(running ? "Pause" : "Start focus", running ? "#FF5C7A" : "#14B8A6");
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

        ll.addView(text("Sessions completed: " + sp.getInt("sessions", 0), 14, "#B8B5D9", true));
    }    // ---------------- TASKS ----------------
    void showTasks() {
        LinearLayout ll = page();
        int left = 0;
        for (String[] s : tasks) if (s[1].equals("0")) left++;
        ll.addView(text("Study plan", 22, "#FFFFFF", true));
        ll.addView(text(left + " left   \u2022   tap to tick, press and hold to delete", 13, "#B8B5D9", false),
            lp(M, W, 0, 0, 0, dp(12)));
        if (tasks.isEmpty()) ll.addView(text("Nothing planned. Add a task!", 15, "#B8B5D9", false));
        for (int i = 0; i < tasks.size(); i++) {
            final int pos = i;
            boolean done = tasks.get(i)[1].equals("1");
            TextView tv = text((done ? "\u2611   " : "\u2610   ") + tasks.get(i)[0], 17,
                done ? "#8E8BB5" : "#FFFFFF", true);
            if (done) tv.setPaintFlags(tv.getPaintFlags() | Paint.STRIKE_THRU_TEXT_FLAG);
            tv.setPadding(dp(18), dp(16), dp(18), dp(16));
            tv.setBackground(rounded(c("#1FFFFFFF"), 20));
            tv.setOnClickListener(v -> {
                tasks.get(pos)[1] = tasks.get(pos)[1].equals("1") ? "0" : "1";
                if (tasks.get(pos)[1].equals("1")) bump();
                write("t3", tasks);
                showTasks();
            });
            tv.setOnLongClickListener(v -> {
                tasks.remove(pos);
                write("t3", tasks);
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
                    write("t3", tasks);
                    showTasks();
                }).setNegativeButton("Cancel", null).show();
        });
        ll.addView(add, lp(M, dp(58), 0, dp(10), 0, 0));
    }

    // ---------------- APP ----------------
    void selectTab(int t) {
        tab = t;
        tvTimer = null;
        for (int i = 0; i < 5; i++) {
            boolean on = i == t;
            tabs[i].setTextColor(c(on ? "#FF8FC0" : "#9A97C7"));
            tabs[i].setBackground(on ? rounded(c("#33FF4F9A"), 18) : null);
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
        sp = getSharedPreferences("recallo", MODE_PRIVATE);
        if (!sp.getBoolean("seeded3", false)) {
            List<String[]> c0 = new ArrayList<>();
            c0.add(new String[]{"Capital of Japan?", "Tokyo", "0"});
            c0.add(new String[]{"What is 12 x 12?", "144", "0"});
            c0.add(new String[]{"Powerhouse of the cell?", "Mitochondria", "0"});
            c0.add(new String[]{"Chemical symbol for gold?", "Au", "0"});
            c0.add(new String[]{"Who wrote Romeo and Juliet?", "William Shakespeare", "0"});
            write("c3", c0);
            List<String[]> n0 = new ArrayList<>();
            n0.add(new String[]{"Welcome to Recallo", "Write notes here. They save automatically on your phone. Tap a note to edit it."});
            write("n3", n0);
            List<String[]> t0 = new ArrayList<>();
            t0.add(new String[]{"Review 10 flashcards", "0"});
            t0.add(new String[]{"Do one 25 min focus session", "0"});
            write("t3", t0);
            sp.edit().putBoolean("seeded3", true).apply();
        }
        cards = read("c3");
        notes = read("n3");
        tasks = read("t3");

        getWindow().setStatusBarColor(c("#0F0C29"));
        getWindow().setNavigationBarColor(c("#24243E"));

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackground(new GradientDrawable(GradientDrawable.Orientation.TL_BR,
            new int[]{c("#0F0C29"), c("#302B63"), c("#24243E")}));

        LinearLayout header = new LinearLayout(this);
        header.setGravity(Gravity.CENTER_VERTICAL);
        header.setPadding(dp(20), dp(22), dp(20), dp(10));
        LinearLayout titles = new LinearLayout(this);
        titles.setOrientation(LinearLayout.VERTICAL);
        titles.addView(text("Recallo \u2728", 30, "#FFFFFF", true));
        titles.addView(text("Study smarter, not longer.", 13, "#B8B5D9", false));
        LinearLayout.LayoutParams tp = new LinearLayout.LayoutParams(0, W, 1f);
        header.addView(titles, tp);
        tvStreak = text("", 16, "#FFFFFF", true);
        tvStreak.setPadding(dp(14), dp(8), dp(14), dp(8));
        tvStreak.setBackground(rounded(c("#26FFFFFF"), 18));
        header.addView(tvStreak);
        root.addView(header, lp(M, W, 0, 0, 0, 0));

        content = new ScrollView(this);
        root.addView(content, new LinearLayout.LayoutParams(M, 0, 1f));

        LinearLayout nav = new LinearLayout(this);
        nav.setPadding(dp(6), dp(6), dp(6), dp(6));
        nav.setBackground(rounded(c("#1F1B4D"), 26));
        nav.setElevation(dp(10));
        String[] names = {"\uD83D\uDCDA\nCards", "\uD83C\uDFAF\nQuiz", "\uD83D\uDCDD\nNotes",
            "\u23F1\nFocus", "\u2705\nTasks"};
        for (int i = 0; i < 5; i++) {
            final int pos = i;
            TextView tv = text(names[i], 12, "#9A97C7", true);
            tv.setGravity(Gravity.CENTER);
            tv.setPadding(0, dp(8), 0, dp(8));
            tv.setOnClickListener(v -> selectTab(pos));
            tabs[i] = tv;
            nav.addView(tv, new LinearLayout.LayoutParams(0, W, 1f));
        }
        root.addView(nav, lp(M, W, dp(12), dp(4), dp(12), dp(12)));

        setContentView(root);
        refreshStreak();
        selectTab(0);
    }

    @Override
    protected void onDestroy() {
        super.onDestroy();
        if (timer != null) timer.cancel();
    }
}
""")