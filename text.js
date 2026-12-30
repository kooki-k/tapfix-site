/* Terms, privacy, accessibility: shows one language. The apps open these pages with ?lang=<app language> */
const LANGS = ["he", "ar", "en", "ru"], KEY = "tapfix-lang";
function show(lang) {
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === "he" || lang === "ar" ? "rtl" : "ltr";
  document.querySelectorAll("main > [lang], footer > [lang]").forEach((e) => { e.hidden = e.lang !== lang; });
  document.getElementById("lang").value = lang;
  // the next page opens in the language of this one
  document.querySelectorAll('footer a:not([href^="mailto"])').forEach((a) => { a.search = `?lang=${lang}`; });
}
let saved = null;
try { saved = localStorage.getItem(KEY); } catch { /* a private window may refuse */ }
show([new URLSearchParams(location.search).get("lang"), saved, (navigator.language || "").slice(0, 2)].find((l) => LANGS.includes(l)) || "he");
document.getElementById("lang").addEventListener("change", (e) => { show(e.target.value); try { localStorage.setItem(KEY, e.target.value); } catch { /* the choice holds for this page */ } });
// privacy#delete is the address both stores have for deleting data
if (location.hash === "#delete") document.querySelector("main > :not([hidden]) [data-part=delete]")?.scrollIntoView();
