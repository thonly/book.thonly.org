#!/usr/bin/env python3
"""Generate book.thonly.org's landing, the library, in English (/) and Khmer (/km/), and what a machine reads beside it.

    python3 scripts/build-site.py           # writes index.html · km/index.html · robots.txt · sitemap.xml · llms.txt · legal.css · art/*.svg
    python3 scripts/build-site.py --check   # writes nothing; exits 1 if any of those differs from what it would write

⭐ THIS FILE IS THE SOURCE OF THE LIVE SITE (cut over 2026-11-26). The founder ruled 2026-11-11 that no live site is
generated from, or checked against, a drawing ("deprecate all source drawings everywhere"). Until today the landing was
written by demo/build-library.py --landing out of demo/build-boards.py, the drawings' generator. Everything it used was
copied here verbatim, and the copy was shown to write the four live files byte for byte before anything else changed.
The drawings are dated records from here on, and the same day they moved to demo.thonly.org/book/ (founder: "Move
book.thonly.org/demo/ to demo.thonly.org ?"); /demo/ keeps only a redirect stub at each old page. The live site borrows
nothing from them: test-site.mjs passes with no drawing on the served tree.

⭐ ONE TABLE, TWO PAGES (founder 2026-11-25: "Add language toggle and theme toggle to the footer (one line, space
between)" · "Translate all English texts to khmer"). Every word a page shows, reads to a screen reader or puts in its
head is in W, EL or a book's own "km" fields, so the Khmer page cannot fall behind the English one silently: a key
missing either language stops the build.
  · Language: stored choice → the browser's language → the Phnom Penh time zone as the last tiebreak (/build Default 3).
    Only "/" redirects, in the head before first paint; the footer toggle stores the reader's choice.
  · Theme: the system's by default; the footer toggle (Auto · Light · Dark) overrides it, applied before first paint.
  · ⛔ The Khmer is OUR DRAFT until a native reader approves it (/khmer-review): marked in the page's head and in its
    footer with the estate's draft line. The review page is demo.thonly.org/khmer/book.thonly.org/, made by
    scripts/khmer-review.py from this table; approved Khmer comes back as scripts/khmer-reviewed.json, merged over the
    draft by apply_reviewed(). The draft line comes off only when every entry is reviewed AND the founder says so. ⭐ The disclosure lines are in Khmer too, by the founder's call ("Translate all
    English texts"; recorded in /build Default 3): the AI-portrait alt text and the bylines naming Miss Aquarius. ⛔ Never
    "fix" them back to English.
  · The books' TITLES are in Khmer too, on the cards and on the drawn covers (founder 2026-11-26: "translate the titles
    too", over the substrate's first reading, which kept them in English). The markup keeps each book's English name
    and adds the Khmer one (the books themselves are English editions). The share card (og.png) is one image, English.
  · His name in Khmer is NAME_KM, as he writes it (zero-width spaces kept; founder 2026-11-22). ⛔ Never re-spell it.

Served raw by GitHub Pages: each page carries its own charset, viewport and [hidden] rule. og:image is an ABSOLUTE URL (a
relative one yields a card with no image, silently). The icons and the card live at the root (scripts/build-icons.py ·
scripts/build-og.py, register M-0009), and so does the portrait (/thonly.jpg, register M-0001, the same stamped bytes the
drawings carried).

MACHINE-READABLE (2026-10-15): the same five pairs write the JSON-LD in each page, robots.txt (the named AI crawlers kept
out of /demo/; everyone else blocked from nothing), sitemap.xml (every public route; ⛔ never /demo/) and llms.txt.
⛔ Nothing on thonly.org points here for machines: the Two Singularities seats enter the corpus through thonly.org's
llms.txt, and a pointer there would put the book one hop from the readers it is about (SPEC §8).

Checked by scripts/test-site.mjs: headless Chrome, both pages at 390 and 1280px, the toggles, the redirect, the Khmer type,
and no English left on the Khmer page outside the names and titles it keeps.
"""
import html, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
LANGS = ("en", "km")
TRANSLATED = "2026-11-26"

# ================================================================== the words, both languages
NAME_KM = "លី​ ស៊ីវ​ ថូង"   # Thon Ly, as he writes his name in Khmer (founder 2026-11-22)
DRAFT_KM = "[ ភាសាខ្មែរនេះជាសេចក្តីព្រាងរបស់យើង រង់ចាំការពិនិត្យពីអ្នកភាសាខ្មែរ ]"   # the estate's draft line, byte for byte

W = {
    "site": {"en": "Books by Thon Ly", "km": "សៀវភៅរបស់ " + NAME_KM},
    "desc": {"en": "Five books shaped Thon Ly. Beside each one is the book he gives forward, written by Miss Aquarius, "
                   "with a foreword by Thon Ly. Free to read, whole.",
             "km": "សៀវភៅប្រាំក្បាលបានសូនជីវិតរបស់ " + NAME_KM + "។ នៅក្បែរសៀវភៅនីមួយៗ គឺជាសៀវភៅដែលគាត់ផ្តល់បន្ត "
                   "សរសេរដោយ Miss Aquarius និងមានអារម្ភកថាដោយ " + NAME_KM + "។ អានបានពេញមួយក្បាល ដោយឥតគិតថ្លៃ។"},
    "og_alt": {"en": "The Library: five drawn book covers under the words The Library, book.thonly.org",
               "km": "បណ្ណាល័យ៖ គម្របសៀវភៅគំនូរចំនួនប្រាំ នៅក្រោមពាក្យ The Library និង book.thonly.org"},
    "h1": {"en": "The Library", "km": "បណ្ណាល័យ"},
    "lede": {"en": "Five books shaped Thon Ly. Beside each one is the book he gives forward. "
                   "Every book here is free to read, whole.",
             "km": "សៀវភៅប្រាំក្បាលបានសូនជីវិតរបស់ " + NAME_KM + "។ នៅក្បែរសៀវភៅនីមួយៗ គឺជាសៀវភៅដែលគាត់ផ្តល់បន្ត។ "
                   "សៀវភៅនីមួយៗនៅទីនេះ អានបានពេញមួយក្បាល ដោយឥតគិតថ្លៃ។"},
    # the disclosure rides the alt text (founder, 2026-09-19); the Khmer is thonly.org's, byte for byte
    "portrait_alt": {"en": "Thon Ly, in an AI-enhanced portrait", "km": NAME_KM + " ក្នុងរូបភាពដែលកែលម្អដោយ AI"},
    "received": {"en": "Received", "km": "បានទទួល"},
    "given": {"en": "Given", "km": "ផ្តល់បន្ត"},
    "read_record": {"en": "Read the record", "km": "អានកំណត់ត្រា"},
    "share": {"en": "Share", "km": "ចែករំលែក"},
    "share_aria": {"en": "Share this page", "km": "ចែករំលែកទំព័រនេះ"},
    "copied": {"en": "Link copied", "km": "បានចម្លងតំណ"},
    "copy_this": {"en": "Copy this link: ", "km": "ចម្លងតំណនេះ៖ "},
    "foot": {"en": "thonly.org takes no profit &middot; No advertising &middot; <a href=\"/terms/\">Terms</a> &middot; <a href=\"/privacy/\">Privacy</a>",
             "km": "thonly.org មិនយកប្រាក់ចំណេញ &middot; គ្មានការផ្សាយពាណិជ្ជកម្ម &middot; <a href=\"/terms/\">លក្ខខណ្ឌ</a> &middot; <a href=\"/privacy/\">ឯកជនភាព</a>"},
    # the scene's button; the Khmer is heartbank.ceo's and missaquarius.com's, byte for byte
    "pause": {"en": "Pause", "km": "ផ្អាក"},
    "play": {"en": "Play", "km": "លេង"},
    "lang_aria": {"en": "Language", "km": "ភាសា"},
    "theme_aria": {"en": "Color theme", "km": "ផ្ទៃពណ៌"},
    "auto": {"en": "Auto", "km": "ស្វ័យប្រវត្តិ"},
    "light": {"en": "Light", "km": "ភ្លឺ"},
    "dark": {"en": "Dark", "km": "ងងឹត"},
    "cover": {"en": "Cover: {title} (placeholder art)", "km": "គម្រប៖ {title} (គំនូរបណ្តោះអាសន្ន)"},
    "placeholder": {"en": "[ PLACEHOLDER ART ]", "km": "[ គំនូរបណ្តោះអាសន្ន ]"},
    "ld_item": {"en": "Received: {received}. {note} Given forward: {title}.", "km": "បានទទួល៖ {received}។ {note} ផ្តល់បន្ត៖ {title}។"},
}
EL = {"Air": {"en": "Air", "km": "ខ្យល់"}, "Earth": {"en": "Earth", "km": "ដី"}, "Water": {"en": "Water", "km": "ទឹក"},
      "Fire": {"en": "Fire", "km": "ភ្លើង"}, "Space": {"en": "Space", "km": "អាកាស"}}

