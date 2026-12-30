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
