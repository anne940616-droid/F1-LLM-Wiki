import subprocess, json, datetime, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML_FILE = ROOT / "slides/index.html"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

def run_chrome_test():
    reports = {
        "tested_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "browser": "Google Chrome (Headless)",
        "file_tested": str(HTML_FILE),
        "tests": []
    }

    # 1. Desktop Render Test (1440x900)
    desktop_img = "/tmp/f1_slide_desktop.png"
    cmd_desktop = [
        CHROME_BIN,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--disable-software-rasterizer",
        "--user-data-dir=/tmp/chrome_test_profile",
        "--window-size=1440,900",
        f"--screenshot={desktop_img}",
        f"file://{HTML_FILE}"
    ]
    res_desktop = subprocess.run(cmd_desktop, capture_output=True, text=True)
    desktop_ok = Path(desktop_img).exists() and Path(desktop_img).stat().st_size > 50000
    reports["tests"].append({
        "name": "Desktop Render & Screenshot (1440x900)",
        "passed": desktop_ok,
        "screenshot_path": desktop_img if desktop_ok else None,
        "screenshot_size_bytes": Path(desktop_img).stat().st_size if desktop_ok else 0
    })

    # 2. Mobile Responsive Render Test (375x812)
    mobile_img = "/tmp/f1_slide_mobile.png"
    cmd_mobile = [
        CHROME_BIN,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--disable-software-rasterizer",
        "--user-data-dir=/tmp/chrome_test_profile",
        "--window-size=375,812",
        f"--screenshot={mobile_img}",
        f"file://{HTML_FILE}"
    ]
    res_mobile = subprocess.run(cmd_mobile, capture_output=True, text=True)
    mobile_ok = Path(mobile_img).exists() and Path(mobile_img).stat().st_size > 30000
    reports["tests"].append({
        "name": "Mobile Viewport Render & Screenshot (375x812)",
        "passed": mobile_ok,
        "screenshot_path": mobile_img if mobile_ok else None,
        "screenshot_size_bytes": Path(mobile_img).stat().st_size if mobile_ok else 0
    })

    # 3. DOM & Interactive Elements Verification via Dump-DOM
    cmd_dump = [
        CHROME_BIN,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--disable-software-rasterizer",
        "--user-data-dir=/tmp/chrome_test_profile",
        "--dump-dom",
        f"file://{HTML_FILE}"
    ]
    res_dump = subprocess.run(cmd_dump, capture_output=True, text=True)
    dom_html = res_dump.stdout

    dom_checks = {
        "exact_12_slides_rendered": len(re.findall(r'<section class=\"slide[^\"]*\" id=\"slide-(\d+)\">', dom_html)) == 12,
        "initial_active_slide_is_1": '<section class="slide active" id="slide-1">' in dom_html,
        "canvas_degradation_chart_rendered": '<canvas id="degradationChart"' in dom_html,
        "interactive_tyre_selector_rendered": 'class="tyre-pill-selector"' in dom_html and 'SOFT (軟胎)' in dom_html,
        "interactive_quiz_rendered": 'id="quiz-1"' in dom_html and 'id="quiz-2"' in dom_html,
        "table_of_contents_modal_present": 'id="toc-modal"' in dom_html,
        "citation_modal_present": 'id="citation-modal"' in dom_html,
        "progress_bar_present": 'id="progress-bar"' in dom_html,
        "theme_attribute_initialized": 'data-theme="dark"' in dom_html or 'data-theme="light"' in dom_html
    }

    all_dom_passed = all(dom_checks.values())
    reports["tests"].append({
        "name": "Headless Chrome DOM & Interactive UI Verification",
        "passed": all_dom_passed,
        "details": dom_checks
    })

    reports["overall_passed"] = desktop_ok and mobile_ok and all_dom_passed
    
    out_path = ROOT / "reports/browser_test_report.json"
    out_path.write_text(json.dumps(reports, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(reports, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    run_chrome_test()
