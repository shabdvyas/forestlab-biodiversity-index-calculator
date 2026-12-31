"""ForestLab Biodiversity Index Calculator."""
import math
from collections import Counter

def shannon(counts):
    total = sum(counts.values())
    return -sum((c/total) * math.log(c/total) for c in counts.values() if c > 0)

def simpson(counts):
    total = sum(counts.values())
    dominance = sum((c/total)**2 for c in counts.values())
    return 1 - dominance, dominance

def pielou(counts):
    richness = len([c for c in counts.values() if c > 0])
    if richness <= 1:
        return 0.0
    return shannon(counts) / math.log(richness)

def margalef(counts):
    total = sum(counts.values())
    return (len(counts) - 1) / math.log(total) if total > 1 else 0.0

def analyse(name, counts):
    total = sum(counts.values())
    simp, dom = simpson(counts)
    ranked = Counter(counts).most_common()
    rare = [sp for sp, c in counts.items() if c / total < 0.02]
    return {"plot":name,"individuals":total,"richness":len(counts),
            "shannon":round(shannon(counts),3),"simpson":round(simp,3),
            "dominance":round(dom,3),"evenness":round(pielou(counts),3),
            "margalef":round(margalef(counts),3),
            "dominant":ranked[0],"rare":rare}

def verdict(result):
    h = result["shannon"]
    if h >= 2.5: return "Very diverse - healthy forest"
    if h >= 1.8: return "Moderately diverse"
    if h >= 1.0: return "Low diversity - monitor"
    return "Very low diversity - restoration advised"

def main():
    plots = {
        "Primary forest": {"sal":42,"teak":18,"mahua":15,"jamun":12,"bamboo":30,"neem":9,"peepal":7,"arjun":11},
        "Plantation": {"teak":180,"bamboo":20,"neem":5},
        "Restored patch": {"sal":25,"jamun":20,"neem":18,"peepal":14,"arjun":16,"mahua":10,"bamboo":22},
    }
    results = [analyse(name, counts) for name, counts in plots.items()]
    for r in results:
        print(f"\n{r['plot']}: {r['individuals']} individuals, {r['richness']} species")
        print(f" Shannon={r['shannon']} Simpson={r['simpson']} Evenness={r['evenness']} Margalef={r['margalef']}")
        print(f" Dominant: {r['dominant'][0]} ({r['dominant'][1]}), rare: {r['rare'] or 'none'}")
        print(f" Verdict: {verdict(r)}")
    best = max(results, key=lambda r: r["shannon"])
    print(f"\nMost diverse plot: {best['plot']} (H'={best['shannon']})")

def jaccard_similarity(counts_a, counts_b):
    set_a, set_b = set(counts_a), set(counts_b)
    union = set_a | set_b
    return round(len(set_a & set_b) / len(union), 3) if union else 0.0

def extra_demo():
    a = {"sal": 10, "teak": 5, "neem": 3}
    b = {"sal": 8, "jamun": 6, "neem": 2}
    print(f"Jaccard similarity sample plots: {jaccard_similarity(a, b)}")
    print(f"Shared species: {sorted(set(a) & set(b))}")

if __name__ == "__main__":
    main()
    extra_demo()
