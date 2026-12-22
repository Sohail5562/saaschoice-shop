#!/usr/bin/env python3
"""Add 11 guest-batch-1 products (2026-12-22). Prices verified 22 Dec 2026 official pricing pages."""
import os
OUT=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(OUT,'build_site.py')).read()

PRODUCTS=[
 ("Insomnia","Developer Tools","$10","/user/month Pro billed annually; free plan","https://insomnia.rest/pricing","insomnia.rest","In","#4000bf","API Client","API client from Kong for REST, GraphQL, gRPC and more — keep projects locally, in Git, or in the cloud.","Local, Git or cloud storage|Git Sync free for 3 users|Inso CLI for CI runs|Mock servers included","/images/insomnia.svg"),
 ("Hoppscotch","Developer Tools","$6","/user/month Business billed annually; free plan","https://hoppscotch.com/pricing","hoppscotch.com","Ho","#10b981","API Testing","Browser-based API testing for REST, GraphQL and realtime — start free in a personal workspace, add team workspaces on Business.","Runs in the browser, no install|Team workspaces on Business|Shared collections & docs|Free self-hosted Community Edition","/images/hoppscotch.svg"),
 ("Bruno","Developer Tools","$6","/user/month Pro billed annually; free plan","https://www.usebruno.com/pricing","usebruno.com","Br","#f59e0b","Git-First API","Git-first API client that stores collections as plain files in your repo — free open-source edition, works offline, no account needed.","Collections as files in Git|Works offline, no cloud sync|Unlimited runner on free plan|Pro adds unlimited workspaces","/images/bruno.svg"),
 ("Apidog","Developer Tools","$9","/user/month Basic billed annually; free plan","https://apidog.com/pricing/","apidog.com","Ap","#6366f1","API Platform","All-in-one API platform for design, debugging, mocking, testing and docs — free for up to 4 users, Basic adds unlimited members.","Design, mock, test & docs together|Free for up to 4 users|Unlimited test runs free|Cloud mock server included","/images/apidog.svg"),
 ("Gamma","Design","$9","/month Plus billed annually; free plan","https://gamma.app/pricing","gamma.app","Ga","#7c3aed","AI Presentations","AI presentation maker that turns a prompt or notes into an editable deck, document or simple website — Plus removes Gamma branding.","Prompt-to-deck in minutes|400 free AI credits at signup|Export PDF, PowerPoint & Slides|Plus removes branding","/images/gamma.svg"),
 ("Beautiful.ai","Design","$12","/month Pro billed annually; free trial","https://www.beautiful.ai/pricing-demo","beautiful.ai","Be","#0ea5e9","AI Presentations","Presentation tool with Smart Slides that auto-format as you add content — 300+ layouts, custom themes and editable PowerPoint export.","300+ auto-formatting Smart Slides|Custom theme builder|Editable PowerPoint export|14-day free trial, card required","/images/beautiful-ai.svg"),
 ("Pitch","Design","€10","/month Plus paying yearly; free plan","https://pitch.com/pricing","pitch.com","Pi","#111827","Presentations","Sleek presentation tool for decks shared by link — free unlimited presentations for up to 5 members, Plus adds custom fonts and clean PowerPoint export.","Unlimited decks on free plan|500 one-time free AI credits|Tracked links on team plans|Unbranded PowerPoint export on Plus","/images/pitch.svg"),
 ("SlidesAI","Design","$10","/user/month Pro billed yearly; free plan","https://www.slidesai.io/pricing","slidesai.io","Sl","#db2777","AI Slides","AI slide maker inside Google Slides and PowerPoint — turn a topic, notes or document into a deck, free with 200 credits a month.","Works in Google Slides & PowerPoint|200 free credits a month|Document-to-deck on Pro|Decks up to 20 slides on Pro","/images/slidesai.svg"),
 ("Fillout","Marketing & SEO","$15","/month Starter billed yearly; free plan","https://www.fillout.com/pricing","fillout.com","Fi","#2563eb","Form Builder","Form builder with unlimited seats and 1,000 free responses a month — Starter raises the cap to 2,000 responses for growing teams.","1,000 free responses a month|Unlimited seats, even free|Payments & scheduling forms|Starter: 2,000 responses","/images/fillout.svg"),
 ("Jotform","Marketing & SEO","$34","/month Bronze billed annually; free plan","https://www.jotform.com/pricing","jotform.com","Jo","#ff6100","Form Builder","Form builder with a huge template library for bookings, registrations and payments — free Starter covers 5 forms and 100 submissions a month.","Large template library|Payments & e-signatures|Free: 5 forms, 100 submissions/mo|Bronze: 25 forms, 1,000 submissions","/images/jotform.svg"),
 ("Google Forms","Marketing & SEO","Free","with a Google account; Workspace from $7/user/month","https://www.google.com/forms/about/","google.com","GF","#673ab7","Free Forms","Free form builder with any Google account — answers flow into Google Sheets, ideal for RSVPs, quizzes and simple surveys.","Free with a Google account|Answers saved to Google Sheets|Easy sharing & collaboration|No built-in payment checkout","/images/google-forms.svg"),
]
EDITOR={
 "Insomnia":(4.6,"Small teams wanting version-controlled requests","Free Git Sync for 3 users|Local, Git or cloud storage|CI-ready CLI"),
 "Hoppscotch":(4.5,"Startups needing shared collections cheaply","Cheapest hosted team plan here|Nothing to install|Self-host option"),
 "Bruno":(4.6,"Developers who review changes in pull requests","Requests live in Git beside code|Works offline|Low $6 seat price"),
 "Apidog":(4.6,"Small teams building an API and its docs","Free plan fits four people|Design-to-docs in one tool|Unlimited test runs free"),
 "Gamma":(4.7,"Founders and freelancers needing a deck today","Fast first draft from a prompt|Low $9 entry price|Common export formats"),
 "Beautiful.ai":(4.6,"Consultants sending client decks weekly","Slides stay aligned automatically|Custom themes|PowerPoint import/export"),
 "Pitch":(4.5,"Small teams sending decks to clients","Generous free plan|Clean design|Tracked links on team plans"),
 "SlidesAI":(4.5,"Teachers and Google Slides teams","Works where teams already present|200 free credits monthly|Document-to-deck on Pro"),
 "Fillout":(4.6,"Teams and client intake forms","1,000 free responses monthly|Unlimited seats|Payments included"),
 "Jotform":(4.6,"Registrations, bookings and payments","Huge template library|Payment options built in|Clear free limits"),
 "Google Forms":(4.5,"Simple surveys and internal forms","Completely free|Easy sharing|Sheets connection"),
}
FREE={
 "Insomnia":("Free Plan","Essentials is free with unlimited projects and runs, Inso CLI, 1,000 mock requests a month and Git Sync for up to 3 users. Pro is $10/user/month billed annually ($12 monthly)."),
 "Hoppscotch":("Free Plan","Free personal workspace at $0, plus a free self-hosted Community Edition. Business is $6/user/month billed annually for team workspaces and shared collections."),
 "Bruno":("Free Plan","Open Source edition is free with client, testing, scripting, docs, unlimited runner and 2 workspaces. Pro is $6/user/month billed annually."),
 "Apidog":("Free Plan","Free for up to 4 users with core features, unlimited test runs and a cloud mock server. Basic is $9/user/month billed annually."),
 "Gamma":("Free Plan","Free plan with 400 one-time AI credits and up to 10 slides per prompt. Plus is $9/month billed annually ($12 monthly) and removes branding."),
 "Beautiful.ai":("Free Trial","14-day free trial, credit card required; no permanent free plan. Pro is $12/month billed annually, or $45 for a single month."),
 "Pitch":("Free Plan","Free plan with unlimited presentations for up to 5 members and 500 one-time AI credits that do not renew. Plus is €10/month paying yearly for 1 member."),
 "SlidesAI":("Free Plan","Basic is free with 200 AI credits a month and decks up to 10 slides. Pro is $10/user/month billed yearly ($120/year)."),
 "Fillout":("Free Plan","Free plan with 1,000 responses a month, unlimited forms and unlimited seats. Starter is $15/month billed yearly for 2,000 responses."),
 "Jotform":("Free Plan","Starter is free for 5 forms and 100 submissions a month. Bronze is $34/month billed annually for 25 forms and 1,000 submissions."),
 "Google Forms":("Free Plan","Free with a personal Google account, answers saved to Google Sheets. Google Workspace Starter is $7/user/month on a one-year commitment and adds business email and admin controls."),
}

