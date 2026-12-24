from pathlib import Path

p = Path("about.html")
src = p.read_text(encoding="utf-8")

EN = [
    "Mu Lan Yun Furniture is based in Ganzhou, Jiangxi Province \u2014 one of central China's key furniture manufacturing clusters, about 300 km from Foshan in Guangdong, the \u201cfurniture-making capital\u201d of China. The location is a genuine advantage: logistics run direct to markets across China and around the world. On the strength of this position, our products have long been recognised and trusted by customers at home and abroad.",
    "We have worked in the furniture industry for about 18 years. We began as a small hand workshop, went through successive plant expansions, and then formally set up an export department \u2014 a steady, solid path of growth. Today we manufacture two product families, solid-wood and panel furniture, in a plant of over 32,000 m\u00b2 with a workforce of more than 500. We hold over 100 proven models in ready stock for customers to choose from freely, and we take OEM / ODM orders from international clients across the board.",
    "Research, development and service capability matter a great deal to us. We have an experienced in-house design team that brings new models to market quickly in line with the demands of different markets, and that gives customers a full-chain solution from product design through to delivery. The plant is equipped with modern, intelligent production machinery, and every process is managed by dedicated staff under strict quality control, so that each piece meets a high quality standard.",
    "On service, we have built a complete one-stop system: order intake, order confirmation, production scheduling, progress follow-up, shipment and customs clearance \u2014 each step handled by a named contact, efficiently and transparently. With 18 years of industry experience behind us, we are better able to help international customers solve the practical problems they meet when sourcing and working with partners in China, and to make cross-border trade easier and smoother.",
    "Along the way we have built long-term, stable relationships with many international customers, and have earned the trust and high regard of customers worldwide through reliable quality, professional service and honest dealing. We look forward to joining hands with more partners at home and abroad to build a better future together.",
]

