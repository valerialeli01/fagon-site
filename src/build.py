import html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
logo = (ROOT / "assets/logo.svg").read_text().replace('<svg ', '<svg role="img" aria-label="FAGON.AG" ', 1)

MPDV = [
    ("Doriana", "Carrinhos #PodeEspalhar", ["p11_x106", "p12_x115", "p12_x117", "p12_x113"]),
    ("Doriana", "Embalagem promocional", ["p13_x126", "p13_x128"]),
    ("Faixa Azul", "Carrinho de ativação", ["p14_x138", "p14_x139"]),
    ("Displays", "Expositores e ilhas promocionais", ["p15_x151", "p15_x146", "p15_x149", "p15_x148"]),
    ("Seara Gourmet", "Expositores de PDV", ["p16_x164", "p16_x160", "p16_x162"]),
]
EVENTOS = [
    ("Seara", "Encontro de Merchandising 2024 · Execução! Foco na missão",
     ["p18_x186", "p18_x183", "p18_x185", "p18_x187", "p19_x195", "p19_x196", "p19_x194", "p19_x193", "p20_x202", "p20_x201"]),
    ("Seara", "Loja+", ["p21_x210", "p21_x207", "p21_x208", "p21_x209", "p22_x216", "p22_x215", "p22_x217"]),
    ("Gradina", "Estande", ["p25_x235", "p23_x224", "p24_x229", "p23_x222", "p23_x223"]),
    ("Vigor", "Estande", ["p26_x240", "p27_x245"]),
    ("Vigor", "Força V", ["p28_x251", "p28_x250"]),
    ("Bauducco", "Drive-in Allianz Parque", ["p29_x256", "p30_x261"]),
    ("Viña Concha y Toro", "Estande", ["p31_x266", "p32_x271", "p33_x277"]),
    ("VCT Brasil", "Best in Class", ["p34_x283", "p34_x282", "p34_x284", "p34_x285", "p35_x290", "p35_x291", "p35_x292", "p35_x293"]),
    ("Marques de Casa Concha", "Junte-se aos Descobridores", ["p36_x300", "p36_x298", "p36_x299", "p37_x305", "p37_x306"]),
    ("Galapagos Capital", "Lounge", ["p38_x311", "p38_x313", "p38_x314", "p38_x312"]),
    ("Ferretti Yachts", "Espaço", ["p39_x319", "p39_x322", "p39_x320", "p39_x321"]),
]
CLIENTES = [("logo_seara.svg", "Seara"), ("logo_p09_x71.png", "Vigor"), ("logo_p09_x72.png", "Concha y Toro"),
            ("logo_p09_x78.png", "Bauducco"), ("logo_p09_x79.png", "Galapagos Capital"), ("logo_p09_x73.png", "Pernod Ricard"),
            ("logo_p09_x74.png", "Okean"), ("logo_p09_x75.png", "Bunge"), ("logo_p09_x76.png", "Itaú BBA"),
            ("logo_p09_x77.png", "Ferretti Yachts")]

def layout(n):
    if n == 2:
        return ["c3 r2", "c3 r2"]
    spans = ["c4 r2", "c2", "c2"][:n]
    rest = n - 3
    while rest > 0:
        if rest >= 3 and rest != 4:
            spans += ["c2"] * 3; rest -= 3
        elif rest in (2, 4):
            spans += ["c3 r2"] * 2; rest -= 2
        else:
            spans += ["c6 r2"]; rest -= 1
    return spans

def projects(items, start):
    out = []
    for i, (client, title, imgs) in enumerate(items, start):
        spans = layout(len(imgs))
        figs = "".join(
            f'<a class="shot {spans[k]}" href="assets/img/{n}.jpg" data-caption="{html.escape(client)} — {html.escape(title)}">'
            f'<img src="assets/img/{n}.jpg" alt="{html.escape(client)} — {html.escape(title)}" loading="lazy"></a>'
            for k, n in enumerate(imgs))
        out.append(
            f'<article class="project">'
            f'<header><span class="num">{i:02d}</span><h3>{html.escape(client)}</h3><p>{html.escape(title)}</p></header>'
            f'<div class="shots">{figs}</div></article>')
    return "".join(out)

def stacked(word, parts):
    return "".join(f"<span>{p}</span>" for p in parts)

AREAS = [
    ("atuacao", "Atuação", ["A", "TUA", "ÇÃ", "O"], ["Convenção", "Lançamentos", "Feiras", "Confraternização"]),
    ("work", "Work", ["WO", "RK"], ["Planejamento Estratégico, Criativo e Operacional", "Cálculos de Impacto e Mensuração de Resultados", "Brain imersivo e coletivo"]),
    ("brand", "Brand", ["BR", "AN", "D"], ["Material de Comunicação", "Embalagem", "Design", "Mídia ON / OFF"]),
    ("promo", "Promo", ["PR", "OM", "O"], ["Institucional", "Treinamentos", "Marketing de Relacionamento", "Highlight", "Comunicação Interna", "Comercial", "Campanha de Incentivo", "Co-Branding"]),
    ("video", "Vídeo", ["VÍ", "DE", "O"], ["Institucional", "Comercial", "Highlight", "Treinamentos"]),
]
areas_html = "".join(
    f'<section class="area" id="{aid}" aria-label="{name}"><div class="wrap area-grid">'
    f'<h2 class="emboss" aria-hidden="true">{stacked(name, parts)}</h2>'
    f'<div class="area-list"><h3 class="sr">{name}</h3><ul>{"".join(f"<li>{x}</li>" for x in lst)}</ul></div>'
    f'</div><span class="bracket"></span><span class="tab"></span></section>'
    for aid, name, parts, lst in AREAS)

clientes_html = "".join(f'<li><img src="assets/img/{f}" alt="{n}" loading="lazy"></li>' for f, n in CLIENTES)

tpl = (ROOT / "src/index.template.html").read_text()
page = (tpl.replace("{{LOGO}}", logo)
           .replace("{{AREAS}}", areas_html)
           .replace("{{MPDV}}", projects(MPDV, 1))
           .replace("{{EVENTOS}}", projects(EVENTOS, len(MPDV) + 1))
           .replace("{{CLIENTES}}", clientes_html))
(ROOT / "index.html").write_text(page)
print("ok", len(page))
