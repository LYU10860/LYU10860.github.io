# -*- coding: utf-8 -*-
"""P0 站点升级补丁（一次性作业，跑完自动从仓库移除）

做三件事：
1. 每个产品页 Product JSON-LD 补 offers（availability / priceSpecification / seller）
2. 全站 Mu Lan Yun Furniture 组织实体统一补 legalName / alternateName / sameAs
3. 品类集合页卡片图 jpg 换成同名 -400.webp

幂等：重复执行不会二次改动。
用法: python p0_patch.py <repo_root> [--apply] [--assert]
"""
import os, re, io, sys, json

SITE = "https://mulanyunfactory.com/"
LEGAL = "Ganzhou Tianzhilan Furniture Co., Ltd."
ALT = "赣州天之蓝家具有限公司"
ORG_NAME = "Mu Lan Yun Furniture"
FB = [
    "https://www.facebook.com/profile.php?id=61593369790654",
    "https://www.facebook.com/profile.php?id=61559701227463",
]

SCRIPT_RE = re.compile(r'(?s)(<script type="application/ld\+json">)(.*?)(</script>)')
IMG_RE = re.compile(r'<img\b[^>]*\bsrc="[^"]+"')

ROOT = None


def offers_for(page_url):
    return {
        "@type": "Offer",
        "url": page_url,
        "availability": "https://schema.org/InStock",
        "itemCondition": "https://schema.org/NewCondition",
        "businessFunction": "http://purl.org/goodrelations/v1#Sell",
        "priceCurrency": "USD",
        "priceSpecification": {
            "@type": "PriceSpecification",
            "priceCurrency": "USD",
            "valueAddedTaxIncluded": False,
            "description": "Price on request",
        },
        "seller": {
            "@type": "Organization",
            "name": LEGAL,
            "alternateName": ALT,
            "url": SITE,
        },
    }


def is_target_org(obj):
    if not isinstance(obj, dict):
        return False
    t = obj.get("@type")
    types = t if isinstance(t, list) else [t]
    if "Organization" not in types:
        return False
    return obj.get("name") == ORG_NAME


def upgrade_org(obj):
    changed = False
    if not obj.get("legalName"):
        obj["legalName"] = LEGAL
        changed = True
    if not obj.get("alternateName"):
        obj["alternateName"] = ALT
        changed = True
    same = obj.get("sameAs")
    if isinstance(same, str):
        same = [same]
    if not isinstance(same, list):
        same = []
    for u in FB:
        if u not in same:
            same.append(u)
            changed = True
    if same and obj.get("sameAs") != same:
        obj["sameAs"] = same
        changed = True
    return changed


def walk_orgs(node, stats):
    changed = False
    if isinstance(node, dict):
        if is_target_org(node):
            if upgrade_org(node):
                stats["org_upgraded"] += 1
                changed = True
        for v in node.values():
            if isinstance(v, (dict, list)):
                if walk_orgs(v, stats):
                    changed = True
    elif isinstance(node, list):
        for v in node:
            if isinstance(v, (dict, list)):
                if walk_orgs(v, stats):
                    changed = True
    return changed


