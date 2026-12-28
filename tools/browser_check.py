from argparse import ArgumentParser
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import re

def run(base, prefix, screenshot_dir=None):
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_BIN") or None, args=["--no-sandbox"])
        for width, height in [(320,740),(390,844),(768,1024),(1440,1000)]:
            page = browser.new_page(viewport={"width":width,"height":height})
            errors, outsiders, bad_responses = [], [], []
            page.on("response",lambda res:bad_responses.append((res.status,res.url)) if res.status>=400 else None)
            page.on("pageerror",lambda error:errors.append(str(error)))
            page.on("request",lambda req:outsiders.append(req.url) if not req.url.startswith(base) else None)
            response = page.goto(base+prefix,wait_until="networkidle")
            assert response.status == 200, response.status
            assert "noindex" in response.headers.get("x-robots-tag","")
            assert page.locator("h1").count()==1
            page.evaluate("document.fonts.ready")
            assert page.evaluate("document.fonts.check('700 32px SF Kufi')")
            for img in page.locator("img").all():
                img.scroll_into_view_if_needed()
                assert img.evaluate("el => el.complete && el.naturalWidth > 0")
            for anchor in ("service-suit","service-regular","service-kids"):
                assert page.locator(f".sf-hero-bottom a[href='#{anchor}']").count()==1
                assert page.locator("#"+anchor).count()==1
            assert page.locator("main").evaluate("(e)=>getComputedStyle(e).direction")=="rtl"
            for id_ in ["services","portfolio","trainers","packages","contact"]:
                assert page.locator("#"+id_).count()==1, id_
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width,"overflow home")
            if screenshot_dir and width in (390,1440):
                page.screenshot(path=str(Path(screenshot_dir)/f"{'odoo' if prefix else 'next'}-{width}.png"),full_page=True)
            page.locator("a[href$='checkout?package=18']").click()
            page.wait_for_url("**/checkout?package=18")
            assert page.locator("select[name=package]").input_value()=="18"
            page.locator("input[name=provider][value=tamara]").check()
            for outcome in ["success","declined","cancelled"]:
                page.locator("select[name=result]").select_option(outcome)
                page.get_by_role("button", name="تشغيل المحاكاة").click()
                page.wait_for_url(lambda url: f"result={outcome}" in url)
                assert page.locator("main [role=status]").count()==1
                assert page.locator("main [role=alert]").count()==0
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width,"overflow checkout")
            if screenshot_dir and width==390:
                page.screenshot(path=str(Path(screenshot_dir)/f"{'odoo' if prefix else 'next'}-checkout.png"),full_page=True)
            page.goto(base+prefix+"/checkout?package=8&package=32&provider=tabby&result=success")
            assert page.locator("main [role=alert]").count()==1
            assert page.locator("main [role=status]").count()==0
            page.goto(base+prefix+"/policies")
            assert "السياسات" in page.locator("h1").inner_text()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert not errors, errors
            assert not bad_responses, bad_responses
            assert not outsiders, outsiders
            print(f"PASS {prefix or '/'} at {width}px: RTL, layout, navigation, all outcomes, invalid query, policies, no page errors or external requests")
            page.close()
        browser.close()

if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--base",required=True)
    parser.add_argument("--prefix",default="")
    parser.add_argument("--screenshots")
    opts=parser.parse_args()
    run(opts.base,opts.prefix,opts.screenshots)
