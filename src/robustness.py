"""Simple, label-preserving URL perturbations for the robustness evaluation.

Applied to PHISHING test URLs only: we measure how much recall drops
when an attacker makes small cosmetic changes. Threat model: black-box attacker
who controls the phishing URL string but not the model or the training data.
"""
import random

HOMOGLYPHS = {"o": "0", "l": "1", "i": "1", "e": "3", "a": "4", "s": "5"}


def homoglyph(url, rng, rate=0.1):
    return "".join(HOMOGLYPHS[c] if c in HOMOGLYPHS and rng.random() < rate else c for c in url)


def add_subdomain(url, rng):
    word = rng.choice(["secure", "login", "account", "www", "support", "verify"])
    if "://" in url:
        scheme, rest = url.split("://", 1)
        return f"{scheme}://{word}.{rest}"
    return f"{word}.{url}"


def add_benign_path(url, rng):
    return url.rstrip("/") + "/" + rng.choice(["index.html", "home", "about", "en/"])


def force_https(url, rng):
    return "https://" + url.split("://", 1)[1] if url.startswith("http://") else url


PERTURBATIONS = {
    "homoglyph": homoglyph,
    "add_subdomain": add_subdomain,
    "benign_path": add_benign_path,
    "force_https": force_https,
}


def perturb(urls, name, seed=0):
    rng = random.Random(seed)
    fn = PERTURBATIONS[name]
    return [fn(u, rng) for u in urls]