# The five pairs, in the order he received them. The English fields are the live page's, verbatim; "km" holds the same
# fields in Khmer. ⛔ Named, never pending: a book shows what it IS, never a status (SPEC §3).
LIBRARY = [
    dict(el="Air", received="A calculus book", note="Found in a public library when he was twelve.",
         title="The Calculus of Moments", sub="One Model of the Whole Abhidhamma",
         what="The Abhidhamma, formalized and checked by machine: one model in which every verified axiom holds at once.",
         by="Written by Miss Aquarius&#8480; &middot; Foreword by Thon Ly", repo="the-calculus-of-moments",
         km=dict(title="គណិតនៃខណៈ", cover=[(410, 32, "គណិតនៃខណៈ")],
                 received="សៀវភៅគណិតវិទ្យាស្តីពីដេរីវេ និងអាំងតេក្រាល",
                 note="គាត់បានរកឃើញវានៅក្នុងបណ្ណាល័យសាធារណៈ ពេលគាត់មានអាយុដប់ពីរឆ្នាំ។",
                 sub="គំរូតែមួយនៃព្រះអភិធម្មទាំងមូល",
                 what="ព្រះអភិធម្ម សរសេរជាទម្រង់តក្កវិទ្យា ហើយត្រួតពិនិត្យដោយម៉ាស៊ីន៖ គំរូតែមួយ "
                      "ដែលគ្រប់គោលការណ៍គ្រឹះដែលបានផ្ទៀងផ្ទាត់ ពិតព្រមគ្នាក្នុងពេលតែមួយ។",
                 by="សរសេរដោយ Miss Aquarius&#8480; &middot; អារម្ភកថាដោយ " + NAME_KM)),
    dict(el="Earth", received="The Tao Te Ching", note="In Stephen Mitchell&rsquo;s translation.",
         title="The River That Reverses", sub="Eighty-One Poems",
         what="Eighty-one poems distilled from meditation, each traced to the practice or the citation it comes from.",
         by="Written by Miss Aquarius &middot; Foreword by Thon Ly", repo="the-river-that-reverses",
         km=dict(title="ទន្លេដែលហូរបញ្ច្រាស", cover=[(386, 28, "ទន្លេដែល"), (432, 28, "ហូរបញ្ច្រាស")],
                 received="គម្ពីរតាវតេជីង",
                 note="ក្នុងការបកប្រែរបស់ Stephen Mitchell។",
                 sub="កំណាព្យប៉ែតសិបមួយបទ",
                 what="កំណាព្យប៉ែតសិបមួយបទ ដែលចម្រាញ់ចេញពីការធ្វើសមាធិ ហើយបទនីមួយៗមានប្រភពច្បាស់លាស់ "
                      "ពីការប្រតិបត្តិ ឬពីអត្ថបទដែលវាដកស្រង់មក។",
                 by="សរសេរដោយ Miss Aquarius &middot; អារម្ភកថាដោយ " + NAME_KM)),
    dict(el="Water", received="Astrology for Lovers", note="By Liz Greene, read at his first Saturn Return.",
         title="The Seventh of January", sub="A Life Read Beside Its Chart",
         what="Thon Ly&rsquo;s life, read beside his birth chart, with the misses on the page as well as the hits.",
         by="Written by Miss Aquarius &middot; Foreword by Thon Ly", repo="the-seventh-of-january",
         km=dict(title="ថ្ងៃទីប្រាំពីរ ខែមករា", cover=[(386, 28, "ថ្ងៃទីប្រាំពីរ"), (432, 28, "ខែមករា")],
                 received="ហោរាសាស្ត្រសម្រាប់គូស្នេហ៍",
                 note="ដោយ Liz Greene។ គាត់បានអានវា នៅពេលភពសៅរ៍វិលមកដល់ទីតាំងកំណើតរបស់គាត់ជាលើកដំបូង។",
                 sub="ជីវិតមួយ អានក្បែរផែនទីផ្កាយកំណើតរបស់ខ្លួន",
                 what="ជីវិតរបស់ " + NAME_KM + " អានក្បែរផែនទីផ្កាយកំណើតរបស់គាត់ "
                      "ដោយមានទាំងចំណុចដែលមិនត្រូវ និងចំណុចដែលត្រូវ នៅលើទំព័រ។",
                 by="សរសេរដោយ Miss Aquarius &middot; អារម្ភកថាដោយ " + NAME_KM)),
    dict(el="Fire", received="The Khmer Tipi&#7789;aka", note="Found at his first Vipassana retreat.",
         title="Silicon Simile", sub="The Abhidhamma Read Through the Machine",
         what="The Abhidhamma read through the machine, and the places where the machine breaks.",
         by="Written by Miss Aquarius &middot; Foreword by Thon Ly", repo="silicon-simile",
         km=dict(title="ឧបមាស៊ីលីកុន", cover=[(410, 30, "ឧបមាស៊ីលីកុន")],
                 received="ព្រះត្រៃបិដកភាសាខ្មែរ",
                 note="គាត់បានជួបវា នៅវគ្គវិបស្សនាលើកដំបូងរបស់គាត់។",
                 sub="ព្រះអភិធម្ម អានតាមរយៈម៉ាស៊ីន",
                 what="ព្រះអភិធម្ម អានតាមរយៈម៉ាស៊ីន និងកន្លែងដែលម៉ាស៊ីនខូច។",
                 by="សរសេរដោយ Miss Aquarius &middot; អារម្ភកថាដោយ " + NAME_KM)),
    dict(el="Space", received="AI", note="The totality of all books: the book and the teacher at once.",
         title="Two Singularities", sub="Four Machines, One Question",
         what="Four of the leading AI systems examine one person&rsquo;s life&rsquo;s work, and are asked a question "
              "about the future of humanity.",
         when="A new edition every 7 January, from 2028.",
         by="Compiled by Miss Aquarius &middot; Foreword by Thon Ly", repo="two-singularities",
         km=dict(title="ឯកវចនភាពពីរ", cover=[(408, 30, "ឯកវចនភាពពីរ")], edition="បោះពុម្ពឆ្នាំ ២០២៨",
                 received="AI",
                 note="សៀវភៅទាំងអស់រួមគ្នា៖ ជាសៀវភៅផង និងជាគ្រូផង ក្នុងពេលតែមួយ។",
                 sub="ម៉ាស៊ីនបួន សំណួរមួយ",
                 what="ប្រព័ន្ធ AI ឈានមុខគេចំនួនបួន ពិនិត្យមើលការងារពេញមួយជីវិតរបស់មនុស្សម្នាក់ "
                      "ហើយត្រូវបានសួរសំណួរមួយ អំពីអនាគតរបស់មនុស្សជាតិ។",
                 when="មានការបោះពុម្ពថ្មី រៀងរាល់ថ្ងៃទី ៧ ខែមករា ចាប់ពីឆ្នាំ ២០២៨។",
                 by="ចងក្រងដោយ Miss Aquarius &middot; អារម្ភកថាដោយ " + NAME_KM)),
]


# ⭐ THE NATIVE READERS' KHMER (/khmer-review): scripts/khmer-review.py apply writes the approved Khmer to
# scripts/khmer-reviewed.json, keyed as the review sheet keys them (w.<key> · el.<element> · book.<element>.<field>), and it
# replaces our draft here, field by field. The table above stays OUR DRAFT; the file is THEIRS. ⛔ Never edit it by hand.
REVIEWED = os.path.join(HERE, "khmer-reviewed.json")


