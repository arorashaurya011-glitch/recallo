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
        versionCode 6
        versionName '6.0'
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
        android:theme="@style/AppTheme">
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
import android.widget.HorizontalScrollView;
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
    static final String[] CLASSES = {"Class 6-8", "Class 9-10", "Class 11-12 Science",
        "Class 11-12 Commerce", "College"};

    SharedPreferences sp;
    List<String[]> cards, notes, tasks, subs;
    String cls, sub = "", name = null;
    ScrollView content;
    TextView[] tabs = new TextView[5];
    TextView tvStreak, tvTimer, tvClass, tvHello;
    int tab = 0, idx = 0, animMode = 0;
    boolean showAns = false;
    Random rnd = new Random();
    int quizScore = 0, quizTotal = 0;
    String[] qCard = null;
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

    void addCard(String s, String q, String a) {
        cards.add(new String[]{s, q, a, "0"});
    }

    void seedFor(String cl) {
        if (sp.getBoolean("seed_" + cl, false)) return;
        if (cl.equals("Class 6-8")) {
            addCard("Maths", "What is the value of pi (approx)?", "3.14");
            addCard("Science", "Which gas do plants absorb?", "Carbon dioxide");
            addCard("English", "Synonym of 'big'?", "Large");
            addCard("Social Science", "First Prime Minister of India?", "Jawaharlal Nehru");
            addCard("Hindi", "Hindi word for 'sun'?", "Suraj");
        } else if (cl.equals("Class 9-10")) {
            addCard("Maths", "Area of a circle?", "pi x r squared");
            addCard("Science", "SI unit of force?", "Newton");
            addCard("Social Science", "Year India became independent?", "1947");
            addCard("English", "Past tense of 'go'?", "Went");
            addCard("Hindi", "Hindi word for 'water'?", "Jal / Paani");
        } else if (cl.equals("Class 11-12 Science")) {
            addCard("Physics", "SI unit of power?", "Watt");
            addCard("Chemistry", "Atomic number of Carbon?", "6");
            addCard("Maths", "Derivative of sin x?", "cos x");
            addCard("Biology", "Powerhouse of the cell?", "Mitochondria");
            addCard("English", "Who wrote Hamlet?", "William Shakespeare");
        } else if (cl.equals("Class 11-12 Commerce")) {
            addCard("Accountancy", "Accounting equation?", "Assets = Liabilities + Equity");
            addCard("Business Studies", "SWOT stands for?", "Strengths, Weaknesses, Opportunities, Threats");
            addCard("Economics", "What is GDP?", "Total value of goods and services produced in a country");
            addCard("Maths", "15% of 200?", "30");
            addCard("English", "Who wrote Hamlet?", "William Shakespeare");
        } else {
            addCard("Maths", "Integral of 1/x?", "ln|x| + C");
            addCard("Programming", "CPU stands for?", "Central Processing Unit");
            addCard("Economics", "Law of demand?", "Price goes up, quantity demanded goes down");
            addCard("English", "What is a thesis statement?", "The main argument of an essay");
            addCard("General", "GPA stands for?", "Grade Point Average");
        }
        notes.add(new String[]{defaultSubs(cl)[0], "Welcome to Recallo",
            "Write notes here. They save on your phone. Tap a note to edit it."});
        if (tasks.isEmpty()) {
            tasks.add(new String[]{"Review 10 flashcards", "0"});
            tasks.add(new String[]{"Do one focus session", "0"});
            write("t4", tasks);
        }
        write("c4", cards);
        write("n4", notes);
        sp.edit().putBoolean("seed_" + cl, true).apply();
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
            TextView chip = text(s[0], 14, on ? "#FFFFFF" : "#B8B5D9", true);
            chip.setPadding(dp(16), dp(9), dp(16), dp(9));
            chip.setBackground(on ? grad("#FF4F9A", "#7C3AED", 20) : rounded(c("#1FFFFFFF"), 20));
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
        TextView plus = text("+ Subject", 14, "#FF8FC0", true);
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
        int h = java.util.Calendar.getInstance().get(java.util.Calendar.HOUR_OF_DAY);
        String g = h < 12 ? "Good morning" : (h < 17 ? "Good afternoon" : (h < 21 ? "Good evening" : "Good night"));
        return g + (name == null ? "" : ", " + name) + " \uD83D\uDC4B";
    }

    void showNamePage() {
        LinearLayout ll = page();
        ll.addView(text("Welcome to Recallo \u2728", 26, "#FFFFFF", true));
        ll.addView(text("First, what's your first name?", 15, "#B8B5D9", false), lp(M, W, 0, dp(4), 0, dp(20)));
        final EditText e = field("Your first name");
        e.setTextColor(Color.WHITE);
        e.setHintTextColor(c("#8E8BB5"));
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
        LinearLayout ll = page();
        ll.addView(text("Settings \u2699", 24, "#FFFFFF", true), lp(M, W, 0, 0, 0, dp(16)));
        ll.addView(text("Name", 13, "#B8B5D9", true));
        ll.addView(text(name == null ? "-" : name, 20, "#FFFFFF", true), lp(M, W, 0, 0, 0, dp(8)));
        Button en = pill("Change name", "#3A3380");
        en.setOnClickListener(v -> showNamePage());
        ll.addView(en, lp(M, dp(58), 0, 0, 0, dp(20)));
        ll.addView(text("Class", 13, "#B8B5D9", true));
        ll.addView(text(cls == null ? "-" : cls, 20, "#FFFFFF", true), lp(M, W, 0, 0, 0, dp(8)));
        Button ec = pill("Change class", "#7C3AED");
        ec.setOnClickListener(v -> showClassPicker());
        ll.addView(ec, lp(M, dp(58), 0, 0, 0, dp(20)));
        Button back = pill("Back to study", "#FF4F9A");
        back.setOnClickListener(v -> selectTab(tab));
        ll.addView(back, lp(M, dp(58), 0, 0, 0, 0));
    }

    void showClassPicker() {
        LinearLayout ll = page();
        ll.addView(text("Which class are you in?", 26, "#FFFFFF", true));
        ll.addView(text("We'll set up your subjects.", 15, "#B8B5D9", false),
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
            13, "#B8B5D9", false), lp(M, W, 0, 0, 0, dp(12)));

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

        TextView del = text("Delete this card", 13, "#8E8BB5", false);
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
    void newQuiz() {
        List<String[]> l = subjCards();
        qCard = l.get(rnd.nextInt(l.size()));
        String right = qCard[2];
        List<String> pool = new ArrayList<>();
        for (String[] cd : cards) {
            String a = cd[2];
            if (!a.equals(right) && !pool.contains(a)) pool.add(a);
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
        ll.addView(subjectBar(() -> {
            qCard = null;
            showQuiz();
        }), lp(M, W, 0, 0, 0, dp(12)));
        if (subjCards().isEmpty() || cards.size() < 3) {
            ll.addView(text("Add cards for " + sub + " first. You need at least 3 cards in total for quiz mode.",
                16, "#FFFFFF", true));
            return;
        }
        if (qCard == null || !cards.contains(qCard) || !qCard[0].equals(sub) || opts.isEmpty()) newQuiz();
        final String right = qCard[2];

        ll.addView(text("\uD83C\uDFAF  Score " + quizScore + "/" + quizTotal, 14, "#B8B5D9", true),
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
                showQuiz();
            });
            ll.addView(next, lp(M, W, 0, dp(8), 0, 0));
        }
    }

    // ---------------- NOTES ----------------
    void showNotes() {
        LinearLayout ll = page();
        ll.addView(subjectBar(() -> showNotes()), lp(M, W, 0, 0, 0, dp(14)));
        ll.addView(text("Notes \u2022 " + sub, 22, "#FFFFFF", true), lp(M, W, 0, 0, 0, dp(12)));
        int shown = 0;
        for (final String[] n : notes) {
            if (!n[0].equals(sub)) continue;
            shown++;
            LinearLayout item = new LinearLayout(this);
            item.setOrientation(LinearLayout.VERTICAL);
            item.setPadding(dp(18), dp(16), dp(18), dp(16));
            item.setBackground(rounded(c("#1FFFFFFF"), 22));
            TextView t = text(n[1], 18, "#FFFFFF", true);
            TextView p = text(n[2], 14, "#B8B5D9", false);
            p.setMaxLines(2);
            p.setEllipsize(TextUtils.TruncateAt.END);
            item.addView(t);
            item.addView(p, lp(M, W, 0, dp(4), 0, 0));
            item.setOnClickListener(v -> noteDialog(n));
            ll.addView(item, lp(M, W, 0, 0, 0, dp(10)));
        }
        if (shown == 0) {
            ll.addView(text("No notes in " + sub + " yet. Write your first one!", 15, "#B8B5D9", false),
                lp(M, W, 0, 0, 0, dp(10)));
        }
        Button add = pill("+ New note", "#7C3AED");
        add.setOnClickListener(v -> noteDialog(null));
        ll.addView(add, lp(M, dp(58), 0, dp(10), 0, 0));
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
    }    // ---------------- FOCUS ----------------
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
    }

    // ---------------- TASKS ----------------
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
        tvHello = text(greet(), 22, "#FFFFFF", true);
        titles.addView(tvHello);
        tvClass = text(cls == null ? "Pick your class" : cls + " \u25BE", 14, "#FF8FC0", true);
        tvClass.setPadding(0, dp(4), 0, dp(4));
        tvClass.setOnClickListener(v -> showClassPicker());
        titles.addView(tvClass);
        LinearLayout.LayoutParams tp = new LinearLayout.LayoutParams(0, W, 1f);
        header.addView(titles, tp);
        TextView gear = text("\u2699", 26, "#FFFFFF", false);
        gear.setPadding(dp(12), dp(6), dp(12), dp(6));
        gear.setOnClickListener(v -> showSettings());
        header.addView(gear);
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