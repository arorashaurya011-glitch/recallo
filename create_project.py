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
        versionCode 1
        versionName '1.0'
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }
}
""")

w("app/src/main/AndroidManifest.xml", """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <application android:label="Recallo" android:theme="@android:style/Theme.Material.Light">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
""")

w("app/src/main/java/com/recallo/app/MainActivity.java", """package com.recallo.app;

import android.app.Activity;
import android.os.Bundle;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.TextView;
import java.util.ArrayList;
import java.util.List;

public class MainActivity extends Activity {
    List<String[]> cards = new ArrayList<>();
    int idx = 0;
    boolean shown = false;
    TextView card;

    void refresh() {
        card.setText(cards.get(idx)[shown ? 1 : 0]);
    }

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        cards.add(new String[]{"Welcome to Recallo", "Add your own cards below"});

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(40, 80, 40, 40);

        card = new TextView(this);
        card.setTextSize(26);
        card.setPadding(20, 60, 20, 60);

        Button flip = new Button(this);
        flip.setText("Show answer");
        Button next = new Button(this);
        next.setText("Next card");
        EditText q = new EditText(this);
        q.setHint("Question");
        EditText a = new EditText(this);
        a.setHint("Answer");
        Button add = new Button(this);
        add.setText("Add card");

        flip.setOnClickListener(v -> { shown = !shown; refresh(); });
        next.setOnClickListener(v -> { idx = (idx + 1) % cards.size(); shown = false; refresh(); });
        add.setOnClickListener(v -> {
            String qs = q.getText().toString().trim();
            String as = a.getText().toString().trim();
            if (!qs.isEmpty()) {
                cards.add(new String[]{qs, as});
                q.setText("");
                a.setText("");
                idx = cards.size() - 1;
                shown = false;
                refresh();
            }
        });

        root.addView(card);
        root.addView(flip);
        root.addView(next);
        root.addView(q);
        root.addView(a);
        root.addView(add);
        setContentView(root);
        refresh();
    }
}
""")