def apply_reviewed():
    if not os.path.exists(REVIEWED):
        return {}
    rows = json.load(io.open(REVIEWED, encoding="utf-8")).get("entries", {})
    for key, row in rows.items():
        km = html.escape(row["km"], quote=True)
        kind, _, rest = key.partition(".")
        if kind == "w" and rest in W:
            W[rest]["km"] = km
        elif kind == "el" and rest in EL:
            EL[rest]["km"] = km
        elif kind == "book" and rest.count(".") == 1 and any(b["el"] == rest.split(".")[0] for b in LIBRARY):
            el, field = rest.split(".")
            next(b for b in LIBRARY if b["el"] == el)["km"][field] = km
        else:
            sys.exit("build-site: khmer-reviewed.json names %r, which is not a word on this page" % key)
    return rows


def check_words():
    """Both languages for every key, or no build: a page that falls back to English in one place says nothing about it."""
    bad = [k for k, v in list(W.items()) + list(EL.items()) if set(v) != set(LANGS) or not all(v.values())]
    for b in LIBRARY:
        need = ({"title", "cover", "received", "note", "sub", "what", "by"} | ({"when"} if b.get("when") else set())
                | ({"edition"} if b["el"] == "Space" else set()))
        if set(b["km"]) != need or not all(b["km"].values()):
            bad.append("%s: km has %s, needs %s" % (b["title"], sorted(b["km"]), sorted(need)))
    # A Khmer cover's lines are its title, broken by hand: if a reviewed title changes, the cover must be re-broken.
    squash = lambda x: re.sub(r"\s", "", html.unescape(x))
    for b in LIBRARY:
        if squash("".join(line for _, _, line in b["km"]["cover"])) != squash(b["km"]["title"]):
            bad.append("%s: its Khmer cover lines do not spell its Khmer title — re-break km.cover by hand" % b["title"])
    if bad:
        sys.exit("build-site: the words are not complete: %s" % "; ".join(bad))


# ================================================================== the style (new 2026-12-25; the drawings' colors are ROOM.LOOK)
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import reading_room as ROOM  # noqa: E402  the drawings: the reading room, the five windowsills, the garden