def dump(obj):
    return "\n" + json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def patch_html(path, rel, apply, stats):
    txt = io.open(path, encoding="utf-8").read()
    orig = txt
    page_url = SITE + rel.replace("\\", "/")

    def repl(m):
        head, body, tail = m.group(1), m.group(2), m.group(3)
        stripped = body.strip()
        if not stripped.startswith("{"):
            return m.group(0)
        try:
            obj = json.loads(stripped)
        except Exception:
            stats["json_bad"] += 1
            return m.group(0)
        if not isinstance(obj, dict):
            return m.group(0)
        changed = False
        if obj.get("@type") == "Product" and "offers" not in obj:
            obj["offers"] = offers_for(page_url)
            changed = True
            stats["offers_added"] += 1
        if walk_orgs(obj, stats):
            changed = True
        if not changed:
            return m.group(0)
        return head + dump(obj) + tail

    txt = SCRIPT_RE.sub(repl, txt)

    if rel.replace("\\", "/").startswith("collections/"):
        page_dir = os.path.dirname(path)

        def img_repl(m):
            tag = m.group(0)
            ms = re.search(r'\bsrc="([^"]+)"', tag)
            if not ms:
                return tag
            s = ms.group(1)
            if "assets/products/" not in s or s.endswith("-400.webp"):
                return tag
            ext = os.path.splitext(s)[1].lower()
            if ext not in (".jpg", ".jpeg", ".png", ".webp"):
                return tag
            new_s = s.rsplit(".", 1)[0] + "-400.webp"
            if s.startswith("http"):
                cand = os.path.join(ROOT, new_s.split("mulanyunfactory.com/", 1)[-1].replace("/", os.sep))
            else:
                cand = os.path.normpath(os.path.join(page_dir, new_s))
            if not os.path.exists(cand):
                stats["img_no_400"] += 1
                return tag
            stats["img_swapped"] += 1
            return tag.replace('src="%s"' % s, 'src="%s"' % new_s)

        txt = IMG_RE.sub(img_repl, txt)

    if txt != orig:
        stats["files_changed"] += 1
        if apply:
            with io.open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(txt)
    return txt


def assert_state():
    probs = []
    prod = os.path.join(ROOT, "products")
    pfiles = [f for f in os.listdir(prod) if f.endswith(".html")]
    no_offers = [f for f in pfiles
                 if '"offers"' not in io.open(os.path.join(prod, f), encoding="utf-8").read()]
    if no_offers:
        probs.append("products without offers: %d %s" % (len(no_offers), no_offers[:5]))
    cdir = os.path.join(ROOT, "collections")
    bad_card = []
    for f in sorted(os.listdir(cdir)):
        if not f.endswith(".html"):
            continue
        t = io.open(os.path.join(cdir, f), encoding="utf-8").read()
        for m in re.finditer(r'<img[^>]*src="([^"]+)"', t):
            s = m.group(1)
            if "assets/products/" in s and not s.endswith("-400.webp"):
                bad_card.append((f, s))
    if bad_card:
        probs.append("cards not -400.webp: %d %s" % (len(bad_card), bad_card[:3]))
    print("assert: products=%d collection_card_bad=%d" % (len(pfiles), len(bad_card)))
    if probs:
        print("ASSERT FAIL")
        for p in probs:
            print("  -", p)
        sys.exit(3)
    print("ASSERT OK")


def main():
    global ROOT
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    ROOT = os.path.abspath(args[0] if args else ".")
    apply = "--apply" in sys.argv
    stats = dict(files_changed=0, offers_added=0, org_upgraded=0, img_swapped=0,
                 img_no_400=0, json_bad=0)
    targets = []
    for sub in ("products", "collections"):
        d = os.path.join(ROOT, sub)
        if os.path.isdir(d):
            for f in sorted(os.listdir(d)):
                if f.endswith(".html"):
                    targets.append(os.path.join(d, f))
    for f in sorted(os.listdir(ROOT)):
        if f.endswith(".html"):
            targets.append(os.path.join(ROOT, f))

    for p in targets:
        patch_html(p, os.path.relpath(p, ROOT), apply, stats)
    print(json.dumps(stats, ensure_ascii=False, indent=2))

    bad = []
    for p in targets:
        t = io.open(p, encoding="utf-8").read()
        for m in SCRIPT_RE.finditer(t):
            b = m.group(2).strip()
            if not b.startswith("{"):
                continue
            try:
                json.loads(b)
            except Exception as e:
                bad.append((os.path.relpath(p, ROOT), str(e)[:80]))
    print("jsonld invalid blocks:", len(bad))
    for x in bad[:10]:
        print("  ", x)
    if bad:
        sys.exit(2)

    if "--assert" in sys.argv:
        assert_state()


if __name__ == "__main__":
    main()
