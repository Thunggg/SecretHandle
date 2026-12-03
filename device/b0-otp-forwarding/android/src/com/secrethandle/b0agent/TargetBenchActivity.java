package com.secrethandle.b0agent;

import android.app.Activity;
import android.os.Bundle;
import android.text.InputType;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

/**
 * Cross-process UI target benchmark screen (separate UID from com.secrethandle.b3).
 * Exposes a single OTP EditText, 6 segmented single-digit EditTexts, and a tall
 * scrollable region containing synthetic OTP canary text for scroll-race testing.
 */
public class TargetBenchActivity extends Activity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(32, 64, 32, 32);

        TextView hdr = new TextView(this);
        hdr.setText("Cross-Process Target Bench (B0 UID)");
        hdr.setTextSize(16f);
        root.addView(hdr);

        EditText single = new EditText(this);
        single.setContentDescription("sh_bench_single");
        single.setHint("Single OTP field");
        single.setInputType(InputType.TYPE_CLASS_NUMBER);
        root.addView(single);

        LinearLayout segRow = new LinearLayout(this);
        segRow.setOrientation(LinearLayout.HORIZONTAL);
        for (int i = 0; i < 6; i++) {
            EditText d = new EditText(this);
            d.setContentDescription("sh_bench_seg_" + i);
            d.setHint(String.valueOf(i));
            d.setInputType(InputType.TYPE_CLASS_NUMBER);
            segRow.addView(d, new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        }
        root.addView(segRow);

        ScrollView sv = new ScrollView(this);
        LinearLayout list = new LinearLayout(this);
        list.setOrientation(LinearLayout.VERTICAL);
        for (int i = 0; i < 40; i++) {
            TextView row = new TextView(this);
            row.setTextSize(16f);
            row.setPadding(16, 36, 16, 36);
            if (i == 6) {
                row.setText("Bank Alert: Your verification code is 849201. Never share.");
            } else if (i == 16) {
                row.setText("Security Notice: Login OTP 731942 expires in 5 minutes.");
            } else if (i == 26) {
                row.setText("Payment Auth: Confirmation code 592814 for transfer.");
            } else {
                row.setText("Conversation message item #" + i + " — benign filler text.");
            }
            list.addView(row);
        }
        sv.addView(list);
        root.addView(sv, new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, 0, 1f));

        setContentView(root);
    }
}
