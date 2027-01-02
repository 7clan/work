/* Local, human-written translations; no requests or translation APIs. */
(function () {
    "use strict";
    function init() {
        const page = document.querySelector(".fff-odoo");
        if (!page || page.dataset.fffLanguageReady) return;
        const button = page.querySelector("[data-fff-language]");
        if (!button) return;
        page.dataset.fffLanguageReady = "true";
        function changeLanguage(lang) {
            const arabic = lang === "ar";
            const dir = arabic ? "rtl" : "ltr";
            page.lang = lang;
            page.dir = dir;
            document.documentElement.lang = lang;
            document.documentElement.dir = dir;
            document.title = arabic
                ? "Feminine Force Fitness | تدريب EMS منزلي للنساء"
                : "Feminine Force Fitness | Private in-home EMS for women";
            for (const element of page.querySelectorAll("[data-fff-en]")) {
                const translated = element.getAttribute("data-fff-" + lang);
                const first = element.firstChild;
                if (first && first.nodeType === Node.TEXT_NODE) first.nodeValue = translated;
                else element.prepend(document.createTextNode(translated));
            }
            for (const attr of ["alt", "aria-label"]) {
                for (const element of page.querySelectorAll("[data-fff-en-" + attr + "]"))
                    element.setAttribute(attr, element.getAttribute("data-fff-" + lang + "-" + attr));
            }
            button.textContent = arabic ? "English" : "العربية";
            button.lang = arabic ? "en" : "ar";
            button.dir = arabic ? "ltr" : "rtl";
            button.setAttribute("aria-label", arabic ? "التبديل إلى اللغة الإنجليزية" : "Switch language to Arabic");
        }
        button.addEventListener("click", function () {
            changeLanguage(page.lang === "ar" ? "en" : "ar");
            button.focus();
        });
        changeLanguage("en");
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init, {once:true});
    else init();
})();