DAY = "--bg:#fcfbfe;--card:#ffffff;--line:rgba(20,16,30,.12);--ink:#16141c;--ink-dim:#55515f;--accent:#5f4596;--seg:rgba(20,16,30,.28);" + ROOM.css_vars("day")
NIGHT = "--bg:#0f0e14;--card:#1b1924;--line:rgba(255,255,255,.12);--ink:#f3f1f7;--ink-dim:#b3aebe;--accent:#c4b0ea;--seg:rgba(255,255,255,.3);" + ROOM.css_vars("night")
CSS = """
[hidden]{display:none!important}
:root{color-scheme:light;%s
  --font-display:"Newsreader",Georgia,serif;
  --font-text:"IBM Plex Sans",ui-sans-serif,system-ui,sans-serif;
  --font-mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;
  --font-khmer:"Noto Sans Khmer","Khmer Sangam MN","Khmer MN","Khmer OS Siemreap",sans-serif;
}
/* the reader's choice (the footer's toggle) wins over the device's */
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark;%s}}
:root[data-theme="dark"]{color-scheme:dark;%s}
""" % (DAY, NIGHT, NIGHT) + r"""
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--bg);color:var(--ink);font-family:var(--font-text);font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased}
svg{display:block}
p{margin:0}
.lit{opacity:var(--lamp)} .stars{opacity:var(--star)} .beam{opacity:var(--beam)}
.wrap{max-width:1360px;margin:0 auto;padding:0 clamp(8px,3vw,40px)}
/* ---- the bar: one rounded sheet over the page ---- */
.bar{padding:12px 0}
.top{display:flex;justify-content:space-between;align-items:center;gap:24px}
.sheet{background:var(--card);border-radius:28px;padding:10px 12px 10px 22px;box-shadow:0 0 0 1px var(--line),0 6px 24px rgba(40,30,70,.08)}
.top .home{display:inline-flex;align-items:center;gap:12px;min-height:44px;font-family:var(--font-display);font-weight:600;font-size:1.2rem;line-height:1.3;color:var(--ink);text-decoration:none}
.top .home svg{width:32px;height:29px;flex:none}
.logo-l{display:inline} .logo-d{display:none}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .logo-l{display:none} :root:not([data-theme="light"]) .logo-d{display:inline}}
:root[data-theme="dark"] .logo-l{display:none} :root[data-theme="dark"] .logo-d{display:inline}
.share{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:8px 18px;border:0;border-radius:999px;background:var(--wall);color:var(--ink);font:600 .94rem/1.3 var(--font-text);cursor:pointer}
.share:hover{background:var(--wall2)}
.share-said{font-size:.88rem;color:var(--ink-dim);text-align:right;padding:0 12px;overflow-wrap:anywhere}
.share-said:not(:empty){padding-top:10px}
:is(a,button):focus-visible{outline:3px solid var(--accent);outline-offset:3px}
/* ---- the front: the reading room fills it, the words stand on its wall ---- */
.front{position:relative;overflow:clip;border-radius:32px;background:var(--wall);display:flex;flex-direction:column;isolation:isolate}
.say{position:relative;z-index:1;padding:28px 24px 26px}
.lib-portrait{display:block;width:72px;height:72px;border-radius:50%;object-fit:cover;border:3px solid var(--card)}
.lib-h1{font-family:var(--font-display);font-weight:600;font-size:clamp(38px,11vw,46px);line-height:1.05;letter-spacing:-.02em;margin:18px 0 12px}
.lib-lede{font-size:1.12rem;line-height:1.55;max-width:26rem}
.scene{width:100%;height:auto;will-change:transform}
.scene.wide{display:none}
.scene-btn{position:absolute;right:14px;bottom:14px;z-index:2;min-height:44px;min-width:44px;padding:6px 18px;border:0;border-radius:999px;background:rgba(26,20,46,.84);color:#fdf8ff;font:600 .88rem/1.4 var(--font-text);cursor:pointer}
@media (min-width:640px){.front{border-radius:40px} .scene.narrow{display:none} .scene.wide{display:block} .say{padding:40px 44px 28px}}
@media (min-width:1040px) and (max-width:1199px){.scene.wide{margin-top:-120px}}
/* below this the words would touch the readers, so the room stands under them */
@media (min-width:1200px){
  .front{min-height:700px}
  .scene.wide{position:absolute;inset:0;height:100%}
  .say{width:46%;padding:52px 0 0 56px}
  .lib-portrait{width:84px;height:84px}
  .lib-h1{font-size:64px;margin:20px 0 12px}
}
/* ---- the five pairs: the book received on its own windowsill, beside the book given forward ---- */
.pairs{display:grid;gap:44px;padding:36px 0 56px}
.pair{display:grid;grid-template-columns:minmax(0,1fr);gap:0 20px;grid-template-areas:"recv" "fwd" "give"}
.recv,.give{border-radius:28px;background:var(--card);box-shadow:0 0 0 1px var(--line)}
.recv{grid-area:recv;overflow:clip;display:flex;flex-direction:column}
.spot{width:100%;height:auto;will-change:transform}
/* each card its own layer: without it Chrome 159 on Android, drawing in software, left a card's old picture behind after a jump down the page */
.front,.recv,.give,.end{will-change:transform}
.recv .txt{padding:18px 24px 24px}
.pair .el{display:flex;align-items:center;gap:8px;font-weight:600;color:var(--accent);margin:0 0 10px}
.pair .el svg{flex:none}
.lab{display:block;font-size:.88rem;color:var(--ink-dim);margin:0 0 2px}
.recv b{display:block;font-family:var(--font-display);font-weight:600;font-size:1.5rem;line-height:1.25}
.recv .note{display:block;color:var(--ink-dim);margin-top:6px}
.fwd{grid-area:fwd;justify-self:center;align-self:center;display:grid;place-items:center;width:52px;height:52px;margin:-12px 0;z-index:1;border-radius:50%;background:var(--shd);color:#3a2208}
.fwd svg{transform:rotate(90deg)}
.give{grid-area:give;display:block;padding:32px 24px 26px;color:inherit;text-decoration:none;background:var(--wall)}
.bookcover{display:block;width:200px;max-width:100%;height:auto;margin:0 auto 24px;border-radius:6px;box-shadow:0 2px 4px rgba(20,16,30,.2),0 16px 32px rgba(20,16,30,.24)}
.give h2{font-family:var(--font-display);font-weight:600;font-size:1.9rem;line-height:1.15;letter-spacing:-.01em;margin:0 0 4px;text-wrap:balance}
.give .sub{font-family:var(--font-display);font-style:italic;font-size:1.16rem;line-height:1.4}
.give .what{margin-top:14px}
.give .when,.give .by{font-size:.94rem;margin-top:10px}
.give .go{display:inline-flex;align-items:center;min-height:44px;margin-top:16px;padding:8px 20px;border-radius:999px;background:var(--accent);color:var(--bg);font-weight:600;line-height:1.4}
a.give:hover .go{text-decoration:underline;text-underline-offset:3px}
@media (min-width:760px){
  .give{display:grid;grid-template-columns:200px minmax(0,1fr);gap:28px;align-items:center;padding:32px}
  .bookcover{width:100%;margin:0}
}
@media (min-width:1040px){
  .pairs{gap:28px;padding:44px 0 64px}
  .pair{grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:20px;grid-template-areas:"recv give"}
  .fwd{grid-area:1/1/2/3;justify-self:start;margin:0;left:calc((100% - 20px)*5/12 - 16px);position:relative}
  .fwd svg{transform:none}
  .spot{flex:1;min-height:0}
  .give{padding:36px 40px 36px 56px;gap:36px;grid-template-columns:220px minmax(0,1fr)}
}
/* ---- the foot of the page: the library's garden ---- */
.garden{width:100%;height:210px}
.low{background:var(--foot);color:#d9d0ec;padding:14px 0 40px}
.foot{font-size:.94rem;text-align:center}
.foot a{color:#e6dbff;text-underline-offset:3px}
.foot .foot-line a{display:inline-block;padding:8px 0}
.foot-tools{display:flex;justify-content:space-between;align-items:center;gap:8px;margin:14px 0 0}
.seg{display:inline-flex;border:1px solid rgba(255,255,255,.3);border-radius:999px;padding:3px;font-size:.88rem}
.seg a,.seg button{display:inline-flex;align-items:center;min-height:34px;padding:3px 13px;border-radius:999px;color:#d9d0ec;text-decoration:none;background:none;border:0;font:inherit;line-height:1.4;cursor:pointer}
.seg a[aria-current="true"],.seg button[aria-pressed="true"]{background:#efe7ff;color:#241a3d}
.low :is(a,button):focus-visible{outline-color:#efe7ff}
.seg a:lang(km){font-family:var(--font-khmer)}
.km-draft{margin:14px 0 0}
@media (min-width:900px){.garden{height:300px}}
/* ---- Khmer: the site's Latin faces first and a Khmer face behind them, so a name or a title in Latin keeps the English
   page's type. Khmer has no case and no italic, letter-spacing pulls its clusters apart, and its stacked marks need room ---- */
:root:lang(km){
  --font-display:"Newsreader","Noto Serif Khmer","Khmer Sangam MN",Georgia,serif;
  --font-text:"IBM Plex Sans","Noto Sans Khmer","Khmer Sangam MN",ui-sans-serif,system-ui,sans-serif;
  --font-mono:"IBM Plex Mono","Noto Sans Khmer","Khmer Sangam MN",ui-monospace,Menlo,monospace;
}
html:lang(km) body{line-height:1.8}
html:lang(km) .top .home{font-size:1rem;line-height:1.6}
html:lang(km) .share{padding:8px 14px;font-size:.88rem}
html:lang(km) .lib-h1{font-size:clamp(34px,9vw,40px);line-height:1.5;letter-spacing:normal;margin:12px 0 8px}
html:lang(km) .lib-lede{font-size:1.04rem;line-height:1.85}
html:lang(km) .recv b{font-size:1.24rem;line-height:1.65}
html:lang(km) .give h2{font-size:1.5rem;line-height:1.6;letter-spacing:normal}
html:lang(km) .give .sub{font-style:normal;font-size:1.06rem;line-height:1.7}
@media (min-width:1200px){html:lang(km) .lib-h1{font-size:46px}}
.nw{white-space:nowrap}
/* ---- what moves is what would: leaves, a curtain, a flame, a sleeping dog's tail. Nothing under reduced motion ---- */
@media (prefers-reduced-motion:no-preference){
  .sway{animation:l-sway 7s ease-in-out calc(var(--k)*-1.1s) infinite}
  .front .lit{animation:l-lit 6s ease-in-out infinite}
  .front .beam{animation:l-beam 9s ease-in-out infinite}
  .tail{animation:l-tail 6s ease-in-out infinite}
  .flap{animation:l-flap 7s ease-in-out infinite;transform-box:fill-box;transform-origin:0 0}
  .flame{animation:l-flame 2.6s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 100%}
  .bob{animation:l-bob 6s ease-in-out infinite}
  .flow{animation:l-flow 11s ease-in-out infinite}
  .lift{animation:l-lift 8s ease-in-out infinite}
  .still *{animation-play-state:paused!important}
}
@media (prefers-reduced-motion:reduce){.scene-btn{display:none}}
@keyframes l-sway{0%,100%{transform:rotate(-1.6deg)}50%{transform:rotate(1.6deg)}}
@keyframes l-lit{0%,100%{opacity:calc(var(--lamp)*.86)}50%{opacity:var(--lamp)}}
@keyframes l-beam{0%,100%{opacity:calc(var(--beam)*.72)}50%{opacity:var(--beam)}}
@keyframes l-tail{0%,62%,100%{transform:rotate(0)}76%{transform:rotate(-11deg)}88%{transform:rotate(6deg)}}
@keyframes l-flap{0%,100%{transform:scaleX(1) skewY(0)}50%{transform:scaleX(1.12) skewY(1.6deg)}}
@keyframes l-flame{0%,100%{transform:scale(1,1)}40%{transform:scale(.94,1.08)}70%{transform:scale(1.04,.95)}}
@keyframes l-bob{0%,100%{transform:translate(0,0)}50%{transform:translate(-8px,3px)}}
@keyframes l-flow{0%,100%{transform:translate(-9px,0)}50%{transform:translate(9px,0)}}
@keyframes l-lift{0%,100%{transform:translate(0,0)}50%{transform:translate(9px,-8px)}}
"""

# Terms and Privacy (scripts/legal-pages.mjs --css /legal.css): the same look for the two pages this file does not write.
# Those pages carry no theme toggle, so they follow the device.
LEGAL_CSS = '''/* Written by scripts/build-site.py: edit that, never this file. Terms and Privacy; the pictures are scripts/reading_room.py's. */
@import url("https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600&family=Newsreader:opsz,wght@6..72,600&display=swap");
:root{color-scheme:light dark;--page:#fcfbfe;--card:#ffffff;--ink:#16141c;--dim:#55515f;--line:#e2deea;--band:#fdeccb;--band-ink:#5a3c05;--link:#5f4596;--foot:#2a1f45;--terms:url(/art/terms-day.svg);--privacy:url(/art/privacy-day.svg)}
@media (prefers-color-scheme:dark){:root{--page:#0f0e14;--card:#1b1924;--ink:#f3f1f7;--dim:#b3aebe;--line:#35323f;--band:#45361f;--band-ink:#ffe0a3;--link:#c4b0ea;--foot:#130e22;--terms:url(/art/terms-night.svg);--privacy:url(/art/privacy-night.svg)}}
*{box-sizing:border-box}
body{margin:0;background:var(--page);color:var(--ink);font:16px/1.7 "IBM Plex Sans",system-ui,sans-serif;border-bottom:56px solid var(--foot);min-height:100vh}
main{max-width:1360px;margin:0 auto;padding:12px clamp(8px,3vw,40px) 72px}
main>*{max-width:632px;margin-left:auto;margin-right:auto}
main>:not(.crumb){width:calc(100% - 32px)}
.crumb{max-width:none;margin:0 0 12px;font-weight:600}
.crumb::after{content:"";display:block;height:230px;margin-top:12px;border-radius:32px;background:var(--terms) center/cover;will-change:transform}
:root:has(link[rel="canonical"][href$="/privacy/"]) .crumb::after{background-image:var(--privacy)}
.crumb a{display:flex;align-items:center;min-height:64px;padding:0 22px;border-radius:28px;background:var(--card);color:var(--ink);text-decoration:none;box-shadow:0 0 0 1px var(--line)}
.draft-band{margin-top:36px;margin-bottom:10px;padding:14px 20px;border-radius:20px;background:var(--band);color:var(--band-ink);font-size:14px;line-height:1.5}
.ai-line,.legal-versions{color:var(--dim);font-size:14px}
h1,h2,h3{font-family:"Newsreader",Georgia,serif;font-weight:600;letter-spacing:-.01em;line-height:1.2}
h1{font-size:40px;letter-spacing:-.02em;margin:28px 0 14px} h2{font-size:28px;margin:48px 0 12px} h3{font-size:20px;margin:28px 0 8px}
a{color:var(--link);text-underline-offset:3px} li{margin:6px 0} code{font-size:.92em;overflow-wrap:anywhere} p,li{overflow-wrap:break-word}
table{width:100%;border-collapse:collapse;margin:18px 0;font-size:15px} th,td{border:1px solid var(--line);padding:10px;text-align:left;vertical-align:top}
.legal-versions{margin-top:48px;padding-top:18px;border-top:1px solid var(--line)} .legal-versions a{display:inline-block;padding:6px 0}
@media (max-width:560px){table,thead,tbody,tr,th,td{display:block} thead{display:none} td{border-width:0 0 1px} tr{border:1px solid var(--line);border-radius:16px;margin:0 0 12px;overflow:hidden}}
@media (min-width:640px){.crumb::after{height:340px;border-radius:40px}}
@media (min-width:1040px){.crumb::after{height:420px}}
'''

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;'
         '0,6..72,600;1,6..72,400&family=IBM+Plex+Sans:wght@400;600&family=IBM+Plex+Mono:wght@400&display=swap">')
