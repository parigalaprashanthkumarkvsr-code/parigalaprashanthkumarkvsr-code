"""Read-only invoice review. All quantities and INR amounts (paise) are integers."""
from sklearn.feature_extraction.text import TfidfVectorizer

ORDERS = {
    "PO-71": ("V1", "ergonomic office chairs", 10, 320000),
    "PO-72": ("V1", "height adjustable desks", 4, 790000),
    "PO-73": ("V2", "usb c docking stations", 8, 400000)
}
RECEIVED = {"PO-71": 10, "PO-72": 3, "PO-73": 8}
POSTED = {("V1", "R-102")}
# Vendor ID, supplier invoice no., purchase order, description, units, unit price.
INVOICES = {
    "INV-101": ("V1", "R-101", "PO-71", "office chairs", 10, 320000),
    "INV-102": ("V1", "R-102", "PO-71", "office chairs", 10, 320000),
    "INV-103": ("V1", "R-103", "PO-72", "adjustable desks", 4, 810000),
    "INV-104": ("V1", "R-104", None, "office ergonomic chairs", 10, 320000),
    "INV-105": ("V2", "R-105", "PO-71", "docking stations", 8, 400000),
    "INV-106": ("V2", "R-106", "PO-73", "usb c docking stations", 9, 400000)
}


class Billing:
    def __init__(self, invoice):
        if not isinstance(invoice, str) or invoice not in INVOICES:
            raise ValueError("Choose a listed fictional invoice ID.")
        self.invoice = invoice
        self.tools = {"read_invoice": self.read, "check_duplicate": self.duplicate,
                      "lookup_order": self.order, "rank_candidates": self.rank,
                      "read_receipt": self.receipt, "compare_amounts": self.compare}

    def read(self, s):
        keys = ("vendor", "number", "order", "item", "units", "unit_paise")
        return dict(zip(keys, INVOICES[self.invoice]))

    def duplicate(self, s):
        i = s["read_invoice"]
        return {"already_posted": (i["vendor"], i["number"]) in POSTED}

    def order(self, s):
        i = s["read_invoice"]
        row = ORDERS.get(i["order"])
        if not row or row[0] != i["vendor"]:
            return {"verified": False}
        return {"verified": True, "ordered": row[2], "unit_paise": row[3]}

    def rank(self, s):
        i = s["read_invoice"]
        keys = [k for k, v in ORDERS.items() if i["vendor"] == v[0]]
        if not keys:
            return {"suggestion": None}
        tf = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
        index = tf.fit_transform([ORDERS[k][1] for k in keys])
        scores = (index @ tf.transform([i["item"]]).T).toarray().ravel()
        best = int(scores.argmax())
        return {"suggestion": keys[best] if scores[best] >= .5 else None,
                "similarity": round(float(scores[best]), 3)}

    def receipt(self, s):
        return {"received": RECEIVED.get(s["read_invoice"]["order"])}

    def compare(self, s):
        i, po = s["read_invoice"], s["lookup_order"]
        return {"over_order_units": max(0, i["units"] - po["ordered"]),
                "price_delta_paise": (i["unit_paise"] - po["unit_paise"]) * i["units"]}

    def available(self, s):
        if "read_invoice" not in s:
            return ["read_invoice"]
        if s.get("check_duplicate", {}).get("already_posted"):
            return []
        if not s["read_invoice"]["order"]:
            return ["check_duplicate"] if "check_duplicate" not in s else ["rank_candidates"]
        if not {"lookup_order", "check_duplicate"} <= s.keys():
            return ["check_duplicate", "lookup_order"]
        return ["compare_amounts", "read_receipt"] if s["lookup_order"]["verified"] else []

    def finish(self, s):
        if s["check_duplicate"]["already_posted"]:
            return "Duplicate", "The vendor and invoice number already appear together. Request manual review."
        if "rank_candidates" in s:
            candidate = s["rank_candidates"]["suggestion"]
            return "Missing order", ("Ask the buyer to confirm " + candidate + ". A text match is only a lead."
                                     if candidate else "Ask the buyer for the purchase order number.")
        if not s["lookup_order"]["verified"]:
            return "Order mismatch", "The order is missing or belongs to another vendor. Verify the reference."
        delta = s["compare_amounts"]
        received = s["read_receipt"]["received"]
        flags = []
        if delta["price_delta_paise"]:
            flags.append(f"Price difference across billed units: INR {delta['price_delta_paise']/100:+,.2f}.")
        if delta["over_order_units"]:
            flags.append(f"Units above order: {delta['over_order_units']}.")
        if received is None:
            flags.append("Missing delivery record.")
        elif s["read_invoice"]["units"] > received:
            flags.append(f"Billed {s['read_invoice']['units']} units, received {received}.")
        if flags:
            return "Review required", " ".join(flags)
        return "Checks passed", "No exception in the checks performed. Forward to a human reviewer."
