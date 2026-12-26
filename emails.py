"""The 12 emails. Every company and person is made up.

All addresses end in .example, a domain reserved for examples, so nothing here
can ever point to a real website. Real and scam emails are mixed so that the id
in the page address does not give the answer away.
"""

# Shown to players before they start, so they can judge senders fairly.
KNOWN_SENDERS = [
    ("Northvale", "northvale.example", "Your employer"),
    ("Swiftpost", "swiftpost.example", "Delivers your parcels"),
    ("Brightdesk", "brightdesk.example", "Supplies your office furniture"),
]
BOSS = "Priya Shah"

EMAILS = [
    {
        "id": 1,
        "sender": "Northvale IT Support",
        "address": "support@northvale.example",
        "subject": "Your password expires in 7 days",
        "body": "Hi,\n\nYour Northvale password expires in 7 days. When you have a moment, "
                "open the staff portal the way you normally do and choose Settings > Password.\n\n"
                "We will never ask you to send us your password.\n\nNorthvale IT Support",
        "button": None, "link": None,
        "is_scam": 0, "trick": None,
        "clues": ["The sender uses the real domain, northvale.example.",
                  "There is no link. It tells you to open the portal yourself.",
                  "You get a week, so there is no pressure."],
    },
    {
        "id": 2,
        "sender": "Swiftpost Deliveries",
        "address": "notice@swiftpost-redelivery.example",
        "subject": "We couldn't deliver your parcel",
        "body": "Hello,\n\nWe tried to deliver your parcel but the address was incomplete. "
                "A redelivery fee of 1.45 applies.\n\nPlease confirm your address and pay the fee "
                "to arrange a new delivery.\n\nSwiftpost",
        "button": "Arrange redelivery", "link": "swiftpost.parcel-fees.example/pay",
        "is_scam": 1, "trick": "fake delivery",
        "clues": ["The sender is swiftpost-redelivery.example, not swiftpost.example.",
                  "The link really belongs to parcel-fees.example. 'swiftpost' at the front is decoration.",
                  "The small fee is there to collect your card details.",
                  "There is no tracking number."],
    },
    {
        "id": 3,
        "sender": "Brightdesk Accounts",
        "address": "accounts@brightdesk.example",
        "subject": "Receipt for order BD-2210",
        "body": "Hello,\n\nThank you for your payment of 240.00 for two desk lamps, order BD-2210. "
                "This is your receipt, and nothing more is due.\n\n"
                "You can see past orders in your Brightdesk account.\n\nBrightdesk Accounts",
        "button": "View order", "link": "brightdesk.example/orders/BD-2210",
        "is_scam": 0, "trick": None,
        "clues": ["The sender and the link both use brightdesk.example.",
                  "It confirms a payment and does not ask for one.",
                  "It gives a specific order number and items."],
    },
    {
        "id": 4,
        "sender": "Priya Shah",
        "address": "priya.shah.northvale@quickmail.example",
        "subject": "Quick favour",
        "body": "Hi,\n\nAre you at your desk? I'm in meetings all afternoon and need some gift cards "
                "for a client. Could you buy four and reply with photos of the codes? "
                "I'll make sure you're paid back.\n\nPlease keep it between us, it's a surprise.\n\nPriya",
        "button": None, "link": None,
        "is_scam": 1, "trick": "fake boss",
        "clues": ["The name is your boss's, but the address is a quickmail.example account.",
                  "Gift card codes are as good as cash and can't be traced or refunded.",
                  "Asking for secrecy stops you checking with anyone."],
    },
    {
        "id": 5,
        "sender": "Northvale IT Support",
        "address": "support@northvale-helpdesk.example",
        "subject": "Confirm your password reset",
        "body": "Hi,\n\nWe received a request to reset your Northvale password. "
                "If this wasn't you, sign in below to cancel the request and keep your "
                "current password.\n\nNorthvale IT Support",
        "button": "Cancel request", "link": "northvale.account-verify.example/login",
        "is_scam": 1, "trick": "password reset",
        "clues": ["The sender is northvale-helpdesk.example, not northvale.example.",
                  "The link really belongs to account-verify.example.",
                  "A real reset you didn't ask for can be ignored. You don't need to sign in to cancel it."],
    },
    {
        "id": 6,
        "sender": "Priya Shah",
        "address": "priya.shah@northvale.example",
        "subject": "Can you look at the slides before 3?",
        "body": "Hi,\n\nSorry for the short notice. Could you check slides 4 to 6 of the team update "
                "before our 3 o'clock? They're in the usual shared folder.\n\nThanks,\nPriya",
        "button": None, "link": None,
        "is_scam": 0, "trick": None,
        "clues": ["The address is your boss's real one at northvale.example.",
                  "It is rushed, but it asks for normal work and nothing secret.",
                  "It points to a folder you already use, with no link or attachment."],
    },
    {
        "id": 7,
        "sender": "Swiftpost",
        "address": "tracking@swiftpost.example",
        "subject": "Your parcel arrives tomorrow",
        "body": "Hello,\n\nParcel SP-884120 is due tomorrow between 10:00 and 14:00. "
                "You don't need to do anything.\n\nIf you'll be out, you can choose a safe place "
                "for us to leave it.\n\nSwiftpost",
        "button": "Track parcel", "link": "swiftpost.example/track/SP-884120",
        "is_scam": 0, "trick": None,
        "clues": ["The sender and the link both use swiftpost.example.",
                  "It includes a tracking number.",
                  "It doesn't ask for money or personal details."],
    },
    {
        "id": 8,
        "sender": "Northvale Security",
        "address": "alerts@northvale-security.example",
        "subject": "Your account will be locked in 30 minutes",
        "body": "Hello,\n\nWe noticed unusual activity on your account. It will be locked in 30 minutes "
                "and unsaved work may be lost.\n\nReview the activity now to keep your access.\n\n"
                "Northvale Security",
        "button": "Review activity", "link": "northvale-security.example/review",
        "is_scam": 1, "trick": "urgency",
        "clues": ["The sender is northvale-security.example, not northvale.example.",
                  "The 30 minute limit is there to make you act before you check.",
                  "It never says what the unusual activity was."],
    },
    {
        "id": 9,
        "sender": "Brightdesk Accounts",
        "address": "accounts@brightdesk-billing.example",
        "subject": "Invoice BD-2247 and new bank details",
        "body": "Hello,\n\nInvoice BD-2247 for 1,860.00 is ready. Please note that our bank details have "
                "changed, so use the account shown on this invoice for all future payments.\n\n"
                "Kind regards,\nBrightdesk Accounts",
        "button": "Open invoice", "link": "brightdesk-billing.example/BD-2247",
        "is_scam": 1, "trick": "fake invoice",
        "clues": ["The sender is brightdesk-billing.example, not brightdesk.example.",
                  "New bank details by email are a classic sign of invoice fraud. "
                  "Call the supplier on a number you already have.",
                  "It doesn't say what the invoice is for."],
    },
    {
        "id": 10,
        "sender": "Northvale HR",
        "address": "hr@northvale.example",
        "subject": "Reminder: book your remaining leave",
        "body": "Hi all,\n\nPlease book any remaining leave by the end of the month so managers can plan "
                "cover. You can do this on the staff portal.\n\nThanks,\nNorthvale HR",
        "button": "Open staff portal", "link": "portal.northvale.example/leave",
        "is_scam": 0, "trick": None,
        "clues": ["The sender uses northvale.example.",
                  "The link ends in northvale.example, so 'portal' is a genuine part of the company's site.",
                  "The deadline is reasonable and the request is routine."],
    },
    {
        "id": 11,
        "sender": "Northvale Staff Rewards",
        "address": "rewards@staff-prizes.example",
        "subject": "You've been picked in the staff prize draw",
        "body": "Congratulations!\n\nYour name was drawn in this month's staff prize draw and you've won "
                "a 200.00 shopping voucher.\n\nConfirm your home address and date of birth and "
                "we'll send it to you.\n\nStaff Rewards Team",
        "button": "Claim voucher", "link": "staff-prizes.example/claim",
        "is_scam": 1, "trick": "prize",
        "clues": ["The sender is staff-prizes.example, not northvale.example.",
                  "You won a draw you never entered.",
                  "A voucher doesn't need your date of birth. That helps with identity theft."],
    },
    {
        "id": 12,
        "sender": "Northvale HR",
        "address": "hr@northvale.example",
        "subject": "Thank you: a voucher for the summer survey",
        "body": "Hi,\n\nThanks for filling in the summer staff survey. As promised, everyone who took part "
                "gets a 10.00 canteen voucher.\n\nIt has already been added to your staff card, "
                "so there's nothing to claim.\n\nNorthvale HR",
        "button": None, "link": None,
        "is_scam": 0, "trick": None,
        "clues": ["The sender uses northvale.example.",
                  "It mentions a reward, but doesn't ask you for anything.",
                  "There is no link and no request for details."],
    },
]

EMAILS_BY_ID = {email["id"]: email for email in EMAILS}