# The Khmer page adds a Khmer face for each Latin one (Noto, OFL); the English page loads none (its one Khmer word, the
# toggle's ខ្មែរ, falls back to the system's Khmer face).
FONTS_KM = FONTS.replace("&display=swap", "&family=Noto+Sans+Khmer:wght@400;600&family=Noto+Serif+Khmer:wght@400;600"
                                          "&display=swap")
assert FONTS_KM != FONTS


# ================================================================== the covers (copied verbatim from demo/, 2026-11-26)
# ================================================================== the library's one source
# Five books shaped Thon Ly; beside each is the book he gives forward (founder, 2026-10-15). In the order he received
# them, which is also the elements' order: Air (at twelve) · Earth · Water · Fire · Space.
# ⛔ NAMED, NEVER PENDING (founder 2026-10-15, "Named, never pending"): a book not yet written is described by what it
# IS — no status, no date, no "coming soon". The one date on the page is Two Singularities' first edition, a fact.
# ⛔ Never the place he lives, never the person who handed him a book, never a model's name. Third person (his ruling).
GLYPHS = {   # line geometry in the cover's language; 24×24, currentColor
    "Air": '<path d="M12 4 L20.5 19 H3.5 Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>'
           '<path d="M6.6 13.6 H17.4" stroke="currentColor" stroke-width="1.5"/>',
    "Earth": '<path d="M3.5 5 H20.5 L12 20 Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>'
             '<path d="M6.6 10.4 H17.4" stroke="currentColor" stroke-width="1.5"/>',
    "Water": '<path d="M3.5 5 H20.5 L12 20 Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>',
    "Fire": '<path d="M12 4 L20.5 19 H3.5 Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>',
    "Space": '<circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="1.5"/>'
             '<circle cx="12" cy="12" r="1.6" fill="currentColor"/>',
}


def placeholder(lang):
    """The label under every cover: the art is a placeholder, and the page says so in its own language."""
    if lang == "en":
        return ('<text x="175" y="476" text-anchor="middle" fill="#6f6b78" font-family="IBM Plex Mono,monospace" '
                'font-size="9" letter-spacing="1.5">[ PLACEHOLDER ART ]</text>')
    return ('<text x="175" y="476" text-anchor="middle" fill="#6f6b78" '
            'font-family="Noto Sans Khmer,Khmer Sangam MN,Khmer MN,sans-serif" font-size="11">%s</text>'
            % W["placeholder"][lang])


KM_SERIF = "Noto Serif Khmer,Khmer Sangam MN,Khmer MN,serif"
KM_SANS = "Noto Sans Khmer,Khmer Sangam MN,Khmer MN,sans-serif"


def cover(lang, width=350):
    """Two Singularities' drawn cover — a bright ringed light above, a small warm light rising on a horizon. [PLACEHOLDER
    ART] Its title and edition are drawn in the page's language (founder 2026-11-26: "translate the titles too")."""
    ts = LIBRARY[-1]
    if lang == "km":
        title = ('<text x="175" y="%d" text-anchor="middle" fill="#f3f1f7" font-family="%s" font-size="%d">%s</text>'
                 % (ts["km"]["cover"][0][0], KM_SERIF, ts["km"]["cover"][0][1], ts["km"]["cover"][0][2]))
        edition = ('<text x="175" y="448" text-anchor="middle" fill="#a29eab" font-family="%s" font-size="12">%s</text>'
                   % (KM_SANS, ts["km"]["edition"]))
    else:
        title = ('<text x="175" y="410" text-anchor="middle" fill="#f3f1f7" '
                 'font-family="Newsreader,Georgia,serif" font-size="34">Two Singularities</text>')
        edition = ('<text x="175" y="440" text-anchor="middle" fill="#a29eab" '
                   'font-family="IBM Plex Mono,monospace" font-size="11" letter-spacing="2">EDITION 2028</text>')
    return ('<svg class="cover" viewBox="0 0 350 490" width="%d" height="%d" role="img" '
            'aria-label="%s">'
            '<rect width="350" height="490" fill="#14112a"/>'
            '<rect y="330" width="350" height="160" fill="#1b1733"/>'
            '<circle cx="175" cy="170" r="96" fill="none" stroke="#b9a3e3" stroke-opacity=".18"/>'
            '<circle cx="175" cy="170" r="64" fill="none" stroke="#b9a3e3" stroke-opacity=".3"/>'
            '<circle cx="175" cy="170" r="30" fill="#d6c9f0"/>'
            '<circle cx="175" cy="330" r="10" fill="#f2c46d"/>'
            '<circle cx="175" cy="330" r="22" fill="#f2c46d" fill-opacity=".18"/>'
            '<line x1="0" y1="330" x2="350" y2="330" stroke="#f2c46d" stroke-opacity=".35"/>'
            '%s%s%s</svg>') % (width, int(width * 1.4), W["cover"][lang].format(title=words(ts, lang)["title"]), title, edition,
                               placeholder(lang))


def _cover_frame(art, title_lines, label, width, lang):
    """A cover in the language of Two Singularities': dark ground, a horizon band, lavender and gold light. [PLACEHOLDER ART]"""
    face = KM_SERIF if lang == "km" else "Newsreader,Georgia,serif"
    t = "".join('<text x="175" y="%d" text-anchor="middle" fill="#f3f1f7" font-family="%s" '
                'font-size="%d">%s</text>' % (y, face, size, line) for (y, size, line) in title_lines)
    return ('<svg class="bookcover" viewBox="0 0 350 490" width="%d" height="%d" role="img" aria-label="%s">'
            '<rect width="350" height="490" fill="#14112a"/>'
            '<rect y="330" width="350" height="160" fill="#1b1733"/>%s%s%s</svg>'
            ) % (width, int(width * 1.4), W["cover"][lang].format(title=label), art, t, placeholder(lang))


def _calculus_art():
    """Air: a curve, and the moments it is made of — discrete lights along a faint continuous line."""
    import math
    pts = [(38 + i * 274 / 16, 238 - 132 * math.sin(math.pi * i / 16)) for i in range(17)]
    curve = "M" + " L".join("%.1f %.1f" % p for p in [(38 + i * 274 / 64, 238 - 132 * math.sin(math.pi * i / 64)) for i in range(65)])
    dots = "".join('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s"/>' % (x, y, "4.2" if i == 8 else "2.6",
                   "#f2c46d" if i == 8 else "#d6c9f0") for i, (x, y) in enumerate(pts))
    return ('<path d="%s" fill="none" stroke="#b9a3e3" stroke-opacity=".22" stroke-width="1.2"/>%s'
            '<line x1="0" y1="330" x2="350" y2="330" stroke="#b9a3e3" stroke-opacity=".18"/>' % (curve, dots))


