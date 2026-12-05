"""Builds the per-app document pages for bobbmannproductions.com (2026-12-04).
Run: python3 build.py /home/claude/bobbmannproductions-site
Each app gets /apps/<slug>/ (hub), privacy.html, terms.html. Edit APPS below and re-run."""
import sys, os, html

SITE = sys.argv[1]
EFFECTIVE = "December 4, 2026"
OWNER = "Bobbmann Productions LLC"
PLACE = "Richardson, Texas, USA"
EMAIL = "bobby@bobbmann.com"

CSS = """:root{color-scheme:dark;--bg:#0b0c10;--panel:#14161c;--ink:#eef0f4;--mute:#a3a9b5;--blue:#2457e6;--red:#c8162b;--silver:#cfd4dc}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 Inter,system-ui,sans-serif}
header{display:flex;align-items:center;gap:12px;padding:16px 22px;border-bottom:1px solid #222631}
header img{width:34px;height:34px;border-radius:50%}header a{color:var(--ink);text-decoration:none;font-weight:600}
main{max-width:820px;margin:0 auto;padding:28px 22px 60px}
h1{font-family:'Cormorant Garamond',serif;font-size:2.4rem;line-height:1.1;margin:.2em 0 .1em}
h2{font-size:1.15rem;margin:1.8em 0 .4em;color:var(--silver)}
.mute{color:var(--mute)}a{color:#7aa2ff}
.app{display:flex;align-items:center;gap:16px;margin-bottom:8px}.app img{width:64px;height:64px;border-radius:16px;background:var(--panel)}
.app .dot{width:64px;height:64px;border-radius:16px;display:grid;place-items:center;font-size:30px;background:var(--panel)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-top:22px}
.card{display:block;background:var(--panel);border:1px solid #232733;border-radius:16px;padding:18px;color:var(--ink);text-decoration:none}
.card:hover{border-color:var(--blue)}.card .ic{font-size:28px}.card b{display:block;margin:.3em 0 .1em}
.crumbs{font-size:.9rem;margin-bottom:10px}footer{border-top:1px solid #222631;padding:18px 22px;color:var(--mute);font-size:.85rem;text-align:center}
ul{padding-left:1.2em}li{margin:.25em 0}"""

