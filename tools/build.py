"""Builds the static pages from the bodies below. Run: python3 tools/build.py"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
UPDATED = "December 13, 2026"
DELETE_URL = "https://api.emrebayram.app/account/delete"

def page(path, title, desc, body, og_image=None):
    depth = len(path.split("/")) if path else 0
    css = "../" * depth + "styles.css"
    home = "../" * depth or "./"
    url = f"https://emrebayram.app/{path + '/' if path else ''}"
    og = f'<meta property="og:image" content="https://emrebayram.app/assets/{og_image}">\n<meta name="twitter:card" content="summary_large_image">' if og_image else ''
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
{og}
<link rel="stylesheet" href="{css}">
<link rel="icon" href="{home}assets/favicon.png">
<link rel="apple-touch-icon" href="{home}assets/apple-touch-icon.png">
</head>
<body>
<header><div class="wrap"><a class="logo" href="{home}">Emre Bayram</a>
<nav><a href="{home}lora/">Lora</a><a href="{home}tars/">TARS</a><a href="{home}#about">About</a><a href="{home}support/">Support</a></nav></div></header>
<main><div class="wrap">
{body.strip()}
</div></main>
<footer><div class="wrap">
<p><b>Emre Bayram</b>, independent software developer · Ankara, Türkiye<br>
<a href="mailto:hello@emrebayram.app">hello@emrebayram.app</a> <a href="https://www.linkedin.com/in/emre-bayram-4a169932/">LinkedIn</a></p>
<p><a href="{home}support/">Support</a> <a href="{home}lora/privacy/">Lora privacy</a> <a href="{home}lora/terms/">Lora terms</a></p>
<p class="small">© 2026 Emre Bayram</p>
</div></footer>
</body>
</html>
"""
    out = ROOT / path / "index.html" if path else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)

def shots(prefix):
    items = [("today", "Today: the day's plans, open to-dos and tonight's dinner"),
             ("calendar", "Calendar with everyone's activities"),
             ("lists", "A shared grocery list"),
             ("meals", "The week's meals")]
    figs = "".join(f'<figure><img src="{prefix}assets/screens/{n}.webp" width="300" height="640" loading="lazy" alt="{a}"><figcaption>{a.split(":")[0].split(" with")[0]}</figcaption></figure>' for n, a in items)
    return f'<div class="shots">{figs}</div>'

page("", "Emre Bayram · Small apps for everyday life",
 "Emre Bayram is an independent developer in Ankara, Türkiye. He builds Lora, a family organizer you can talk to, and TARS, an open-source coding agent.", f"""
<p class="kicker">Independent developer · Ankara, Türkiye</p>
<h1>I make small apps for the everyday stuff: school runs, groceries, what's for dinner.</h1>
<p class="lede">I'm Emre Bayram. After 20 years of building software for other companies, I'm building my own apps, starting with one for my family.</p>

<section class="feature">
<div class="feature-text">
<h2><img src="assets/lora-mark.svg" alt="" width="40" height="40"> Lora</h2>
<p>Lora is a family organizer you can talk to. It keeps the family calendar, grocery list, meal plan and chat in one place. Say “Hey Lora, add swimming for Deniz every Saturday at 1:40” and Lora shows you the event before it saves it.</p>
<p class="status"><b>Status, December 2026:</b> in private testing on Android and iPhone. Google Play and App Store release to follow.</p>
<p><a href="lora/">More about Lora →</a></p>
</div>
<img class="feature-shot" src="assets/screens/today.webp" width="300" height="640" alt="Lora's Today screen with the day's plans, open to-dos and tonight's dinner">
</section>

<section class="feature solo">
<div class="feature-text">
<h2><img class="mark" src="assets/tars-mark.webp" alt="" width="40" height="40"> TARS</h2>
<p>TARS is an open-source coding agent. Give it a task in your project and it reads the code, edits files, runs commands and opens pull requests. You can use it from a desktop app, a terminal or Slack, with the AI model you choose. It comes with skills for jobs like reviewing a pull request or resolving a merge conflict, and you can write your own.</p>
<p class="status"><b>Status, December 2026:</b> experimental, with releases for macOS, Windows and Linux. Free, under the MIT license.</p>
<p class="links"><a href="tars/">More about TARS →</a> <a href="https://github.com/emrebayramc/tars">TARS on GitHub →</a></p>
</div>
</section>

<h2 id="about">About</h2>
<div class="bio"><img src="assets/emre.webp" width="160" height="160" alt="Emre Bayram"><p>I've written software since 2004. I started on defense systems at Aselsan and Havelsan, where I led a team of ten on mission-planning software. From 2017 to 2020 I was a tech lead at Facebook in London, working on Ads and Audience Network. Then I spent several years as a Distinguished Engineer as part of Toptal Network, helping startups as a staff engineer, tech lead and CTO, and was Head of Engineering Europe at Trust Lab. Today I'm CTO and AI architect at AppNava.</p></div>
<p>I build Lora myself: I design it, write the code, run the servers and answer the support email.</p>
<p>How I build Lora:</p>
<ul class="plain">
<li>No ads, and no selling data.</li>
<li>The assistant asks before it changes anything.</li>
<li>If a feature isn't ready, it doesn't ship.</li>
</ul>

<h2>Contact</h2>
<p>Write to <a href="mailto:hello@emrebayram.app">hello@emrebayram.app</a>. I read every email.</p>
""")

