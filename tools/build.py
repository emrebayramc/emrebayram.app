"""Builds the static pages from the bodies below. Run: python3 tools/build.py"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
UPDATED = "December 12, 2026"
DELETE_URL = "https://fridgenote-0bb608f4-staging.eastus.cloudapp.azure.com/account/delete"

def page(path, title, desc, body):
    depth = len(path.split("/")) if path else 0
    css = "../" * depth + "styles.css"
    home = "../" * depth or "./"
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="{css}">
<link rel="icon" href="{home}assets/favicon.png">
<link rel="apple-touch-icon" href="{home}assets/apple-touch-icon.png">
</head>
<body>
<header><div class="wrap"><a class="logo" href="{home}">Emre Bayram</a>
<nav><a href="{home}pero/">Pero</a><a href="{home}support/">Support</a></nav></div></header>
<main><div class="wrap">
{body.strip()}
</div></main>
<footer><div class="wrap"><a href="{home}pero/privacy/">Privacy</a><a href="{home}pero/terms/">Terms</a><a href="mailto:hello@emrebayram.app">hello@emrebayram.app</a><br>© 2026 Emre Bayram</div></footer>
</body>
</html>
"""
    out = ROOT / path / "index.html" if path else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)

page("", "Emre Bayram · Apps that help everyday people",
 "Independent developer building simple, helpful apps for everyday life.", """
<h1>Apps that help everyday people.</h1>
<p class="lede">I'm Emre Bayram, an independent developer. I build simple, private tools that take small chores off people's plates, so there's more time for the people they live with.</p>
<h2>Apps</h2>
<a class="card" href="pero/"><img class="mark" src="assets/pero-mark.svg" alt="Pero logo"><span><b>Pero</b><span class="pill">Coming soon</span>
<p>A family organizer with a voice assistant. Shared calendar, lists, meals and chat for the whole household. Just say “Hey Pero”.</p></span></a>
<h2>Contact</h2>
<p>Questions, ideas or partnerships: <a href="mailto:hello@emrebayram.app">hello@emrebayram.app</a></p>
""")

page("pero", "Pero · Family organizer with a voice assistant",
 "Pero keeps your family's calendar, lists, meals and chat in one place, with a voice assistant you can talk to.", """
<img src="../assets/pero-mark.svg" alt="" width="84" height="84" style="display:block;margin-bottom:1rem">
<h1>Pero</h1>
<p class="lede">One place for your family's plans, lists and meals, with an assistant you can just talk to. Say “Hey Pero, add milk to the shopping list” and it's done.</p>
<p><span class="pill">Coming soon to the App Store and Google Play</span></p>
<h2>What Pero does</h2>
<ul class="features">
<li><b>Shared family calendar</b>Plans and recurring activities for everyone, with optional two-way Google Calendar sync.</li>
<li><b>Shopping and task lists</b>Assign items to family members and see what's done.</li>
<li><b>Voice assistant</b>“Hey Pero” adds events, list items and messages. Pero always asks before it saves anything.</li>
<li><b>Meals and recipes</b>Hundreds of recipes, dinner ideas that fit your time, and ingredients straight to your list.</li>
<li><b>Family chat</b>Messages, photos and files for your household only, with the assistant on hand when you ask it.</li>
<li><b>Expenses and notes</b>Keep track of shared costs and household notes.</li>
<li><b>Eight languages</b>English, Turkish, Spanish, French, German, Russian, Chinese and Japanese.</li>
</ul>
<h2>Private by design</h2>
<p>Your family's data is shared only with members of your family. Pero doesn't show ads or sell data, and the assistant only listens while the app is open. It waits for “Hey Pero” on your device and only sends what you say after it. Read the <a href="privacy/">privacy policy</a>.</p>
<h2>Help</h2>
<p>See <a href="../support/">support</a> or write to <a href="mailto:support@emrebayram.app">support@emrebayram.app</a>.</p>
""")