ZH = [
    "\u4e2d\u56fd\u8d63\u5dde\u6c90\u84dd\u97f5\u5bb6\u5177\u6709\u9650\u516c\u53f8\u5750\u843d\u4e8e\u6c5f\u897f\u7701\u8d63\u5dde\u5e02 \u2014\u2014 \u4e2d\u56fd\u4e2d\u90e8\u91cd\u8981\u7684\u5bb6\u5177\u4ea7\u4e1a\u96c6\u805a\u5730\uff0c\u8ddd\u201c\u4e2d\u56fd\u5bb6\u5177\u5236\u9020\u4e4b\u90fd\u201d\u5e7f\u4e1c\u4f5b\u5c71\u4ec5\u7ea6 300 \u516c\u91cc\uff0c\u5730\u91cc\u4f4d\u7f6e\u4f18\u52bf\u663e\u8457\uff0c\u7269\u6d41\u76f4\u8fbe\u5168\u56fd\u53ca\u5168\u7403\u4e3b\u8981\u5e02\u573a\u3002\u4f9d\u6258\u8fd9\u4f18\u8d8a\u5730\u7406\u4f4d\u7f6e\uff0c\u516c\u53f8\u4ea7\u54c1\u957f\u671f\u83b7\u5f97\u56fd\u5185\u4e0e\u56fd\u9645\u5ba2\u6237\u7684\u5e7f\u6cdb\u8ba4\u53ef\u4e0e\u4fe1\u8d56\u3002",
    "\u516c\u53f8\u6df1\u8015\u5bb6\u5177\u884c\u4e1a\u7ea6 18 \u5e74\uff0c\u524d\u8eab\u4ece\u6700\u521d\u7684\u5c0f\u578b\u624b\u5de5\u4f5c\u574a\u8d77\u6b65\uff0c\u5386\u7ecf\u5de5\u5382\u89c4\u6a21\u6269\u5efa\uff0c\u518d\u5230\u6b63\u5f0f\u6210\u7acb\u5916\u8d38\u4e1a\u52a1\u90e8\uff0c\u8d70\u51fa\u4e86\u4e00\u6761\u7a33\u5065\u800c\u624e\u5b9e\u7684\u53d1\u5c55\u4e4b\u8def\u3002\u76ee\u524d\uff0c\u516c\u53f8\u4e13\u4e1a\u751f\u4ea7\u5b9e\u6728\u5bb6\u5177\u4e0e\u677f\u5f0f\u5bb6\u5177\u4e24\u5927\u54c1\u7c7b\uff0c\u5382\u623f\u9762\u79ef 32000 \u591a\u5e73\u65b9\u3001\u5458\u5de5\u4eba\u6570 500 \u591a\u4eba\uff0c\u62e5\u6709\u767e\u4f59\u6b3e\u6210\u719f\u73b0\u8d27\u4ea7\u54c1\u53ef\u4f9b\u5ba2\u6237\u81ea\u7531\u6311\u9009\uff0c\u540c\u65f6\u5168\u9762\u627f\u63a5\u56fd\u9645\u5ba2\u6237\u7684 OEM / ODM \u5b9a\u5236\u8ba2\u5355\u3002",
    "\u516c\u53f8\u9ad8\u5ea6\u91cd\u89c6\u81ea\u4e3b\u7814\u53d1\u4e0e\u670d\u52a1\u80fd\u529b\uff0c\u62e5\u6709\u4e00\u652f\u7ecf\u9a8c\u4e30\u5bcc\u7684\u7814\u53d1\u8bbe\u8ba1\u56e2\u961f\uff0c\u80fd\u591f\u6839\u636e\u4e0d\u540c\u5e02\u573a\u9700\u6c42\u5feb\u901f\u63a8\u51fa\u65b0\u54c1\uff0c\u5e76\u4e3a\u5ba2\u6237\u63d0\u4f9b\u4ece\u4ea7\u54c1\u8bbe\u8ba1\u5230\u843d\u5730\u7684\u5168\u94fe\u8def\u89e3\u51b3\u65b9\u6848\u3002\u5de5\u5382\u914d\u5907\u667a\u80fd\u73b0\u4ee3\u5316\u751f\u4ea7\u8bbe\u5907\uff0c\u5404\u9053\u5de5\u5e8f\u5747\u7531\u4e13\u4e1a\u4eba\u5458\u4e25\u683c\u7ba1\u7406\u54c1\u63a7\uff0c\u786e\u4fdd\u6bcf\u4e00\u4ef6\u4ea7\u54c1\u8fbe\u5230\u9ad8\u54c1\u8d28\u6807\u51c6\u3002",
    "\u5728\u670d\u52a1\u6d41\u7a0b\u4e0a\uff0c\u516c\u53f8\u5efa\u7acb\u4e86\u5b8c\u5584\u7684\u4e00\u7ad9\u5f0f\u670d\u52a1\u4f53\u7cfb\uff1a\u4ece\u63a5\u5355\u3001\u786e\u8ba4\u8ba2\u5355\u3001\u5b89\u6392\u751f\u4ea7\u3001\u8ddf\u8fdb\u751f\u4ea7\u8fdb\u5ea6\u3001\u51fa\u8d27\uff0c\u5230\u5b8c\u6210\u62a5\u5173\uff0c\u6bcf\u4e2a\u73af\u8282\u5747\u6709\u4e13\u4eba\u5bf9\u63a5\uff0c\u9ad8\u6548\u900f\u660e\u3002\u51ed\u501f 18 \u5e74\u7684\u884c\u4e1a\u79ef\u6dc0\uff0c\u6211\u4eec\u80fd\u591f\u66f4\u597d\u5730\u5e2e\u52a9\u56fd\u9645\u5ba2\u6237\u89e3\u51b3\u5728\u4e2d\u56fd\u91c7\u8d2d\u4e0e\u5408\u4f5c\u4e2d\u9047\u5230\u7684\u5404\u7c7b\u95ee\u9898\uff0c\u8ba9\u8de8\u5883\u8d38\u6613\u66f4\u52a0\u7701\u5fc3\u3001\u987a\u7545\u3002",
    "\u4e00\u8def\u8d70\u6765\uff0c\u4e0e\u4f17\u591a\u56fd\u9645\u5ba2\u6237\u5efa\u7acb\u4e86\u957f\u671f\u7a33\u5b9a\u7684\u5408\u4f5c\u5173\u7cfb\uff0c\u4ee5\u53ef\u9760\u7684\u54c1\u8d28\u3001\u4e13\u4e1a\u7684\u670d\u52a1\u548c\u8bda\u4fe1\u7684\u7ecf\u8425\u8d62\u5f97\u4e86\u5168\u7403\u5ba2\u6237\u7684\u503c\u5f97\u4fe1\u8d56\u4e0e\u9ad8\u5ea6\u8ba4\u53ef\u3002\u6211\u4eec\u671f\u5f85\u4e0e\u66f4\u591a\u6d77\u5185\u5916\u4f19\u4f34\u643a\u624b\uff0c\u5171\u521b\u7f8e\u597d\u672a\u6765\u3002",
]


def paras(items):
    return "\n".join("          <p>" + t + "</p>" for t in items)


start_tag = '      <div class="bil">'
if src.count(start_tag) != 1:
    raise SystemExit("anchor not unique: %d" % src.count(start_tag))

end_tag = "\n\n      <h2>What we make</h2>"
if src.count(end_tag) != 1:
    raise SystemExit("end anchor not unique: %d" % src.count(end_tag))

lines = [
    '      <div class="bil">',
    '        <div class="col">',
    '          <div class="lang">English</div>',
    paras(EN),
    '        </div>',
    '        <div class="col zh">',
    '          <div class="lang">\u4e2d\u6587</div>',
    paras(ZH),
    '        </div>',
    '      </div>',
]
new_bil = "\n".join(lines)

s = src.index(start_tag)
e = src.index(end_tag)
new = src[:s] + new_bil + src[e:]

if new == src:
    raise SystemExit("nothing changed")

for probe in ["32000 \u591a\u5e73\u65b9", "\u7ecf\u9e8c\u4e30\u5bcc", "solid-wood and panel furniture"]:
    if probe not in new:
        raise SystemExit("probe missing: " + probe)
if "\u7ecf\u9e8c\u4e18\u5bcc" in new:
    raise SystemExit("bad char still present")

p.write_text(new, encoding="utf-8")
print("ok, about.html bytes=%d" % len(new.encode("utf-8")))
