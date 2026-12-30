# CTR/position fix 2026-12-30: bold internal links to high-impression /
# easy-win guides from relevant posts. Applied on every build; a link is
# added only if the source body does not already link that target.
LINKS = {
 "best-crm-for-startups": [("hubspot-alternatives-small-business","best HubSpot alternatives to buy","If HubSpot pricing is the reason you are shopping, compare our <a href=\"/blog/hubspot-alternatives-small-business\"><strong>best HubSpot alternatives to buy</strong></a> before you commit to a suite.")],
 "best-customer-support-tools": [("hubspot-alternatives-small-business","HubSpot alternatives from $9","Teams leaving a big suite should also check our <a href=\"/blog/hubspot-alternatives-small-business\"><strong>HubSpot alternatives from $9</strong></a> for cheaper CRM and service picks."),
   ("slack-alternatives","best Slack alternatives to buy","For internal team chat beside your help desk, see our <a href=\"/blog/slack-alternatives\"><strong>best Slack alternatives to buy</strong></a>, free plans first.")],
 "best-live-chat-tools": [("hubspot-alternatives-small-business","best HubSpot alternatives for small business","If live chat is part of a wider CRM move, our <a href=\"/blog/hubspot-alternatives-small-business\"><strong>best HubSpot alternatives for small business</strong></a> guide prices the cheaper suites."),
   ("email-marketing-for-small-business","email marketing for small business","Turn chat leads into subscribers with our <a href=\"/blog/email-marketing-for-small-business\"><strong>email marketing for small business</strong></a> picks, starting free.")],
 "slack-vs-teams": [("slack-alternatives","best Slack alternatives in 2026","Want more than two options? Our <a href=\"/blog/slack-alternatives\"><strong>best Slack alternatives in 2026</strong></a> list starts free, paid from $4."),
   ("zoom-alternatives","best Zoom alternatives to buy","Pair team chat with cheaper meetings from our <a href=\"/blog/zoom-alternatives\"><strong>best Zoom alternatives to buy</strong></a>, free plans first.")],
 "best-ai-meeting-notes-tools": [("zoom-alternatives","Zoom alternatives from $4","Recording the meeting itself costs less with our <a href=\"/blog/zoom-alternatives\"><strong>Zoom alternatives from $4</strong></a> picks."),
   ("calendly-alternatives","best Calendly alternatives to buy","Book the next meeting without the Calendly bill using our <a href=\"/blog/calendly-alternatives\"><strong>best Calendly alternatives to buy</strong></a>, several free.")],
 "best-cold-email-tools": [("email-marketing-for-small-business","best email marketing picks for small business","For opt-in newsletters after outreach, see our <a href=\"/blog/email-marketing-for-small-business\"><strong>best email marketing picks for small business</strong></a>, free to start."),
   ("semrush-alternatives","best Semrush alternatives from $29","Find the pages worth emailing about with our <a href=\"/blog/semrush-alternatives\"><strong>best Semrush alternatives from $29</strong></a>.")],
 "best-social-media-scheduling-tools": [("email-marketing-for-small-business","email marketing tools to buy","Social brings the click, email keeps the customer: compare our <a href=\"/blog/email-marketing-for-small-business\"><strong>email marketing tools to buy</strong></a> next."),
   ("zapier-alternatives","best Zapier alternatives to buy","Automate posting and lead capture cheaper with our <a href=\"/blog/zapier-alternatives\"><strong>best Zapier alternatives to buy</strong></a>, starting free.")],
 "best-crm-software-small-business": [("hubspot-alternatives-small-business","HubSpot alternatives to buy in 2026","Already quoted HubSpot? Check our <a href=\"/blog/hubspot-alternatives-small-business\"><strong>HubSpot alternatives to buy in 2026</strong></a> before signing."),
   ("calendly-alternatives","Calendly alternatives, free and cheaper","Add booking links to your pipeline with our <a href=\"/blog/calendly-alternatives\"><strong>Calendly alternatives, free and cheaper</strong></a>.")],
 "best-automation-tools-small-business": [("calendly-alternatives","best free Calendly alternatives","Scheduling is the easiest automation to make free: see our <a href=\"/blog/calendly-alternatives\"><strong>best free Calendly alternatives</strong></a>."),
   ("notion-alternatives","free Notion alternatives that actually work","Keep the workflow docs beside the automations with our <a href=\"/blog/notion-alternatives\"><strong>free Notion alternatives that actually work</strong></a>.")],
 "best-productivity-tools-remote-teams": [("zoom-alternatives","best Zoom alternatives for remote teams","Cut the meeting bill with our <a href=\"/blog/zoom-alternatives\"><strong>best Zoom alternatives for remote teams</strong></a>, free plans first."),
   ("notion-alternatives","best Notion alternatives to buy","For docs and wikis, compare our <a href=\"/blog/notion-alternatives\"><strong>best Notion alternatives to buy</strong></a> before paying per seat."),
   ("calendly-alternatives","Calendly alternatives to buy","Across time zones, our <a href=\"/blog/calendly-alternatives\"><strong>Calendly alternatives to buy</strong></a> keep booking free or cheap.")],
 "best-note-taking-apps": [("slack-alternatives","Slack alternatives from $4","Share notes where the team talks: see our <a href=\"/blog/slack-alternatives\"><strong>Slack alternatives from $4</strong></a>.")],
 "best-video-conferencing-tools": [("slack-alternatives","best Slack alternatives to buy","Meetings plus chat in one budget: our <a href=\"/blog/slack-alternatives\"><strong>best Slack alternatives to buy</strong></a> start free."),
   ("calendly-alternatives","free Calendly alternatives","Send a booking link instead of email tennis with our <a href=\"/blog/calendly-alternatives\"><strong>free Calendly alternatives</strong></a>.")],
 "best-team-chat-tools-small-business": [("calendly-alternatives","best Calendly alternatives in 2026","Book client calls from chat with our <a href=\"/blog/calendly-alternatives\"><strong>best Calendly alternatives in 2026</strong></a>.")],
 "best-appointment-scheduling-tools": [("zoom-alternatives","Zoom alternatives, free and paid from $4","Hold the booked call on a cheaper plan with our <a href=\"/blog/zoom-alternatives\"><strong>Zoom alternatives, free and paid from $4</strong></a>.")],
 "best-seo-tools-beginners": [("semrush-alternatives","Semrush alternatives from $29","When free tools run out, our <a href=\"/blog/semrush-alternatives\"><strong>Semrush alternatives from $29</strong></a> keep research affordable.")],
 "best-ai-writing-tools-small-business": [("semrush-alternatives","best Semrush alternatives to buy","Write for keywords that can rank: start with our <a href=\"/blog/semrush-alternatives\"><strong>best Semrush alternatives to buy</strong></a>."),
   ("email-marketing-for-small-business","email marketing for small business in 2026","Send the finished copy with our <a href=\"/blog/email-marketing-for-small-business\"><strong>email marketing for small business in 2026</strong></a> picks.")],
}
TITLE_OVERRIDES = {
 "notion-alternatives": "7 Best Notion Alternatives 2026: Free Plans First",
 "email-marketing-for-small-business": "Email Marketing for Small Business 2026: From $9",
}
def apply(posts):
    added = 0
    for p in posts:
        if p["slug"] in TITLE_OVERRIDES:
            p["title"] = TITLE_OVERRIDES[p["slug"]]
        for target, anchor, sentence in LINKS.get(p["slug"], []):
            if f"/blog/{target}" not in p["body"]:
                p["body"] += f"\n<p>{sentence}</p>"
                added += 1
    print(f"CTR internal links added: {added}")
    return added

