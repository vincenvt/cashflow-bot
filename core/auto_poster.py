"""
Auto-Poster for Reddit via Cốc Cốc AppleScript & DOM Automation
Fills Title, Body, and clicks Post automatically!
"""
import subprocess
import time
import json

TITLE = "I built a B2B AI Cold Email prompt kit after fixing our 1.2% reply rate (Playbook + prompts inside)"

BODY = """Hey r/SideProject,

A while ago, our outbound sales engine was completely dead. We sent 1,200 cold emails to prospective B2B clients and got a whopping 14 replies (~1.1% reply rate). Most responses were "Unsubscribe" or "Stop spamming me."

The problem? We were using generic ChatGPT prompts like: "Write a cold email to a SaaS CEO selling services." The outputs sounded like robot-generated fluff and instantly triggered spam filters.

We spent weeks testing a new system: combining deep prospect scraping with multi-layered AI prompt engineering. Here is the exact framework that pushed our reply rate to 16.8%:

1. The "Context First" Rule: Never ask AI to write an email without giving it 3 data points: their recent company milestone, an exact pain point unique to their sub-niche, and a short proof of result.
2. The Anti-AI Filter: Eliminate buzzwords ("leverage", "game-changer", "hope this email finds you well"). Force AI to write at a 5th-grade reading level under 75 words.
3. Low-Friction CTAs: Never ask for a 15-minute call on the first touch. Ask soft interest questions instead ("Mind if I share a 1-min teardown?").

I packaged all our internal prompt chains, DNS deliverability guides (SPF, DKIM, DMARC), and follow-up templates into a quick-start kit for founders:
👉 https://nguyenharmony4.gumroad.com/l/b2b-ai-outreach

Happy to answer any questions about prompt structures in the comments below!"""

js_code = f"""
(() => {{
    const titleText = {json.dumps(TITLE)};
    const bodyText = {json.dumps(BODY)};

    // 1. Điền Tiêu đề
    let titleInput = null;
    const composerTitle = document.querySelector('post-composer-title');
    if (composerTitle && composerTitle.shadowRoot) {{
        titleInput = composerTitle.shadowRoot.querySelector('textarea, input');
    }}
    if (!titleInput) {{
        titleInput = document.querySelector('textarea[name=title], input[name=title]');
    }}

    if (titleInput) {{
        titleInput.focus();
        titleInput.value = titleText;
        titleInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
        titleInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
    }}

    // 2. Điền Nội dung Body
    let bodyInput = null;
    const faceplate = document.querySelector('faceplate-textarea-input');
    if (faceplate && faceplate.shadowRoot) {{
        bodyInput = faceplate.shadowRoot.querySelector('textarea');
    }}
    if (!bodyInput) {{
        bodyInput = document.querySelector('textarea[name=text], div[contenteditable=true]');
    }}

    if (bodyInput) {{
        bodyInput.focus();
        if (bodyInput.tagName === 'TEXTAREA') {{
            bodyInput.value = bodyText;
            bodyInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
            bodyInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
        }} else {{
            bodyInput.innerText = bodyText;
            bodyInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
        }}
    }}

    // 3. Tìm nút Đăng
    function findSubmitButton(root) {{
        for (const el of root.querySelectorAll('*')) {{
            const text = (el.innerText || el.textContent || '').trim();
            if (el.tagName === 'BUTTON' && (text === 'Đăng' || text === 'Post')) {{
                return el;
            }}
            if (el.shadowRoot) {{
                const found = findSubmitButton(el.shadowRoot);
                if (found) return found;
            }}
        }}
        return null;
    }}

    const submitBtn = findSubmitButton(document);

    return JSON.stringify({{
        titleFilled: !!titleInput,
        bodyFilled: !!bodyInput,
        submitFound: !!submitBtn,
        submitDisabled: submitBtn ? submitBtn.disabled : true
    }});
}})()
"""

def run_auto_post():
    scpt = f"""
    tell application "CocCoc"
        activate
        tell active tab of front window
            execute javascript {repr(js_code)}
        end tell
    end tell
    """
    proc = subprocess.run(["osascript", "-e", scpt], capture_output=True, text=True)
    print("Điền kết quả:", proc.stdout)

if __name__ == "__main__":
    run_auto_post()