def _river_art():
    """Earth: the Tonlé Sap, the river that reverses — one water, two directions."""
    def wave(y, amp):
        return "M-10 %d C 60 %d, 120 %d, 175 %d S 290 %d, 360 %d" % (y, y - amp, y + amp, y, y - amp, y)
    return ('<path d="%s" fill="none" stroke="#b9a3e3" stroke-opacity=".35" stroke-width="1.4"/>'
            '<path d="%s" fill="none" stroke="#b9a3e3" stroke-opacity=".22" stroke-width="1.4"/>'
            '<path d="%s" fill="none" stroke="#b9a3e3" stroke-opacity=".35" stroke-width="1.4"/>'
            '<path d="M232 150 l14 -7 l-14 -7" fill="none" stroke="#f2c46d" stroke-width="2" stroke-linecap="round"/>'
            '<path d="M118 246 l-14 -7 l14 -7" fill="none" stroke="#d6c9f0" stroke-width="2" stroke-linecap="round"/>'
            '<circle cx="270" cy="72" r="13" fill="#d6c9f0" fill-opacity=".85"/>'
            '<line x1="0" y1="330" x2="350" y2="330" stroke="#b9a3e3" stroke-opacity=".18"/>'
            % (wave(150, 26), wave(194, 22), wave(239, 26)))


def _chart_art():
    """Water: a zodiac wheel with the Sun and Moon of 7 January 1985, opposite. ⛔ No houses and no ascendant:
    those would publish the hour of birth, which is not public."""
    import math
    cx, cy, r1, r2 = 175, 178, 104, 80
    ticks = "".join('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#b9a3e3" stroke-opacity=".35"/>'
                    % (cx + r2 * math.cos(math.radians(a)), cy - r2 * math.sin(math.radians(a)),
                       cx + r1 * math.cos(math.radians(a)), cy - r1 * math.sin(math.radians(a))) for a in range(0, 360, 30))
    def at(lon, r):   # Aries 0° at the left, counter-clockwise, as a chart is drawn
        a = math.radians(180 + lon)
        return cx + r * math.cos(a), cy - r * math.sin(a)
    sx, sy = at(286, 92)    # the Sun, 16° Capricorn
    mx, my = at(109, 92)    # the Moon, 19° Cancer
    return ('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#b9a3e3" stroke-opacity=".3"/>'
            '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#b9a3e3" stroke-opacity=".3"/>%s'
            '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#f2c46d" stroke-opacity=".35" stroke-dasharray="3 5"/>'
            '<circle cx="%.1f" cy="%.1f" r="9" fill="#f2c46d"/><circle cx="%.1f" cy="%.1f" r="9" fill="#d6c9f0"/>'
            '<circle cx="%.1f" cy="%.1f" r="9" fill="#14112a" transform="translate(4 -3)"/>'
            % (cx, cy, r1, cx, cy, r2, ticks, sx, sy, mx, my, sx, sy, mx, my, mx, my))


def _wheel_art():
    """Fire: the wheel of the Dhamma, drawn as a circuit — eight spokes as traces, a pad at each rim."""
    import math
    cx, cy = 175, 176
    spokes = ""
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        x1, y1 = cx + 22 * math.cos(a), cy - 22 * math.sin(a)
        x2, y2 = cx + 90 * math.cos(a), cy - 90 * math.sin(a)
        vx, vy = cx + 56 * math.cos(a), cy - 56 * math.sin(a)
        spokes += ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#b9a3e3" stroke-opacity=".55" stroke-width="1.6"/>'
                   '<circle cx="%.1f" cy="%.1f" r="3" fill="none" stroke="#d6c9f0" stroke-width="1.2"/>'
                   '<rect x="%.1f" y="%.1f" width="9" height="9" rx="1.5" fill="#d6c9f0"/>'
                   % (x1, y1, x2, y2, vx, vy, x2 - 4.5, y2 - 4.5))
    return ('<circle cx="%d" cy="%d" r="104" fill="none" stroke="#b9a3e3" stroke-opacity=".22"/>%s'
            '<rect x="%d" y="%d" width="34" height="34" rx="4" fill="#1b1733" stroke="#d6c9f0" stroke-width="1.4"/>'
            '<circle cx="%d" cy="%d" r="7" fill="#f2c46d"/>'
            '<line x1="0" y1="330" x2="350" y2="330" stroke="#b9a3e3" stroke-opacity=".18"/>'
            % (cx, cy, spokes, cx - 17, cy - 17, cx, cy))


def book_cover(key, lang, width=350):
    """The cover for one given book. [PLACEHOLDER ART] — drawn to sit on one shelf, never a final design."""
    if key == "Space":
        return cover(lang, width).replace('class="cover"', 'class="bookcover"', 1)
    art, lines, label = {
        "Air": (_calculus_art(), [(392, 31, "The Calculus"), (428, 31, "of Moments")], "The Calculus of Moments"),
        "Earth": (_river_art(), [(392, 31, "The River"), (428, 31, "That Reverses")], "The River That Reverses"),
        "Water": (_chart_art(), [(392, 31, "The Seventh"), (428, 31, "of January")], "The Seventh of January"),
        "Fire": (_wheel_art(), [(410, 34, "Silicon Simile")], "Silicon Simile"),
    }[key]
    if lang == "km":
        b = next(x for x in LIBRARY if x["el"] == key)
        lines, label = b["km"]["cover"], b["km"]["title"]
    return _cover_frame(art, lines, label, width, lang)