page("lora", "Lora · Family organizer you can talk to",
 "Lora keeps your family's calendar, lists, meals and chat in one place, with a voice assistant that asks before it saves.", f"""
<p class="kicker"><img src="../assets/lora-mark.svg" alt="" width="28" height="28"> Lora · by Emre Bayram</p>
<h1>The family calendar, grocery list and dinner plan, in one app you can talk to.</h1>
<p class="lede">Say “Hey Lora, put milk and eggs on the list” while you're cooking. Lora shows you what it understood and only saves when you say yes.</p>
<p class="status"><b>Status, December 2026:</b> in private testing. Coming to Google Play and the App Store.</p>
{shots("../")}

<h2>What's in it</h2>
<dl class="specs">
<dt>Calendar</dt><dd>Everyone's activities in one calendar, including weekly classes and practice. Two-way sync with Google Calendar if you want it.</dd>
<dt>Lists</dt><dd>Shared grocery lists and to-dos. Assign an item to someone and see when it's done.</dd>
<dt>Meals</dt><dd>Plan the week's breakfasts, lunches and dinners. 963 recipes to start from, and ingredients go to the grocery list in one tap.</dd>
<dt>Chat</dt><dd>A private chat for the family, with photos and files. Mention @Lora to ask a question.</dd>
<dt>Kids</dt><dd>Add profiles for children who don't have a phone, so their activities have an owner.</dd>
<dt>Languages</dt><dd>English, Türkçe, Deutsch, Español, Français, Русский, 中文 and 日本語.</dd>
</dl>

<h2 id="pricing">Pricing</h2>
<p>Lora is free while it's in testing. These are the plans for launch:</p>
<div class="plans">
<div class="plan"><h3>Free</h3><p class="price">$0</p>
<ul class="plain"><li>Shared calendar, lists, meals and chat</li><li>Up to 30 family members, including kids' profiles</li><li>Google Calendar sync</li><li>10 Lora requests a month, to try the assistant</li></ul></div>
<div class="plan main"><h3>Lora Family</h3><p class="price">$4.99<span>/month</span></p><p class="alt">or $39.99 a year (save 33%)</p>
<ul class="plain"><li>Everything in Free</li><li>“Hey Lora” voice activation</li><li>Up to 50 Lora requests a day for the whole family</li><li>Ask @Lora in the family chat</li></ul></div>
</div>
<p class="meta">One subscription covers the whole family. Prices are in US dollars; the App Store and Google Play show the price in your currency. Try Lora Family free for 14 days and cancel any time in your store account.</p>

<h2>The voice assistant</h2>
<p>Turn on voice activation and Lora listens for “Hey Lora” while the app is open. The wake phrase is detected on your phone. Only what you say after it is sent to the server, turned into text and used to draft the change. Lora reads the draft back, and you can say yes, say no, or correct it (“no, it starts at 1:30”).</p>
<p>It doesn't listen when the app is closed. I'd rather be clear about that than promise something it can't do yet.</p>

<h2>Your family's data</h2>
<ul class="plain">
<li>Only members of your family can see what you add.</li>
<li>No ads. Your data isn't sold or used to train AI models.</li>
<li>Hosted on Microsoft Azure in the United States, with encrypted backups.</li>
<li>Delete your account any time, in the app or <a href="{DELETE_URL}">on the web</a>.</li>
</ul>
<p>The details are in the <a href="privacy/">privacy policy</a>.</p>

<h2>Help</h2>
<p>See <a href="../support/">support</a> or write to <a href="mailto:support@emrebayram.app">support@emrebayram.app</a>.</p>
""", og_image="og-lora.png")

