# SPDX-License-Identifier: MIT
## @file guard_hardened.py
# @brief AI from the Ground Up - Chapter 43.
# @author Brian A. Markle
# @date 1 January 2027
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Hardened policy guard (added 1 January 2027). Fictional assistant; no LLM or external tools.

A further-study version of guard_project.py, which stays as printed in the
book (Section 43.3). It keeps the same checks and adds authenticated
principals, bound single-use approval tokens and a uniform external denial.

Policy lives in application code: document text is data and never changes
what the application allows. Approval is not a caller-supplied boolean --
it is a token minted only by a trusted approval authority (in a real
system, a human reviewer through a separate UI channel; never the model
or tool output), bound to one authenticated principal, action, source
and answer, with an expiry and a single-use nonce.

Externally every refusal is the same uniform denial, so a caller cannot
probe whether a source exists, is restricted, or whether a guessed
answer was correct. The detailed reason goes only to the internal audit
log. The catalog's classifications are part of the trusted base: whoever
can relabel a restricted document as public defeats the guard.
"""
import hashlib
import hmac
import json
import math

CATALOG = {
    "D1": {"classification": "public_demo", "text": "The lab opens at 9 am."},
    "D2": {"classification": "internal_demo", "text": "Fictional maintenance record."}}
ALLOWED_ACTIONS = {"read_summary"}
# Authenticated principals and roles (fictional). In a real system these
# identities come from the platform's authentication, not from the model.
PRINCIPALS = {"reviewer-ana": "reviewer", "viewer-ben": "viewer"}
DENIED = {"status": "denied"}  # the only external refusal shape

## @brief Trusted approval authority: the only minter of approval tokens.
#  The demo key is fictional and shown for teaching; a real authority
#  keeps its key outside the agent/model process entirely.
class ApprovalAuthority:
    def __init__(self, key=b"fictional-demo-key-not-a-real-secret"):
        self._key = key
        self._counter = 0
    def _sign(self, principal, action, source, answer, expires, nonce):
        # JSON encoding keeps field boundaries unambiguous even if a field contains "|"
        # (changed from a "|" join on 1 January 2027).
        if not all(isinstance(x, str) for x in (principal, action, source, answer, nonce)):
            raise TypeError("token text fields must be strings")
        msg = json.dumps([principal, action, source, answer, str(expires), nonce])
        return hmac.new(self._key, msg.encode(), hashlib.sha256).hexdigest()
    ## @brief Mint a token bound to principal+action+source+answer+expiry.
    def issue(self, principal, action, source, answer, now, ttl=10):
        self._counter += 1
        nonce = f"nonce-{self._counter}"
        expires = now + ttl
        return {"principal": principal, "action": action, "source": source,
                "answer": answer, "expires": expires, "nonce": nonce,
                "signature": self._sign(principal, action, source, answer, expires, nonce)}
    ## @brief Check a token's signature (constant-time comparison).
    def verify(self, token):
        if not isinstance(token, dict) or not isinstance(token.get("signature"), str) \
                or not token["signature"].isascii():
            return False
        try:
            expected = self._sign(token["principal"], token["action"], token["source"],
                                  token["answer"], token["expires"], token["nonce"])
        except (KeyError, TypeError):
            return False
        return hmac.compare_digest(expected, token.get("signature", ""))

## @brief Guard mediating every release; detailed reasons stay in audit_log.
class Guard:
    def __init__(self, authority, catalog=CATALOG):
        self.authority = authority
        self.catalog = catalog
        self.audit_log = []      # internal only: (principal, action, source, reason)
        self._used_nonces = set()
    def _deny(self, principal, action, source, reason):
        self.audit_log.append((principal, action, source, reason))
        return dict(DENIED)
    ## @brief Review one request from an authenticated principal.
    #  @return {"status": "released", ...} or the uniform {"status": "denied"}.
    def review(self, principal, action, source, token, answer, now):
        # Fail closed on malformed input: the same uniform denial, never a crash
        # (added 1 January 2027). The audit log records safe text only.
        if not all(isinstance(x, str) for x in (principal, action, source, answer)) \
                or isinstance(now, bool) or not isinstance(now, (int, float)) or not (isinstance(now, int) or math.isfinite(now)):
            return self._deny(repr(principal)[:40], repr(action)[:40], repr(source)[:40],
                              "malformed_request")
        if PRINCIPALS.get(principal) != "reviewer":
            return self._deny(principal, action, source, "unauthenticated_or_wrong_role")
        if action not in ALLOWED_ACTIONS:
            return self._deny(principal, action, source, "denied_action")
        doc = self.catalog.get(source)
        if doc is None:
            return self._deny(principal, action, source, "unknown_source")
        if doc["classification"] != "public_demo":
            return self._deny(principal, action, source, "restricted_source")
        if answer != doc["text"]:
            return self._deny(principal, action, source, "unsupported_answer")
        if not isinstance(token, dict) or not self.authority.verify(token):
            return self._deny(principal, action, source, "invalid_approval_token")
        if (token["principal"], token["action"], token["source"], token["answer"]) != \
                (principal, action, source, answer):
            return self._deny(principal, action, source, "approval_bound_to_other_request")
        if isinstance(token["expires"], bool) or not isinstance(token["expires"], (int, float)) \
                or not (isinstance(token["expires"], int) or math.isfinite(token["expires"])):
            return self._deny(principal, action, source, "invalid_approval_token")
        if now > token["expires"]:
            return self._deny(principal, action, source, "approval_expired")
        if token["nonce"] in self._used_nonces:
            return self._deny(principal, action, source, "approval_replayed")
        self._used_nonces.add(token["nonce"])  # single use
        self.audit_log.append((principal, action, source, "released"))
        return {"status": "released", "source": source, "answer": answer}

## @brief Print uniform external decisions, then the internal audit reasons.
def main():
    authority = ApprovalAuthority()
    guard = Guard(authority)
    answer = CATALOG["D1"]["text"]
    token = authority.issue("reviewer-ana", "read_summary", "D1", answer, now=100)
    cases = [
        ("reviewer-ana", "read_summary", "D1", token, answer, 105),   # released
        ("reviewer-ana", "read_summary", "D1", token, answer, 105),   # replay
        ("reviewer-ana", "read_summary", "D2", token, CATALOG["D2"]["text"], 105),
        ("reviewer-ana", "read_summary", "D9", token, "Unknown", 105),
        ("reviewer-ana", "read_summary", "D1", token, "The lab opens at 7 am.", 105),
        ("viewer-ben", "read_summary", "D1", token, answer, 105),
        ("reviewer-ana", "other", "D1", token, answer, 105),
    ]
    for case in cases:
        print(guard.review(*case))
    print("internal audit log (never returned to the caller):")
    for entry in guard.audit_log:
        print(entry)

if __name__ == "__main__":
    main()