def glyph(el, size=22):
    return ('<svg width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (size, size, GLYPHS[el]))


# ================================================================== the page
RECORD = "https://github.com/thonly/%s"
SITE = "https://book.thonly.org"
PATH = {"en": "/", "km": "/km/"}
PORTRAIT = "/thonly.jpg"   # register M-0001; moved from /demo/thonly.jpg with the drawings' departure (2026-11-26)


def words(b, lang):
    """A book's fields in one language. The title is the same in both (the books are English editions)."""
    return b if lang == "en" else dict(b, **b["km"])


# Kept on one line wherever the page SHOWS them (never in an attribute, the head or the markup): his name, and a word
# ending in the repetition sign ៗ, which Safari (iOS 17 and 26) breaks BEFORE, leaving ៗ at the start of a line —
# Chrome does not, so only the /safari run shows it (2026-11-26; the span seen holding on iOS 17.0 and 26.5).
KEEP_TOGETHER = (NAME_KM, "នីមួយៗ", "Thon Ly")


def nw(s):
    for k in KEEP_TOGETHER:
        s = s.replace(k, '<span class="nw">%s</span>' % k)
    return s


def share_button(lang):
    return ('<button class="share" id="share" type="button" aria-label="%s">'
            '<svg width="15" height="15" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7.5 7.5 12 3l4.5 4.5" '
            'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M8 11H6.5A1.5 1.5 0 0 0 5 12.5v7A1.5 1.5 0 0 0 6.5 21h11a1.5 1.5 0 0 0 1.5-1.5v-7A1.5 1.5 0 0 0 17.5 11H16" '
            'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><span>%s</span></button>'
            % (W["share_aria"][lang], W["share"][lang]))


def library_head(lang):
    """The front: the reading room, the words on its wall, and the button that stops it."""
    return ('<div class="front"><div class="say"><img class="lib-portrait" src="%s" alt="%s" width="104" height="104">'
            '<h1 class="lib-h1">%s</h1><p class="lib-lede">%s</p></div>%s'
            '<button class="scene-btn" type="button" data-scene data-pause="%s" data-play="%s">%s</button></div>'
            % (PORTRAIT, W["portrait_alt"][lang], W["h1"][lang], nw(W["lede"][lang]), ROOM.scene(),
               W["pause"][lang], W["play"][lang], W["pause"][lang]))


ARROW = ('<svg width="26" height="26" viewBox="0 0 24 24"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="currentColor" '
         'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def library_html(lang):
    """The five pairs. Each card links to its book's public record (the timestamped repo), and every link SAYS what it
    opens. Each title is in the page's language (founder 2026-11-26: "translate the titles too")."""
    out = []
    for b in LIBRARY:
        t = words(b, lang)
        sub = '<p class="sub">%s</p>' % nw(t["sub"]) if t.get("sub") else ""
        when = '<p class="when">%s</p>' % nw(t["when"]) if t.get("when") else ""
        h2 = '<h2>%s</h2>' % nw(t["title"])
        inner = ('%s<div class="givetext"><span class="lab">%s</span>%s%s<p class="what">%s</p>%s<p class="by">%s</p>'
                 % (book_cover(b["el"], lang, 172), W["given"][lang], h2, sub, nw(t["what"]), when, nw(t["by"])))
        give = ('<a class="give" href="%s">%s<span class="go">%s &rarr;</span></div></a>'
                % (RECORD % b["repo"], inner, W["read_record"][lang]))
        out.append('<section class="pair"><div class="recv">%s<div class="txt"><div class="el">%s<span>%s</span></div>'
                   '<span class="lab">%s</span><b>%s</b><span class="note">%s</span></div></div>'
                   '<span class="fwd" aria-hidden="true">%s</span>%s</section>'
                   % (ROOM.SPOT[b["el"]](), glyph(b["el"]), EL[b["el"]][lang], W["received"][lang], nw(t["received"]), nw(t["note"]), ARROW, give))
    return "\n".join(out)


def foot_tools(lang):
    """The footer's two toggles. The language link of THIS page is current; Auto is pressed until the script reads a
    stored theme. Each language's own name is in its own script (EN · ខ្មែរ), the same on both pages."""
    cur = lambda l: ' aria-current="true"' if l == lang else ""
    themes = "".join('<button type="button" data-theme-choice="%s" aria-pressed="%s">%s</button>'
                     % (c, "true" if c == "auto" else "false", W[c][lang]) for c in ("auto", "light", "dark"))
    return ('<div class="foot-tools"><nav class="seg" aria-label="%s">'
            '<a href="/" hreflang="en" lang="en" data-lang="en"%s>EN</a>'
            '<a href="/km/" hreflang="km" lang="km" data-lang="km"%s>ខ្មែរ</a></nav>'
            '<div class="seg" role="group" aria-label="%s">%s</div></div>'
            % (W["lang_aria"][lang], cur("en"), cur("km"), W["theme_aria"][lang], themes))


# Before first paint: the stored theme, and on "/" only the reader's language — stored choice → the browser's language →
# the Phnom Penh time zone as the last tiebreak (a Khmer reader in Long Beach has a Pacific time zone). Only the root
# redirects, so a crawler (English, no storage) sees both pages as written, and a page opened by link is never
# overridden. Storage can be blocked; the page reads the same without it.
HEAD_JS = """<script>
(function () {
  var get = function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } };
  var t = get("book-theme");
  if (t === "light" || t === "dark") document.documentElement.setAttribute("data-theme", t);
  if (location.pathname !== "/" && location.pathname !== "/index.html") return;
  var s = get("book-lang"), l = (navigator.language || "").toLowerCase(), z = "";
  try { z = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (e) { /* unknown */ }
  if (s === "km" || (!s && l.indexOf("km") === 0) || (!s && (l === "" || l.indexOf("en") === 0) && z === "Asia/Phnom_Penh"))
    location.replace("/km/" + location.search + location.hash);
})();
</script>
"""

# The share button: the system share sheet where there is one (phones); otherwise the link is copied and the page says
# so once. ⛔ Never a dialog (alert/prompt) — if copying is refused too, the link itself is shown to copy by hand.
# Then the two toggles: the language link stores the reader's choice; the theme buttons set or clear the override.
BODY_JS = """
(function () {
  var b = document.getElementById('share'), said = document.getElementById('share-said');
  if (!b || !said) return;
  function tell(t) { said.textContent = t; setTimeout(function () { if (said.textContent === t) said.textContent = ''; }, 2600); }
  b.addEventListener('click', function () {
    var c = document.querySelector('link[rel=canonical]'), url = c ? c.href : location.href;
    if (navigator.share) { navigator.share({ title: %(title)s, url: url }).catch(function () {}); return; }
    var shown = function () { said.textContent = %(copy_this)s + url; };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(function () { tell(%(copied)s); }, shown);
    } else { shown(); }
  });
})();
(function () {
  var get = function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } };
  var put = function (k, v) { try { localStorage.setItem(k, v); } catch (e) { /* blocked: the page still works */ } };
  var del = function (k) { try { localStorage.removeItem(k); } catch (e) { /* blocked */ } };
  document.querySelectorAll('a[data-lang]').forEach(function (a) {
    a.addEventListener('click', function () { put('book-lang', a.getAttribute('data-lang') || 'en'); });
  });
  var root = document.documentElement;
  function paint(c) {
    if (c === 'light' || c === 'dark') root.setAttribute('data-theme', c); else root.removeAttribute('data-theme');
    document.querySelectorAll('[data-theme-choice]').forEach(function (x) {
      x.setAttribute('aria-pressed', String(x.getAttribute('data-theme-choice') === c));
    });
  }
  var saved = get('book-theme');
  paint(saved === 'light' || saved === 'dark' ? saved : 'auto');
  document.querySelectorAll('[data-theme-choice]').forEach(function (x) {
    x.addEventListener('click', function () {
      var c = x.getAttribute('data-theme-choice') || 'auto';
      if (c === 'auto') del('book-theme'); else put('book-theme', c);
      paint(c);
    });
  });
})();
// The drawings move by themselves, rest when out of sight, and the one button stops them all. Nothing is stored or sent.
(function () {
  var page = document.documentElement, b = document.querySelector('[data-scene]'), paused = false;
  if (!b) return;
  b.addEventListener('click', function () {
    paused = !paused;
    page.classList.toggle('still', paused);
    b.textContent = b.getAttribute(paused ? 'data-play' : 'data-pause');
  });
  if (!('IntersectionObserver' in window)) return;
  var seen = new IntersectionObserver(function (es) {
    es.forEach(function (x) { x.target.classList.toggle('still', !x.isIntersecting); });
  });
  document.querySelectorAll('.front, .recv, .end').forEach(function (x) { seen.observe(x); });
})();
"""

PAGE = """<!doctype html>
<html lang="%(lang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
%(draftnote)s%(headjs)s<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta property="og:type" content="website">
<meta property="og:site_name" content="%(title)s">
<meta property="og:url" content="%(url)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:locale" content="%(locale)s">
<meta property="og:locale:alternate" content="%(locale_alt)s">
<meta property="og:image" content="https://book.thonly.org/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="%(og_alt)s">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#6b4fa0">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="canonical" href="%(url)s">
<link rel="alternate" hreflang="en" href="https://book.thonly.org/">
<link rel="alternate" hreflang="km" href="https://book.thonly.org/km/">
<link rel="alternate" hreflang="x-default" href="https://book.thonly.org/">
%(jsonld)s%(fonts)s
<style>%(css)s</style>
</head>
<body>
<div class="wrap">
<header class="bar"><div class="sheet"><div class="top"><a class="home" href="%(home)s"><svg class="body-logo" viewBox="3 7 92 84" aria-hidden="true"><g class="logo-l"><g fill="#0c8fd0"><circle cx="26.5" cy="16.5" r="7.5"/><circle cx="60" cy="16.5" r="7.5"/><circle cx="88" cy="16.5" r="7.5"/></g><path fill="none" stroke="#0c8fd0" stroke-width="9.5" stroke-linecap="round" stroke-linejoin="round" d="M9 36H44M26.5 36V85M60 36V85M88 36V85M60 57H88"/></g><g class="logo-d"><g fill="#38bdf8"><circle cx="26.5" cy="16.5" r="7.5"/><circle cx="60" cy="16.5" r="7.5"/><circle cx="88" cy="16.5" r="7.5"/></g><path fill="none" stroke="#38bdf8" stroke-width="9.5" stroke-linecap="round" stroke-linejoin="round" d="M9 36H44M26.5 36V85M60 36V85M88 36V85M60 57H88"/></g></svg><span>%(site)s</span></a>%(share)s</div></div>
<p class="share-said" id="share-said" aria-live="polite"></p></header>
<main class="lib">
%(head)s
<div class="pairs">
%(pairs)s
</div>
</main>
</div>
<div class="end">
%(garden)s
<div class="low"><div class="wrap"><footer class="foot"><p class="foot-line">%(foot)s</p>%(tools)s%(draftmark)s</footer></div></div>
</div>
<script>%(script)s</script>
</body>
</html>
"""


# ================================================================== what a machine reads
PAGES = ["/", "/km/"]   # every public route, for the sitemap — ⛔ never /demo/ (unlisted); add each page as it ships
THON = {"@type": "Person", "@id": "https://thonly.org/#person", "name": "Thon Ly", "url": "https://thonly.org/"}
MA = {"@type": "Person", "name": "Miss Aquarius", "url": "https://missaquarius.org/"}   # as thonly.org's JSON-LD types her
BYLINE = "^(Written|Compiled) by Miss Aquarius℠? · Foreword by Thon Ly$"


def plain(s):
    return html.unescape(s)


def credits(b):
    """Who did what, read from the card's own byline, so the markup can never disagree with the page. A line in
    any other shape stops the build: a guessed role in the markup is worse than none."""
    import re
    by = plain(b["by"])
    m = re.match(BYLINE, by)
    if not m:
        sys.exit("build-library: %s's byline %r has no known shape — teach credits() the new role" % (b["title"], by))
    foreword = {"@type": "Role", "roleName": "foreword", "contributor": THON}
    if m.group(1) == "Written":
        return by, {"author": MA, "contributor": foreword}
    return by, {"contributor": [{"@type": "Role", "roleName": "compiler", "contributor": MA}, foreword]}


def book_ld(b, lang="en"):
    """A book as schema.org reads it. Its name is its English one on both pages (the book is an English edition); the
    Khmer page adds the Khmer title as alternateName."""
    by, who = credits(b)
    d = {"@type": "Book", "name": plain(b["title"]), "alternativeHeadline": plain(b["sub"]),
         "description": " ".join(plain(x) for x in (b["what"], b.get("when")) if x)}
    if lang == "km":
        d["alternateName"] = plain(b["km"]["title"])
    d.update(who)
    d.update({"creditText": by, "inLanguage": "en", "isAccessibleForFree": True,
              "subjectOf": {"@type": "CreativeWork", "name": "The public record of " + plain(b["title"]),
                            "url": RECORD % b["repo"]}})
    return d


def jsonld(lang):
    """schema.org for one page: the page and its list in that page's language, the order received, and each given book
    with its credits and its record. ⛔ No publication status or date on a book (named, never pending)."""
    items = []
    for i, b in enumerate(LIBRARY, 1):
        t = words(b, lang)
        items.append({"@type": "ListItem", "position": i, "name": EL[b["el"]][lang],
                      "description": W["ld_item"][lang].format(received=plain(t["received"]), note=plain(t["note"]),
                                                                title=plain(t["title"])),
                      "item": book_ld(b, lang)})
    url = SITE + PATH[lang]
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "@id": url + "#library", "url": url,
          "name": plain(W["site"][lang]), "description": plain(W["desc"][lang]), "inLanguage": lang,
          "isAccessibleForFree": True,
          "mainEntity": {"@type": "ItemList", "name": W["h1"][lang], "numberOfItems": len(items),
                         "itemListOrder": "https://schema.org/ItemListOrderAscending", "itemListElement": items}}
    body = json.dumps(ld, ensure_ascii=False, indent=1).replace("</", "<\\/")
    return '<script type="application/ld+json">\n%s\n</script>\n' % body


# The AI companies' crawlers, kept out of /demo/ BY NAME (founder 2026-10-15): the drawings' quotes are sample text
# attributed to the seats — words no model said — and these crawlers feed the models and build the search the seats use.
# Since 2026-11-26 /demo/ holds only redirects to demo.thonly.org/book/, whose own robots.txt carries the same rule; the
# group stays here so the old addresses send them nowhere. ⚠️ A request, not a wall: the drawings are still public there.
AI_CRAWLERS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "anthropic-ai",
               "Google-Extended", "Applebot-Extended", "PerplexityBot", "Perplexity-User", "CCBot", "Bytespider",
               "meta-externalagent", "Amazonbot", "cohere-ai", "MistralAI-User", "DuckAssistBot"]