GH = "https://github.com/emrebayramc/tars"
SKILLS = [
 ("Code and pull requests", [
  ("github_pr_creation", "Open a GitHub pull request."),
  ("pr_review", "Review a pull request for defects, without changing it."),
  ("pr_review_fix", "Fix review comments, then push to the same pull request."),
  ("merge_conflict_resolution", "Resolve git merge conflicts."),
  ("large_file_refactoring", "Split an oversized file into modules."),
  ("reference_implementation_reuse", "Adapt code that already works before writing a second version."),
  ("test_speed", "Speed up or trim a slow test suite."),
  ("mobile_app_validation", "Check a mobile app's screens on a real device or emulator."),
 ]),
 ("Finding out what happened", [
  ("evidence_driven_investigation", "Trace a failure using logs and data from the running system, not code alone."),
  ("structured_artifact_inspection", "Pull answers out of large JSON and data files without reading all of it."),
  ("external_tool_access", "Get data from other services through an API, MCP, a command-line tool or a browser."),
  ("slack_read", "Search Slack and read threads."),
  ("tars_session_debug", "Work out what TARS itself did in an earlier session."),
 ]),
 ("Documents and media", [
  ("document_delivery", "Write a document or decision table, with the evidence kept separate."),
  ("brand_marketing", "Plan and make logos, brand kits and ads."),
  ("image_generation", "Generate and adapt images."),
  ("video_production", "Make short videos from screenshots, recordings and narration."),
 ]),
 ("Longer and parallel work", [
  ("objective_workflow", "Keep track of the goal and its steps on complex tasks."),
  ("isolated_coding_worktrees", "Give each parallel coding agent its own branch and folder."),
  ("subagent_profile_configuration", "Set up reusable helper agents for work you delegate often."),
  ("workspace_artifact_lifecycle", "Reuse generated files between turns and clean up temporary ones."),
 ]),
 ("Teaching TARS", [
  ("skill_writing", "Write or repair a skill."),
  ("skill_improvement_review", "Turn a correction you made into a skill for the project."),
 ]),
]

def skills():
    return "\n".join(f'<h3>{group}</h3>\n<ul class="skills">\n' + "\n".join(
        f'<li><a href="{GH}/blob/main/src/tars/skills/{n}.md"><code>{n}</code></a><span>{d}</span></li>' for n, d in items) + "\n</ul>"
        for group, items in SKILLS)

page("tars", "TARS · Open-source coding agent",
 "TARS is an open-source coding agent for the desktop, terminal and Slack. It works with the AI model you choose and learns your workflows through skills.", f"""
<p class="kicker"><img class="mark" src="../assets/tars-mark.webp" alt="" width="28" height="28"> TARS · by Emre Bayram</p>
<h1>An open-source coding agent that works in your own project.</h1>
<p class="lede">Give TARS a task and it reads the code, edits files, runs commands and opens pull requests. You choose the AI model, and you can teach it how your team works.</p>
<p class="status"><b>Status, December 2026:</b> experimental and maintained on a best-effort basis. Expect rough edges and breaking changes.</p>
<p class="actions"><a class="button" href="{GH}">View on GitHub</a> <a href="{GH}/releases/latest">Download the desktop app</a></p>

<h2>What it does</h2>
<dl class="specs">
<dt>Code</dt><dd>Searches and edits files, runs shell commands, and works with git and GitHub pull requests.</dd>
<dt>Where</dt><dd>A desktop app for macOS (Apple Silicon), Windows and Linux, a terminal client, and a Slack bot.</dd>
<dt>Models</dt><dd>OpenAI and compatible services, Azure OpenAI and QwenCloud. Anthropic and local models, through Ollama, LM Studio or vLLM, are experimental. You bring your own API key.</dd>
<dt>Modes</dt><dd>Let TARS decide, have it do the work, or keep it to planning or investigating, where it is told not to edit anything.</dd>
<dt>Tools</dt><dd>Connects to other services through MCP servers. Web search is optional.</dd>
<dt>Telemetry</dt><dd>Off, unless you turn it on.</dd>
</dl>

<h2 id="skills">Skills</h2>
<p>A skill is a short text file with instructions for one kind of job. TARS sees a one-line description of each skill and opens the full instructions only when a task calls for them. These are built in:</p>
{skills()}

<h2>Write your own</h2>
<p>Put a Markdown file in <code>.tars/skills/</code> in your project, or in <code>~/.tars/skills/</code> to use it in every project. For example, <code>.tars/skills/release_notes.md</code>:</p>
<pre><code>---
name: release_notes
description: Write release notes for a new version of this app.
---

# Release notes

1. List the pull requests merged since the last tag.
2. Group them into New, Fixed and Changed.
3. Write one plain sentence for each. Leave out internal work.</code></pre>
<p>You can also ask TARS to write the skill for you.</p>

<h2>Get TARS</h2>
<p>The <a href="{GH}/releases/latest">desktop app</a> includes everything except git. On first start it asks for a model provider, your key and a project folder. To run TARS from source or in a terminal, follow the <a href="{GH}#quick-start-from-source">quick start</a>.</p>
<p>The code is on <a href="{GH}">GitHub</a> under the MIT license. Report bugs and ask for features in <a href="{GH}/issues">issues</a>.</p>
""")

