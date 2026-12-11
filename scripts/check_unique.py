import json

with open("blog/posts.json") as f:
    data = json.load(f)

posts = data.get("posts", data) if isinstance(data, dict) else data

new_title = "Scaling Engineering AI Beyond the Pilot Phase: A Change Management Blueprint for Plant Operations"
new_slug = "scaling-engineering-ai-beyond-pilot-change-management-blueprint"

def get_ngrams(text, n=3):
    words = text.lower().split()
    return set(" ".join(words[i:i+n]) for i in range(len(words)-n+1))

new_title_ngrams = get_ngrams(new_title)
new_slug_ngrams = get_ngrams(new_slug.replace("-", " "))

violations = 0
for p in posts:
    title = p.get("title", "")
    slug = p.get("slug", "")
    p_title_ngrams = get_ngrams(title)
    p_slug_ngrams = get_ngrams(slug.replace("-", " "))
    
    t_overlap = new_title_ngrams.intersection(p_title_ngrams)
    s_overlap = new_slug_ngrams.intersection(p_slug_ngrams)
    
    if t_overlap or s_overlap:
        print(f"Match with '{title}' ({slug}) -> Title overlap: {t_overlap}, Slug overlap: {s_overlap}")
        violations += 1

print(f"Verification complete. Total violations: {violations}")
