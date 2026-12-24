from pathlib import Path

p = Path('about.html')
s = p.read_text(encoding='utf-8')

reps = [
    (
        "From here, suppliers are close at hand and containers reach Shenzhen, Xiamen and Ningbo without a detour.",
        "From here, raw-material and hardware suppliers are close at hand, and containers leave for Shenzhen, Xiamen and Ningbo without a detour.",
    ),
    (
        "We have been in the trade for around 18 years. We started as a small hand workshop,",
        "We have been manufacturing furniture for around 18 years. We started as a small workshop,",
    ),
    (
        "solid-wood furniture and board-based (panel) furniture",
        "solid-wood and panel furniture",
    ),
    (
        "More than 100 models are held as ready stock, and we take OEM and ODM orders",
        "We hold more than 100 models in ready stock and take OEM and ODM orders",
    ),
    (
        "We work on a manufacturing model, not a catalogue-reselling model: the same workshop that builds your sample builds your container.",
        "We manufacture what we sell rather than trading goods made by others: the workshop that builds your sample is the workshop that fills your container.",
    ),
    (
        "develops new models market by market, and can carry a project from drawing to landed product.",
        "develops new models market by market and can carry a project from drawing to delivered product.",
    ),
    (
        "customs clearance, each with a person responsible.",
        "customs clearance \u2014 each step with a person responsible.",
    ),
    (
        "Eighteen years of it means most of our time now goes on the practical problems overseas buyers meet when sourcing in China \u2014 so the buying is quieter than it usually is.",
        "Eighteen years in this business means most of our time now goes on the practical problems overseas buyers run into when sourcing from China, which is why buying from us is quieter than it usually is.",
    ),
    (
        "\u6211\u4eef\u8d70\u7684\u662f\u5236\u9020\u8eaf\u7ebf\uff0c\u5ffc\uffff\uff1e",
        "\u6211\u4eef\u8d70\u7684\u662f\u5236\u9020\u8eaf\u7ebf\uff0c\u5ffc\uffff\uff1e",
    ),
]

# Chinese line handled separately below with exact match
zh_old = "\u6211\u4eef\u8d70\u7684\u662f\u5236\u9020\u8eaf\u7ebf\uff0c\u5ffc\u4eca\u4ed6\u5f15\u7528\uff1e"

p.write_text(s, encoding='utf-8')
print('placeholder')