page("support", "Support · Emre Bayram",
 "Help and contact for apps by Emre Bayram.", f"""
<h1>Support</h1>
<p class="lede">Need help with one of my apps? Write to <a href="mailto:support@emrebayram.app">support@emrebayram.app</a> and I'll get back to you, usually within two business days. Please tell me which app you're using and on which device.</p>
<h2>Contact</h2>
<ul>
<li><b>Help with an app:</b> <a href="mailto:support@emrebayram.app">support@emrebayram.app</a></li>
<li><b>Privacy and data requests:</b> <a href="mailto:privacy@emrebayram.app">privacy@emrebayram.app</a></li>
<li><b>Everything else:</b> <a href="mailto:hello@emrebayram.app">hello@emrebayram.app</a></li>
</ul>
<h2>Lora</h2>
<p><a href="../lora/">About Lora</a> · <a href="../lora/privacy/">Privacy policy</a> · <a href="../lora/terms/">Terms</a></p>
<h3>How do I wake the voice assistant?</h3>
<p>Turn on voice activation in the app, then say “Hey Lora”. To pause it, say “Lora sleep”. The assistant only listens while the app is open.</p>
<h3>How do I invite my family?</h3>
<p>Open Settings → Family settings and share an invite. Each person signs in with their own account.</p>
<h3>How do I delete my account?</h3>
<p>In the app, go to Settings → Delete account. You can also <a href="{DELETE_URL}">delete your account on the web</a> by verifying your email. Deleting removes your profile, the messages you sent and the files you uploaded. Shared family items stay with the other members.</p>
""")