def page(title, body, depth):
    up = "../" * depth
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | BobbMann Productions</title><link rel="icon" href="{up}icon.png">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><img src="{up}icon.png" alt=""><a href="{up}">BobbMann Productions</a></header>
<main>{body}</main>
<footer>© 2026 {OWNER} · {PLACE} · <a href="mailto:{EMAIL}">{EMAIL}</a></footer></body></html>"""

def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

# ---- the apps (facts only from what the apps actually do) ----
APPS = [
 dict(slug="zoned-in", name="Zoned In", icon="icons/zonedin.png", emoji="", url="https://zoned-in.pages.dev",
  what="Zoned In is a training app for coaches and athletes: workouts, heart-rate zones, a Garmin watch app, coach-athlete calls and progress tracking.",
  collect=[
   "<b>Account:</b> your name and email address, and your Google account name and email if you sign in with Google.",
   "<b>Training data you enter or import:</b> workouts, results, sets, reps and weights, notes, heart-rate and power thresholds, training zones, races and goals.",
   "<b>Watch data:</b> if you pair the Zoned In Garmin watch app, the workouts sent to it and the results it sends back (such as time, distance and heart rate).",
   "<b>Strava (optional):</b> if you connect Strava, the activities you allow Zoned In to read. You can disconnect at any time.",
   "<b>Calls:</b> voice and video calls between a coach and athlete are live and are not recorded. If the transcript is on, the words spoken are written down and a summary is saved to the coach's notes. The transcript can be turned off during any call.",
   "<b>Device basics:</b> app settings saved on your device so the app works offline."],
  use=["To show your workouts, results and progress to you and to your coach.",
   "To send workouts to your watch and bring results back.",
   "To keep your zoned in / zoned out streak and training history.",
   "To run calls and save call notes for the coach."],
  share=["<b>Your coach</b> (if you join one) can see your workouts, results, notes and call notes. If you are a coach, your athletes see what you assign them.",
   "<b>Service providers</b> that run the app: Supabase (database and sign-in), Cloudflare (hosting), Daily (call rooms), Google (sign-in, and speech-to-text in Chrome when the transcript is on), Strava and Garmin (only if you connect them).",
   "We do not sell your data and do not show ads."],
  extra=[("Health and fitness information", "Training data such as heart rate is personal. It is only used to run the app for you and your coach. It is not used for advertising and is not sold."),
         ("Young athletes", "Zoned In is not made for children under 13 to sign up on their own. A coach who adds an athlete under 18 must have a parent's or guardian's permission.")],
  terms_extra=["Zoned In gives training information, not medical advice. Check with a doctor before starting a new training program, and stop if you feel pain, dizziness or chest discomfort.",
   "Coaches are responsible for the workouts they assign."]),
 dict(slug="coachsplit", name="CoachSplit", icon="icons/coachsplit.svg", emoji="", url="https://coachsplit.live",
  what="CoachSplit is a coaching tool for timing splits and reviewing athletes, including video a coach records or imports.",
  collect=["<b>Account:</b> the coach's name and email address.",
   "<b>Athlete details the coach enters:</b> athlete names, times, splits and notes.",
   "<b>Video and photos</b> the coach records or imports for review.",
   "<b>Device basics:</b> settings saved on the device."],
  use=["To time and record splits, save results and let the coach review technique.",
   "To share results with the athlete or parent when the coach chooses to."],
  share=["Only with the coach who owns the account, and with people the coach chooses to share results with.",
   "Service providers that host the app and store its files.",
   "We do not sell data and do not show ads."],
  extra=[("Recording athletes", "Coaches must have permission to record the athletes they film, and a parent's or guardian's permission for anyone under 18.")],
  terms_extra=["Coaches are responsible for the people they record and for having permission to do so."]),
 dict(slug="watchmesurf", name="WatchMeSurf", icon="", emoji="🌊", url="https://watchmesurf.store",
  what="WatchMeSurf records surf sessions on the wave, cuts each ride into a short video, and lets riders find and buy their own clips.",
  collect=["<b>Video of surfers</b> recorded by a fixed camera at the wave during sessions. Recording runs only while the wave is on.",
   "<b>Names or nicknames</b> that visitors add to tag rides, and the \"this is me\" groupings that match look-alike rides.",
   "<b>Purchases:</b> payments are handled by Stripe. We receive the order details and email address needed to deliver your videos. We never see or store your full card number.",
   "<b>Basic site data:</b> settings saved in your browser, such as the rides you picked."],
  use=["To make ride clips, show previews and deliver the videos you buy.",
   "To group rides by person so riders can find themselves.",
   "Raw footage from the wave camera is kept for about a week and then deleted. Clips on the site show when they are about to go away."],
  share=["<b>Stripe</b> for payments and <b>Cloudflare</b> for hosting and video storage.",
   "Clips are visible on the site to people who have the site passcode (or the session's code). Downloads are only given after purchase.",
   "We do not sell data and do not show ads."],
  extra=[("Don't want to be on camera?", f"Email <a href='mailto:{EMAIL}'>{EMAIL}</a> with the date, time and a description (board or wetsuit color) and we will remove your rides. You can also remove a wrong name tag from a ride."),
         ("Facial matching", "Rides are grouped by how the surfer looks (board, wetsuit and overall look) to help you find yours. No names are attached unless someone adds a tag.")],
  terms_extra=["Videos you buy are for personal use (including posting to your own social media).",
   "Clips are novelty videos. Camera coverage isn't guaranteed for every ride."]),
 dict(slug="garmin-watch-apps", name="Garmin watch apps", icon="", emoji="⌚", url="",
  what="BobbMann's Garmin Connect IQ apps: <b>Swim Sync</b> (sets a Swimnerd pace clock to the watch's time), <b>Wrist DJ</b> (music controls on the watch with an Android companion) and the <b>Zoned In</b> watch app (runs Zoned In workouts).",
  collect=["<b>Swim Sync:</b> connects to the pace clock over Bluetooth to set its time. It does not collect or send any personal data.",
   "<b>Wrist DJ:</b> sends play, pause, skip and volume commands between the watch and the companion app on your phone. It does not store your music, listening history or contacts. If it shows weather, it uses the location your watch already provides for that.",
   "<b>Zoned In watch app:</b> after you pair it with a 6-digit code, it downloads your planned workouts and sends results (such as time, distance and heart rate) back to your Zoned In account. See the <a href='../zoned-in/privacy.html'>Zoned In privacy policy</a>."],
  use=["Only to make each app do its job on your watch."],
  share=["Swim Sync and Wrist DJ share nothing. The Zoned In watch app shares only with your Zoned In account (and your coach, if you have one).",
   "Garmin's own data handling is covered by Garmin's privacy policy."],
  extra=[],
  terms_extra=["These apps are provided as-is. Garmin is a trademark of Garmin Ltd. These apps are not made or endorsed by Garmin."]),
]

def hub(a):
    img = f"<img src='../../{a['icon']}' alt=''>" if a["icon"] else f"<div class='dot'>{a['emoji']}</div>"
    link = f"<p><a href='{a['url']}'>Open {html.escape(a['name'])} ↗</a></p>" if a["url"] else ""
    body = f"""<div class="crumbs"><a href="../">All apps</a> › {html.escape(a['name'])}</div>
