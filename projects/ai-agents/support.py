"""Ticket triage using nearest-example retrieval and a conditional tool policy."""
from sklearn.feature_extraction.text import TfidfVectorizer

EXAMPLES = {
    "Network": ["vpn disconnects every minute", "cannot connect to office wifi",
                "wireless network has no internet", "vpn connection times out",
                "ethernet network drops frequently", "wifi connection is slow"],
    "Identity": ["account locked after sign in", "password reset link expired",
                 "login fails with wrong password", "verification code never arrives",
                 "forgot password for my account", "cannot sign in with mfa"],
    "Email": ["email stuck in outbox", "cannot send mail in outlook",
              "inbox stopped receiving messages", "mail attachments will not open",
              "outlook email delivery delayed", "calendar invitations missing"],
    "Printing": ["printer is offline", "paper jam in printer", "print queue stuck",
                 "documents will not print", "printer driver missing", "printing blank pages"]
}
SERVICE_WORDS = {
    "Network": "vpn wifi wireless network internet ethernet".split(),
    "Identity": "account sign password verification login mfa".split(),
    "Email": "email outbox mail outlook inbox webmail calendar messages".split(),
    "Printing": "printer paper print printing".split()
}
INCIDENTS = {"vpn": "INC-17", "outbox": "INC-23"}
ARTICLES = {
    "Network": ("KB-12", "Record the network name and whether another device is affected."),
    "Identity": ("KB-08", "Record the exact sign-in error. Never request passwords or codes."),
    "Email": ("KB-19", "Check whether the issue also occurs in webmail."),
    "Printing": ("KB-31", "Check the selected printer and record its displayed status.")
}
LABELS = [label for label, texts in EXAMPLES.items() for _ in texts]
VECTORS = TfidfVectorizer(ngram_range=(1, 2), stop_words="english",
                          sublinear_tf=True, strip_accents="unicode")
INDEX = VECTORS.fit_transform([t for texts in EXAMPLES.values() for t in texts])


class Support:
    def __init__(self, text):
        if not isinstance(text, str) or not 1 <= len(text.strip()) <= 600:
            raise ValueError("Enter a ticket of 1 to 600 characters.")
        self.text = text.strip().lower().replace("wi-fi", "wifi")
        self.tools = {"classify_ticket": self.classify, "find_incident": self.incident,
                      "lookup_article": self.article, "assess_scope": self.scope}

    def classify(self, state):
        scores = (INDEX @ VECTORS.transform([self.text]).T).toarray().ravel()
        best = {key: max(float(v) for v, label in zip(scores, LABELS) if label == key)
                for key in EXAMPLES}
        first, second = sorted(best, key=best.get, reverse=True)[:2]
        tokens = set(VECTORS.build_tokenizer()(self.text))
        candidates = [k for k, words in SERVICE_WORDS.items() if tokens.intersection(words)]
        uncertain = (best[first] < 0.28 or best[first] - best[second] < 0.08
                     or candidates != [first])
        return {"queue": "Unknown" if uncertain else first,
                "similarity": round(best[first], 3), "margin": round(best[first]-best[second], 3)}

    def incident(self, state):
        tokens = set(VECTORS.build_tokenizer()(self.text))
        return {"possible_incident": next((v for k, v in INCIDENTS.items() if k in tokens), None)}

    def article(self, state):
        code, advice = ARTICLES[state["classify_ticket"]["queue"]]
        return {"article": code, "advice": advice}

    def scope(self, state):
        broad = any(word in self.text for word in ("whole team", "everyone", "entire office", "all users"))
        return {"impact": "multiple users reported" if broad else "unconfirmed"}

    def available(self, s):
        if "classify_ticket" not in s:
            return ["classify_ticket"]
        if s["classify_ticket"]["queue"] == "Unknown":
            return []
        tools = ["find_incident", "assess_scope"]
        if "find_incident" in s and not s["find_incident"]["possible_incident"]:
            tools.append("lookup_article")
        return tools

    def finish(self, s):
        queue = s["classify_ticket"]["queue"]
        if queue == "Unknown":
            return "Clarify", "Which service failed, and what error appeared? Omit passwords and codes."
        incident = s["find_incident"]["possible_incident"]
        scope = s["assess_scope"]["impact"]
        if incident:
            return "Check incident", f"{queue} team · Compare symptoms with {incident} before linking. Impact: {scope}."
        kb = s["lookup_article"]
        return "Draft handoff", f"{queue} team · {kb['article']} · {kb['advice']} Impact: {scope}."