page("support", "Support · Emre Bayram",
 "Help and contact for Pero and other apps by Emre Bayram.", f"""
<h1>Support</h1>
<p class="lede">Need help with Pero? Write to <a href="mailto:support@emrebayram.app">support@emrebayram.app</a> and I'll get back to you, usually within two business days.</p>
<h2>Common questions</h2>
<h3>How do I wake the voice assistant?</h3>
<p>Turn on voice activation in the app, then say “Hey Pero”. To pause it, say “Pero sleep”. The assistant only listens while the app is open.</p>
<h3>How do I invite my family?</h3>
<p>Open Settings → Family settings and share an invite. Each person signs in with their own account.</p>
<h3>How do I delete my account?</h3>
<p>In the app, go to Settings → Delete account. You can also <a href="{DELETE_URL}">delete your account on the web</a> by verifying your email. Deleting removes your profile, the messages you sent and the files you uploaded. Shared family items stay with the other members.</p>
<h3>Privacy questions</h3>
<p>Write to <a href="mailto:privacy@emrebayram.app">privacy@emrebayram.app</a> or read the <a href="../pero/privacy/">privacy policy</a>.</p>
""")

page("pero/privacy", "Pero privacy policy",
 "How Pero collects, uses and protects your information.", f"""
<div class="legal">
<h1>Pero privacy policy</h1>
<p class="meta">Last updated {UPDATED}</p>
<p>This policy explains what information the Pero app (“Pero”) collects, how it is used, and the choices you have. Pero is made by Emre Bayram, an independent developer in Türkiye (“I”, “me”). I am the data controller for information processed through Pero. Contact: <a href="mailto:privacy@emrebayram.app">privacy@emrebayram.app</a>.</p>

<h2>Information Pero collects</h2>
<ul>
<li><b>Account information:</b> your name, email address and password (stored only as a secure hash). If you use Google sign-in, Google shares your name and verified email address.</li>
<li><b>Family content:</b> what you and your family add, such as calendar events, lists, tasks, expenses, notes, chat messages, profile photos and attachments.</li>
<li><b>Voice requests:</b> after you say the wake phrase, your spoken request is converted to text, on your device where possible or on the Pero server. Audio is used only to understand the request and is not added to chat or kept as a recording.</li>
<li><b>Approximate city:</b> if you choose it for local events or weather, Pero sends only the city name, never your exact location.</li>
<li><b>Calendar access:</b> if you turn on calendar sync, Pero reads and writes the calendars you choose on your device to keep family plans in sync.</li>
<li><b>Notifications:</b> if you allow them, a push token for your device. Chat alerts don't include the message text, sender or family name.</li>
<li><b>Usage statistics (optional, off by default):</b> fixed action names and screen names, without family identifiers, typed text, audio, searches or location.</li>
<li><b>Technical data:</b> basic server logs, such as IP address and request times, used to run and secure the service.</li>
</ul>

<h2>How information is used</h2>
<ul>
<li>To provide Pero: sync your family's data, deliver messages, and run the features you use.</li>
<li>To run the assistant: your request and the relevant family information are sent to an AI model to understand the request and propose an action. Pero asks you to confirm before it saves changes.</li>
<li>To send account emails, such as verification, password reset and invitations.</li>
<li>To keep the service secure, prevent abuse, and enforce fair-use limits.</li>
</ul>
<p>Pero does not show ads, does not sell your personal information, and does not use your content to train AI models.</p>

<h2>Service providers</h2>
<p>Pero uses these providers to operate. They process information on my behalf and only for these purposes:</p>
<ul>
<li><b>Microsoft Azure:</b> hosting, storage and backups, AI processing (Azure OpenAI), speech services, and email delivery. Data is stored in Azure data centers in the United States.</li>
<li><b>Apple, Google and Expo:</b> delivering push notifications.</li>
<li><b>Google:</b> sign-in and Google Calendar sync, only if you use them.</li>
<li><b>Open-Meteo and Ticketmaster:</b> weather and local events, using only a city name.</li>
</ul>
<p>Information may also be disclosed if required by law.</p>

<h2>Sharing within your family</h2>
<p>Content you add to a family is visible to the members of that family. Profile photos and attachments are only available to signed-in members of the same family.</p>

<h2>Retention and deletion</h2>
<p>Your information is kept while your account is active. You can delete your account in the app (Settings → Delete account) or <a href="{DELETE_URL}">on the web</a>. Deletion removes your profile, the messages you sent and the files you uploaded. Shared family records stay with the remaining members, with your assignments cleared. If you are the last member, the family is deleted. Deleted data may remain in encrypted backups for a limited period until those backups expire. A minimal record that a deletion happened is kept to make sure deleted data isn't restored.</p>

<h2>Your rights</h2>
<p>Depending on where you live, including under the GDPR and Türkiye's KVKK, you may have the right to access, correct, delete or export your information, and to object to or restrict its processing. To make a request, write to <a href="mailto:privacy@emrebayram.app">privacy@emrebayram.app</a>. You can also complain to your local data protection authority.</p>

<h2>International transfers</h2>
<p>Your information is processed in the United States and in other countries where my providers operate. Where required, appropriate safeguards are used for these transfers.</p>

<h2>Children</h2>
<p>Pero is meant for families and is managed by adults. Children's profiles can be created and managed by a parent or guardian. Pero is not directed at children for their own unsupervised use, and I don't knowingly collect personal information from children without a parent's or guardian's involvement. If you believe a child has provided information without consent, contact me and it will be deleted.</p>

<h2>Security</h2>
<p>Pero uses encrypted connections (HTTPS), hashed passwords, access limited to family members, and encrypted backups. No system is perfectly secure, but I work to protect your information.</p>

<h2>Changes</h2>
<p>If this policy changes, the date above will be updated, and significant changes will be announced in the app.</p>
</div>
""")