<div class="app">{img}<div><h1>{html.escape(a['name'])}</h1><div class="mute">Documents and support</div></div></div>
<p>{a['what']}</p>{link}
<div class="cards">
<a class="card" href="privacy.html"><span class="ic">🔒</span><b>Privacy Policy</b><span class="mute">What we collect and why</span></a>
<a class="card" href="terms.html"><span class="ic">📄</span><b>Terms of Use</b><span class="mute">The rules for using the app</span></a>
<a class="card" href="privacy.html#delete"><span class="ic">🗑️</span><b>Delete my data</b><span class="mute">How to remove your account and data</span></a>
<a class="card" href="mailto:{EMAIL}?subject={html.escape(a['name'])}%20support"><span class="ic">✉️</span><b>Support</b><span class="mute">{EMAIL}</span></a>
</div>"""
    return page(a["name"] + " – Documents", body, 2)

def privacy(a):
    ex = "".join(f"<h2>{t}</h2><p>{p}</p>" for t, p in a["extra"])
    body = f"""<div class="crumbs"><a href="../">All apps</a> › <a href="./">{html.escape(a['name'])}</a> › Privacy</div>
<h1>{html.escape(a['name'])} Privacy Policy</h1><p class="mute">Effective {EFFECTIVE}</p>
<p>This policy explains what {html.escape(a['name'])} collects, how it is used and the choices you have. {html.escape(a['name'])} is run by {OWNER} ("we"), {PLACE}.</p>
<h2>What we collect</h2>{ul(a['collect'])}
<h2>How we use it</h2>{ul(a['use'])}
<h2>Who we share it with</h2>{ul(a['share'])}
{ex}
<h2>How we protect it</h2><p>Data is sent over encrypted connections (HTTPS) and stored with providers that use access controls. No system is perfectly secure, so please use a strong password and let us know if you think your account was misused.</p>
<h2 id="delete">Your choices and deleting your data</h2><p>You can ask to see, correct or delete your data at any time by emailing <a href="mailto:{EMAIL}?subject={html.escape(a['name'])}%20data%20request">{EMAIL}</a>. We will confirm the request comes from you and delete the data within 30 days, except where we must keep a record by law (for example, payment records).</p>
<h2>Changes</h2><p>If this policy changes, we'll update the date at the top and, for big changes, let users know in the app or by email.</p>
<h2>Contact</h2><p>{OWNER} · {PLACE} · <a href="mailto:{EMAIL}">{EMAIL}</a></p>"""
    return page(a["name"] + " – Privacy Policy", body, 2)

def terms(a):
    body = f"""<div class="crumbs"><a href="../">All apps</a> › <a href="./">{html.escape(a['name'])}</a> › Terms</div>
<h1>{html.escape(a['name'])} Terms of Use</h1><p class="mute">Effective {EFFECTIVE}</p>
<p>By using {html.escape(a['name'])} you agree to these terms. {html.escape(a['name'])} is run by {OWNER}, {PLACE}.</p>
<h2>Using the app</h2>{ul(["Use it lawfully and don't try to break, overload or get around its security.", "Keep your sign-in private. You are responsible for activity on your account.", "Only upload content you have the right to share."] + a['terms_extra'])}
<h2>Your content</h2><p>You own what you put into the app. You give us permission to store and display it only as needed to run the app for you.</p>
<h2>No warranty</h2><p>The app is provided "as is" without warranties of any kind. We work to keep it running but can't promise it will always be available or error-free.</p>
<h2>Limit of liability</h2><p>To the extent the law allows, {OWNER} is not liable for indirect or consequential losses from using the app.</p>
<h2>Ending use</h2><p>You can stop using the app at any time and ask us to delete your data (see the <a href="privacy.html#delete">Privacy Policy</a>). We may suspend accounts that break these terms.</p>
<h2>Changes and law</h2><p>We may update these terms and will change the date above when we do. These terms are governed by the laws of the State of Texas.</p>
<h2>Contact</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>"""
    return page(a["name"] + " – Terms of Use", body, 2)

def index():
    cards = ""
    for a in APPS:
        ic = f"<img src='../{a['icon']}' alt='' style='width:44px;height:44px;border-radius:12px'>" if a["icon"] else f"<span class='ic'>{a['emoji']}</span>"
        cards += f"<a class='card' href='{a['slug']}/'>{ic}<b>{html.escape(a['name'])}</b><span class='mute'>Privacy · Terms · Support</span></a>"
    body = f"<h1>App documents</h1><p class='mute'>Privacy policies, terms and support for each BobbMann app.</p><div class='cards'>{cards}</div>"
    return page("App documents", body, 1)

os.makedirs(f"{SITE}/apps", exist_ok=True)
open(f"{SITE}/apps/index.html", "w").write(index())
for a in APPS:
    d = f"{SITE}/apps/{a['slug']}"; os.makedirs(d, exist_ok=True)
    open(f"{d}/index.html", "w").write(hub(a))
    open(f"{d}/privacy.html", "w").write(privacy(a))
    open(f"{d}/terms.html", "w").write(terms(a))
print("built", len(APPS), "apps")