page("lora/privacy", "Lora privacy policy",
 "How Lora collects, uses and protects your information.", f"""
<div class="legal">
<h1>Lora privacy policy</h1>
<p class="meta">Last updated {UPDATED}</p>
<p>This policy explains what information the Lora app (“Lora”) collects, how it is used, and the choices you have. Lora is made by Emre Bayram, an independent developer in Türkiye (“I”, “me”). I am the data controller for information processed through Lora. Contact: <a href="mailto:privacy@emrebayram.app">privacy@emrebayram.app</a>.</p>

<h2>Information Lora collects</h2>
<ul>
<li><b>Account information:</b> your name, email address and password (stored only as a secure hash). If you use Google sign-in, Google shares your name and verified email address. If you use Sign in with Apple, Apple shares the name you choose and your email address, or a private relay address if you hide your email.</li>
<li><b>Family content:</b> what you and your family add, such as calendar events, lists, tasks, expenses, notes, chat messages, profile photos and attachments.</li>
<li><b>Voice requests:</b> after you say the wake phrase, your spoken request is converted to text, on your device where possible or on the Lora server. Audio is used only to understand the request and is not added to chat or kept as a recording.</li>
<li><b>Approximate city:</b> if you choose it for local events or weather, Lora sends only the city name, never your exact location.</li>
<li><b>Calendar access:</b> if you turn on calendar sync, Lora reads and writes the calendars you choose on your device to keep family plans in sync.</li>
<li><b>Notifications:</b> if you allow them, a push token for your device. Chat alerts don't include the message text, sender or family name.</li>
<li><b>Usage statistics (optional, off by default):</b> fixed action names and screen names, without family identifiers, typed text, audio, searches or location.</li>
<li><b>Technical data:</b> basic server logs, such as IP address and request times, used to run and secure the service.</li>
</ul>

<h2>How information is used</h2>
<ul>
<li>To provide Lora: sync your family's data, deliver messages, and run the features you use.</li>
<li>To run the assistant: your request and the relevant family information are sent to an AI model to understand the request and propose an action. Lora asks you to confirm before it saves changes.</li>
<li>To send account emails, such as verification, password reset and invitations.</li>
<li>To keep the service secure, prevent abuse, and enforce fair-use limits.</li>
</ul>
<p>Lora does not show ads, does not sell your personal information, and does not use your content to train AI models.</p>

<h2>Service providers</h2>
<p>Lora uses these providers to operate. They process information on my behalf and only for these purposes:</p>
<ul>
<li><b>Microsoft Azure:</b> hosting, storage and backups, AI processing (Azure OpenAI), speech services, and email delivery. Data is stored in Azure data centers in the United States.</li>
<li><b>Apple, Google and Expo:</b> delivering push notifications.</li>
<li><b>Apple:</b> Sign in with Apple, only if you use it.</li>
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
<p>Lora is meant for families and is managed by adults. Children's profiles can be created and managed by a parent or guardian. Lora is not directed at children for their own unsupervised use, and I don't knowingly collect personal information from children without a parent's or guardian's involvement. If you believe a child has provided information without consent, contact me and it will be deleted.</p>

<h2>Security</h2>
<p>Lora uses encrypted connections (HTTPS), hashed passwords, access limited to family members, and encrypted backups. No system is perfectly secure, but I work to protect your information.</p>

<h2>Changes</h2>
<p>If this policy changes, the date above will be updated, and significant changes will be announced in the app.</p>
</div>
""")

page("lora/terms", "Lora terms of use",
 "Terms for using the Lora app.", f"""
<div class="legal">
<h1>Lora terms of use</h1>
<p class="meta">Last updated {UPDATED}</p>
<p>These terms apply to your use of the Lora app, made by Emre Bayram. By using Lora you agree to them. If you don't agree, please don't use Lora.</p>
<h2>Your account</h2>
<p>Keep your sign-in details safe and give accurate information. You are responsible for activity on your account. A parent or guardian is responsible for any child profiles they create.</p>
<h2>Your content</h2>
<p>You keep ownership of what you add to Lora. You give me permission to store, process and display it only as needed to run Lora for you and your family. Don't add content that is illegal, harmful, or violates others' rights.</p>
<h2>Subscriptions</h2>
<p>Lora has a free plan and a paid plan, Lora Family. Lora Family is billed through the App Store or Google Play, renews automatically at the end of each period, and can be cancelled any time in your store account settings. Cancelling stops the next renewal; you keep Lora Family until the end of the period you paid for. Refunds are handled by Apple or Google under their policies. If prices change, you'll be told in advance and can cancel before the new price applies. One subscription covers every member of the family.</p>
<h2>The assistant</h2>
<p>The assistant uses AI and can make mistakes. Check its suggestions, such as recipes, times or calendar changes, before relying on them. Lora asks you to confirm before it saves changes. Don't rely on Lora for emergencies or for medical, legal or financial decisions.</p>
<h2>Fair use</h2>
<p>AI features have daily and monthly limits to keep the service available for everyone. Don't misuse, overload, reverse engineer, or try to get unauthorized access to Lora.</p>
<h2>Availability and changes</h2>
<p>Lora is provided “as is”. I work to keep it running, but can't promise it will always be available or error-free. Features may change. I may suspend accounts that break these terms.</p>
<h2>Liability</h2>
<p>To the extent the law allows, I'm not liable for indirect or consequential losses, or for lost data, arising from your use of Lora. Nothing in these terms limits rights you have under consumer protection law.</p>
<h2>Ending use</h2>
<p>You can stop using Lora and delete your account at any time. See the <a href="../privacy/">privacy policy</a> for what happens to your data.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of the Republic of Türkiye, without affecting mandatory consumer protections where you live.</p>
<h2>Contact</h2>
<p><a href="mailto:support@emrebayram.app">support@emrebayram.app</a></p>
</div>
""")
print("built")