for name,cat,price,note,url,dom,mono,color,tag,desc,feats,img in PRODUCTS:
    if f'("{name}"' in src or f"('{name}'" in src:
        print("skip existing",name); continue
    line=f' ({name!r},{cat!r},{price!r},{note!r},{url!r},{dom!r},{mono!r},{color!r},{tag!r},{desc!r},{feats!r},{img!r}),\n'
    # insert before closing ] of PRODUCTS (line 154 area): anchor DigitalOcean line end
    anchor="\n]\n\n# Editorial"
    assert anchor in src, "products anchor"
    src=src.replace(anchor,"\n"+line+"]\n\n# Editorial",1)
    # EDITOR anchor
    eanchor=chr(10)+"}" +chr(10)+chr(10)+"# Free plan"
    assert eanchor in src, 'editor anchor'
    r,b,p=EDITOR[name]
    src=src.replace(eanchor, chr(10)+f" {name!r}: ({r}, {b!r}, {p!r}),"+eanchor,1)
    fanchor=chr(10)+"}" +chr(10)+"def free_info"
    assert fanchor in src, 'free anchor'
    src=src.replace(fanchor, chr(10)+f" {name!r}: {FREE[name]!r},"+fanchor,1)
    # logo svg monogram (existing format)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 112 112"><rect width="112" height="112" rx="24" fill="{color}"/><text x="56" y="68" font-family="Arial,sans-serif" font-size="36" font-weight="bold" fill="#fff" text-anchor="middle">{mono}</text></svg>'
    open(os.path.join(OUT,img.lstrip('/')),'w').write(svg)
    print("added",name)

open(os.path.join(OUT,'build_site.py'),'w').write(src)
print("done")
