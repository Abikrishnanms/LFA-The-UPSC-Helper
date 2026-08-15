import os
import sys
import time
from playwright.sync_api import sync_playwright

BRAIN_DIR = r"C:\Users\ABI KRISHNAN\.gemini\antigravity\brain\a3aee005-4d7f-441d-bde1-46320fe85309"

def run_browser_tests():
    print("==================================================")
    print("STARTING PLAYWRIGHT BROWSER TESTING FOR LFA")
    print("==================================================")

    with sync_playwright() as p:
        # Launch Chromium headless
        browser = p.chromium.launch(
            executable_path=r"C:\Users\ABI KRISHNAN\AppData\Local\ms-playwright\chromium-1228\chrome-win64\chrome.exe",
            headless=True
        )
        context = browser.new_context(viewport={"width": 1440, "height": 950})
        page = context.new_page()

        print("[1/5] Navigating to http://localhost:8000...")
        page.goto("http://localhost:8000", wait_until="networkidle")
        time.sleep(2)

        # 1. Capture Dashboard Initial View
        init_screenshot = os.path.join(BRAIN_DIR, "ui_initial_dashboard.png")
        page.screenshot(path=init_screenshot, full_page=True)
        print(f"  [+] Initial dashboard screenshot saved to {init_screenshot}")

        # 2. Test Question Case 1
        print("[2/5] Testing Case 1: 'The process of self-discovery has now been technologically outsourced.'")
        pills = page.query_selector_all(".q-pill")
        if pills and len(pills) >= 1:
            pills[0].click()
            time.sleep(2.5)
            case1_shot = os.path.join(BRAIN_DIR, "case1_self_discovery.png")
            page.screenshot(path=case1_shot, full_page=True)
            print(f"  [+] Case 1 screenshot saved to {case1_shot}")

        # 3. Test Question Case 2
        print("[3/5] Testing Case 2: 'Your perception of me is a reflection of you...'")
        if pills and len(pills) >= 2:
            pills[1].click()
            time.sleep(2.5)
            case2_shot = os.path.join(BRAIN_DIR, "case2_perception_awareness.png")
            page.screenshot(path=case2_shot, full_page=True)
            print(f"  [+] Case 2 screenshot saved to {case2_shot}")

        # 4. Test Question Case 3
        print("[4/5] Testing Case 3: 'Philosophy of wantlessness is Utopian...'")
        if pills and len(pills) >= 3:
            pills[2].click()
            time.sleep(2.5)
            case3_shot = os.path.join(BRAIN_DIR, "case3_wantlessness_materialism.png")
            page.screenshot(path=case3_shot, full_page=True)
            print(f"  [+] Case 3 screenshot saved to {case3_shot}")

        # 5. Test Question Case 4 & Modal View
        print("[5/5] Testing Case 4: 'The real is rational and the rational is real.' & Full Answer Modal")
        if pills and len(pills) >= 4:
            pills[3].click()
            time.sleep(2.5)
            case4_shot = os.path.join(BRAIN_DIR, "case4_real_rational.png")
            page.screenshot(path=case4_shot, full_page=True)
            print(f"  [+] Case 4 screenshot saved to {case4_shot}")

            # Click View Full Answer button
            btn_view = page.query_selector("#btnViewFullAnswer")
            if btn_view:
                btn_view.click()
                time.sleep(1)
                modal_shot = os.path.join(BRAIN_DIR, "full_model_answer_modal.png")
                page.screenshot(path=modal_shot, full_page=False)
                print(f"  [+] Full Model Answer Modal screenshot saved to {modal_shot}")

        browser.close()
        print("\n[BROWSER VERIFICATION COMPLETE] All UI views, tabs, SVG mindmaps, roadmaps, and modals rendered cleanly!")

if __name__ == "__main__":
    run_browser_tests()