page("pero/terms", "Pero terms of use",
 "Terms for using the Pero app.", f"""
<div class="legal">
<h1>Pero terms of use</h1>
<p class="meta">Last updated {UPDATED}</p>
<p>These terms apply to your use of the Pero app, made by Emre Bayram. By using Pero you agree to them. If you don't agree, please don't use Pero.</p>
<h2>Your account</h2>
<p>Keep your sign-in details safe and give accurate information. You are responsible for activity on your account. A parent or guardian is responsible for any child profiles they create.</p>
<h2>Your content</h2>
<p>You keep ownership of what you add to Pero. You give me permission to store, process and display it only as needed to run Pero for you and your family. Don't add content that is illegal, harmful, or violates others' rights.</p>
<h2>The assistant</h2>
<p>The assistant uses AI and can make mistakes. Check its suggestions, such as recipes, times or calendar changes, before relying on them. Pero asks you to confirm before it saves changes. Don't rely on Pero for emergencies or for medical, legal or financial decisions.</p>
<h2>Fair use</h2>
<p>AI features have daily and monthly limits to keep the service available for everyone. Don't misuse, overload, reverse engineer, or try to get unauthorized access to Pero.</p>
<h2>Availability and changes</h2>
<p>Pero is provided “as is”. I work to keep it running, but can't promise it will always be available or error-free. Features may change. I may suspend accounts that break these terms.</p>
<h2>Liability</h2>
<p>To the extent the law allows, I'm not liable for indirect or consequential losses, or for lost data, arising from your use of Pero. Nothing in these terms limits rights you have under consumer protection law.</p>
<h2>Ending use</h2>
<p>You can stop using Pero and delete your account at any time. See the <a href="../privacy/">privacy policy</a> for what happens to your data.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of the Republic of Türkiye, without affecting mandatory consumer protections where you live.</p>
<h2>Contact</h2>
<p><a href="mailto:support@emrebayram.app">support@emrebayram.app</a></p>
</div>
""")
print("built")