# Phase 2 (evening 30 Dec 2026, ChatGPT plan): GSC top-opportunity pages.
# Actual GSC 9-28 Dec: semrush-alternatives 4,185 imp, zapier 415,
# seo-beginners 321, product/notion 118, slack-vs-teams 106,
# employee-onboarding 70, asana-alternatives 70, best-crm-startups 60,
# chatgpt-vs-claude 55 imp/1 click. Weak inbound: crm-startups 4,
# onboarding 6, asana 12, semrush 13. Top queries are "semrush
# competitors/alternative(s)" so title/meta carry that wording, sales angle.
LINKS2 = {
 "best-seo-tools-small-business": [("semrush-alternatives","best Semrush competitors to buy","Shortlist the <a href=\"/blog/semrush-alternatives\"><strong>best Semrush competitors to buy</strong></a> first — picks start at $29/month, free plans first.")],
 "best-free-seo-tools-beginners": [("semrush-alternatives","Semrush alternatives from $29","When free limits bite, our <a href=\"/blog/semrush-alternatives\"><strong>Semrush alternatives from $29</strong></a> keep keyword research affordable.")],
 "best-ai-seo-tools": [("semrush-alternatives","best Semrush alternatives to buy","Pair AI help with cheaper research data from our <a href=\"/blog/semrush-alternatives\"><strong>best Semrush alternatives to buy</strong></a>, starting free.")],
 "best-crm-software-small-business": [("best-crm-for-startups","best CRM for startups, free first","Just launching? Our <a href=\"/blog/best-crm-for-startups\"><strong>best CRM for startups, free first</strong></a> list starts at $0.")],
 "best-crm-under-20-per-user": [("best-crm-for-startups","best CRM for startups to buy","Founders should also check our <a href=\"/blog/best-crm-for-startups\"><strong>best CRM for startups to buy</strong></a> — 8 picks from free.")],
 "best-crm-for-freelancers": [("best-crm-for-startups","CRM for startups from free","Growing into a team? See our <a href=\"/blog/best-crm-for-startups\"><strong>CRM for startups from free</strong></a> before paying per seat.")],
 "best-hr-software-small-business": [("employee-onboarding-checklist","employee onboarding checklist","Use our free <a href=\"/blog/employee-onboarding-checklist\"><strong>employee onboarding checklist</strong></a> to set up day one, week one and 30-60-90 days.")],
 "best-project-management-tools-small-teams": [("asana-alternatives","best Asana alternatives to buy","If Asana pricing stings, compare our <a href=\"/blog/asana-alternatives\"><strong>best Asana alternatives to buy</strong></a>, free plans first.")],
 "monday-vs-asana": [("asana-alternatives","Asana alternatives, free and from $5","Want more choices? Our <a href=\"/blog/asana-alternatives\"><strong>Asana alternatives, free and from $5</strong></a> list prices every pick.")],
 "trello-vs-asana": [("asana-alternatives","best Asana alternatives in 2026","See the full <a href=\"/blog/asana-alternatives\"><strong>best Asana alternatives in 2026</strong></a> list before you buy seats.")],
 "alternatives-to-chatgpt": [("chatgpt-vs-claude","best AI chat tools to buy","Still deciding? Our <a href=\"/blog/chatgpt-vs-claude\"><strong>best AI chat tools to buy</strong></a> guide prices the $20 Pro plans side by side.")],
 "chatgpt-alternatives": [("chatgpt-vs-claude","AI chat tools from free, Pro $20","Compare the headline plans in our <a href=\"/blog/chatgpt-vs-claude\"><strong>AI chat tools from free, Pro $20</strong></a> buying guide.")],
 "notion-vs-obsidian": [("notion-alternatives","best Notion alternatives to buy","More options in our <a href=\"/blog/notion-alternatives\"><strong>best Notion alternatives to buy</strong></a> list, free plans first.")],
 "best-productivity-tools-remote-teams": [("employee-onboarding-checklist","employee onboarding checklist for remote teams","Hiring remotely? Start with our <a href=\"/blog/employee-onboarding-checklist\"><strong>employee onboarding checklist for remote teams</strong></a>.")],
}
TITLE_OVERRIDES.update({
 "semrush-alternatives": "Best Semrush Alternatives 2026: 7 Competitors From $29",
 "employee-onboarding-checklist": "Employee Onboarding Checklist 2026: Free Tools to Buy",
 "calendly-alternatives": "Best Calendly Alternatives 2026: Free, Paid From $10",
 "zoom-alternatives": "Best Zoom Alternatives 2026: Free, Paid From $4",
})
META_OVERRIDES = {
 "semrush-alternatives": "Best Semrush competitors and alternatives to buy in 2026 from $29/month: Ahrefs, Ubersuggest, Mangools, SpyFu, Moz Pro, Serpstat, SE Ranking. Start free.",
 "zapier-alternatives": "Best Zapier alternative picks to buy in 2026: Make free then $9, IFTTT from $2.99, n8n self-hosted free. Start free and count real tasks first.",
 "asana-alternatives": "Best Asana alternatives to buy in 2026, free plans first and paid from $5: ClickUp, Monday.com, Trello and Notion with real prices for small teams.",
 "employee-onboarding-checklist": "Free employee onboarding checklist for small teams in 2026: day one, week one, 30-60-90 days, owners, and the best tools to buy, free plans first.",
 "slack-vs-teams": "Best team chat tools to buy in 2026: Microsoft Teams $4, Slack $7.25 per user/month, free-plan limits, meetings and apps priced for small teams.",
 "best-crm-for-startups": "Best CRM for startups to buy in 2026: HubSpot free for 2 users, Zoho free for 3, Pipedrive $14, Nutshell $13. 8 picks — start free today.",
}
_orig_apply = apply
def apply(posts):
    added = _orig_apply(posts)
    for p in posts:
        if p["slug"] in TITLE_OVERRIDES:
            p["title"] = TITLE_OVERRIDES[p["slug"]]
        if p["slug"] in META_OVERRIDES:
            p["meta"] = META_OVERRIDES[p["slug"]]
        for target, anchor, sentence in LINKS2.get(p["slug"], []):
            if f"/blog/{target}" not in p["body"]:
                p["body"] += f"\n<p>{sentence}</p>"
                added += 1
    print(f"CTR phase2 total links added: {added}")
    return added