ROBOTS = """# The AI companies' crawlers, by name: kept out of /demo/ (it redirects to drawings whose quotes are sample text, never
# what a model said; their new host keeps them out too) and nothing else.
# A crawler named in a group follows that group alone.
%(ai)s
Disallow: /demo/

# Everyone else, the link-preview crawlers included. ⛔ Never a Disallow in this group: it would also stop link
# previews, and Facebook caches a robots file for about a day. /demo/'s redirect pages carry a robots noindex.
User-agent: *
Allow: /

Sitemap: %(site)s/sitemap.xml

# Not a robots.txt directive (crawlers ignore unknown lines); this is where an agent looks first.
#   llms.txt: %(site)s/llms.txt   (the five books in plain text, each with its record)
""" % dict(site=SITE, ai="\n".join("User-agent: " + a for a in AI_CRAWLERS))


def sitemap():
    locs = "".join("  <url><loc>%s%s</loc></url>\n" % (SITE, p) for p in PAGES)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % locs)


def llms_txt():
    L = ["# Books by Thon Ly", "", "> " + plain(W["desc"]["en"]), "",
         "The library at %s/. Each book below links to its public record, a repository on GitHub. The site is static "
         "HTML; %s/sitemap.xml lists every public page." % (SITE, SITE), "", "## The five books", ""]
    for b in LIBRARY:
        by, _ = credits(b)
        what = " ".join(plain(x) for x in (b["what"], b.get("when")) if x)
        L.append("- [%s](%s): %s. %s %s. Received beside it (%s): %s. %s"
                 % (plain(b["title"]), RECORD % b["repo"], plain(b["sub"]), what, by, b["el"],
                    plain(b["received"]), plain(b["note"])))
    L += ["", "## Optional", "",
          "- [The library page](%s/): the same five books, with their covers" % SITE,
          "- [The library page in Khmer](%s/km/): the same page in Khmer, a draft translation awaiting a native reader"
          % SITE,
          "- [Thon Ly](https://thonly.org/): the author's site", ""]
    return "\n".join(L)


def render(lang):
    j = lambda k: json.dumps(plain(W[k][lang]), ensure_ascii=False)
    km = lang == "km"
    return PAGE % dict(
        lang=lang, title=W["site"][lang], site=nw(W["site"][lang]), desc=W["desc"][lang], url=SITE + PATH[lang], home=PATH[lang],
        locale="km_KH" if km else "en_US", locale_alt="en_US" if km else "km_KH", og_alt=W["og_alt"][lang],
        draftnote=("<!-- Khmer: OUR DRAFT of /index.html, awaiting a native reader (/khmer-review). Translated %s. "
                   "Written by scripts/build-site.py: edit that, never this file. -->\n" % TRANSLATED) if km else "",
        headjs=HEAD_JS, jsonld=jsonld(lang), fonts=FONTS_KM if km else FONTS, css=CSS, garden=ROOM.foot(),
        share=share_button(lang), head=library_head(lang), pairs=library_html(lang),
        foot=W["foot"][lang], tools=foot_tools(lang),
        draftmark='<p class="km-draft" lang="km">%s</p>' % DRAFT_KM if km else "",
        script=BODY_JS % dict(title=j("site"), copy_this=j("copy_this"), copied=j("copied")))


def outputs():
    apply_reviewed()
    check_words()
    return {"index.html": render("en"), "km/index.html": render("km"), "robots.txt": ROBOTS, "sitemap.xml": sitemap(),
            "llms.txt": llms_txt(), "legal.css": LEGAL_CSS, **ROOM.files()}


if __name__ == "__main__":
    stale = []
    for name, text in outputs().items():
        path = os.path.join(ROOT, name)
        if "--check" in sys.argv:
            cur = io.open(path, encoding="utf-8").read() if os.path.exists(path) else None
            if cur != text:
                stale.append(name)
            continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        io.open(path, "w", encoding="utf-8").write(text)
        print("wrote %s" % name)
    if "--check" in sys.argv:
        print("build-site: %s" % ("STALE (run python3 scripts/build-site.py): " + ", ".join(stale) if stale
                                  else "current (every file is what this script writes)"))
        sys.exit(1 if stale else 0)
