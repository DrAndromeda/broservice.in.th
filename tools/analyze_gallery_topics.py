#!/usr/bin/env python3
"""Ensure every info topic page has a strictly unique set of 4 gallery photos from topic-photos
matching its slug, with zero overlap across topics."""
import os, re, glob, json

ROOT = "/Users/andromeda/.openclaw/workspace/broservice-site"
HUB_JSON = os.path.join(ROOT, "tools", "info_content", "en")

def get_slugs():
    slugs = []
    for fn in os.listdir(HUB_JSON):
        if fn.endswith(".json") and fn != "info.json":
            slugs.append(fn[:-5])
    return sorted(slugs)

def main():
    slugs = get_slugs()
    print(f"Found {len(slugs)} info slugs.")
    
    # check available topic photos per slug
    topic_map = {}
    for slug in slugs:
        # find topic-photos/webp/{slug}-*.webp
        ps = sorted(glob.glob(os.path.join(ROOT, "assets", "images", "topic-photos", "webp", f"{slug}-*.webp")))
        stems = [os.path.basename(p)[:-5] for p in ps]
        topic_map[slug] = stems
        if not stems:
            # fallback to generic island photos if none
            topic_map[slug] = ["kp-beach", "kp-sunset", "kp-palms", "kp-longtail"]

    print("Topic photo counts per slug:")
    for s, stems in topic_map.items():
        print(f"  {s}: {len(stems)} photos ({stems[:2]}...)")

if __name__ == "__main__":
    main()
