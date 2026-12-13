"""Layouts novos de card (dez/2026): menos texto, uma ideia por imagem, foto real quando houver.

Layouts (campo "layout" no spec):
  revista      fundo claro. etiqueta, titulo (2-3 linhas, **trecho** com marca-texto amarelo),
               apoio (1 frase curta), icone
  destaque     fundo azul escuro. mesmos campos do revista
  antes-depois duas fotos reais lado a lado. titulo (1-2 linhas), antes, depois (caminho da foto
               no repositório, ex. "fotos/2026-12-11-tomada-antes.jpg"), nota_antes, nota_depois
               (frase curta do que se vê), opcional enquadramento_antes/depois (ex. "50% 60%")
  caso-real    uma foto real em tela cheia. etiqueta (ex. "Caso real · Santa Teresa (ES)"),
               foto, titulo (1-2 linhas), apoio (1 frase), opcional enquadramento

Ícones disponíveis em "icone": lampada, disjuntor, tomada, chuveiro, raio, quadro, casa,
medidor, ar, alerta. Texto: títulos curtos (até ~18 caracteres por linha), apoio até ~120 caracteres.
"""
import html, os, re

BASE = os.path.dirname(os.path.abspath(__file__))

AZUL, AMARELO, CREME, VERMELHO = "#0B1624", "#FFC21A", "#F4F1EA", "#E5484D"


def _fmt(texto, tag):
    t = html.escape(texto or "")
    return re.sub(r"\*\*(.+?)\*\*", lambda m: tag.format(m.group(1)), t)


def _foto(caminho):
    p = caminho if os.path.isabs(caminho) else os.path.join(BASE, caminho)
    return "file://" + p


_S = "fill='none' stroke='{c}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'"
ICONES = {
    "lampada": "<path d='M100 22C62 22 42 52 42 80c0 24 14 37 24 50v18h68v-18c10-13 24-26 24-50 0-28-20-58-58-58z'/><path d='M74 168h52M82 186h36'/><path d='M100 96l-10 22h20l-10 22' stroke='{a}'/>",
    "disjuntor": "<rect x='50' y='14' width='100' height='172' rx='12'/><rect x='75' y='48' width='50' height='104' rx='8' fill='{a}' stroke='{c}'/><rect x='82' y='106' width='36' height='38' rx='5' fill='{c}'/>",
    "tomada": "<rect x='30' y='30' width='140' height='140' rx='28'/><circle cx='100' cy='100' r='46'/><circle cx='84' cy='92' r='7' fill='{c}'/><circle cx='116' cy='92' r='7' fill='{c}'/><circle cx='100' cy='120' r='7' fill='{a}' stroke='{a}'/>",
    "chuveiro": "<path d='M40 26h70q30 0 30 30v18'/><path d='M100 74h80l-12 30h-56z' fill='{c}'/><path d='M120 124l-6 30M140 124v40M160 124l6 30' stroke='{a}'/>",
    "raio": "<path d='M112 14L52 112h42l-12 74 66-104h-44z' fill='{a}'/>",
    "quadro": "<rect x='34' y='18' width='132' height='164' rx='10'/><path d='M34 58h132'/><rect x='56' y='78' width='18' height='38' rx='3' fill='{a}'/><rect x='91' y='78' width='18' height='38' rx='3' fill='{a}'/><rect x='126' y='78' width='18' height='38' rx='3' fill='{a}'/><rect x='56' y='130' width='18' height='38' rx='3' fill='{c}'/><rect x='91' y='130' width='18' height='38' rx='3' fill='{c}'/>",
    "casa": "<path d='M24 96L100 30l76 66'/><path d='M44 80v94h112V80'/><path d='M104 96l-20 34h26l-14 32' stroke='{a}'/>",
    "medidor": "<rect x='40' y='20' width='120' height='160' rx='14'/><rect x='60' y='44' width='80' height='40' rx='6'/><path d='M72 64h56' stroke='{a}'/><circle cx='100' cy='128' r='24'/><path d='M100 128l14-12' stroke='{a}'/>",
    "ar": "<rect x='20' y='40' width='160' height='70' rx='14'/><path d='M44 88h112'/><path d='M60 132c0 14 10 14 10 28M100 132c0 14 10 14 10 28M140 132c0 14 10 14 10 28' stroke='{a}'/>",
    "alerta": "<path d='M100 22L182 170H18z'/><path d='M100 74v46' stroke='{a}'/><circle cx='100' cy='144' r='6' fill='{a}' stroke='{a}'/>",
}


def _icone(nome, cor, acento):
    corpo = ICONES.get(nome or "raio", ICONES["raio"]).format(c=cor, a=acento)
    return f"<svg viewBox='0 0 200 200' {_S.format(c=cor)}>{corpo}</svg>"


CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:'Inter',sans-serif;color:#fff;background:%(azul)s}
.disp{font-family:'Inter Display','Inter',sans-serif;letter-spacing:-0.035em;font-weight:900}
.y{color:%(am)s}.mk{background:%(am)s;color:%(azul)s;padding:0 12px}
.brand{position:absolute;top:56px;left:64px;display:flex;align-items:center;gap:16px;z-index:5}
.mono{width:56px;height:56px;border-radius:14px;background:%(am)s;color:%(azul)s;font-family:'Inter Display';font-weight:900;font-size:26px;display:flex;align-items:center;justify-content:center}
.bname{font-weight:700;font-size:26px;line-height:1.1}.bname small{display:block;font-weight:500;font-size:20px;opacity:.75}
.tag{font-weight:800;font-size:26px;letter-spacing:4px;text-transform:uppercase}
.bar{width:90px;height:8px;background:%(am)s;margin-top:14px}
.chip{display:inline-block;font-weight:800;font-size:28px;letter-spacing:3px;padding:12px 24px;border-radius:10px}
.red{background:%(verm)s;color:#fff}.yel{background:%(am)s;color:%(azul)s}
.photo{position:absolute;background-size:cover;background-position:center}
#rodape{position:absolute;left:0;right:0;bottom:0;height:130px;background:%(am)s;color:%(azul)s;display:flex;align-items:center;justify-content:space-between;padding:0 64px;z-index:6}
#rodape .n{font-weight:800;font-size:32px;line-height:1.1}#rodape .n small{display:block;font-weight:600;font-size:22px;white-space:nowrap}
#rodape .w{font-family:'Inter Display';font-weight:900;font-size:44px;white-space:nowrap}
#conteudo{zoom:var(--z,1)}
""" % {"azul": AZUL, "am": AMARELO, "verm": VERMELHO}

RODAPE = ("<div id='rodape'><div class='n'>Leandro Cruz<small>Eletricista · Santa Teresa e região</small></div>"
          "<div class='w'>(27) 99855-6375</div></div>")


def _brand(cor="#fff"):
    return (f"<div class='brand' style='color:{cor}'><div class='mono'>LC</div>"
            "<div class='bname'>Leandro Cruz<small>Eletricista · Santa Teresa ES</small></div></div>")


def _pagina(corpo):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{corpo}{RODAPE}</body></html>"


def _titulo(linhas, tag):
    return "<br>".join(_fmt(l, tag) for l in linhas)


def card_tipografico(spec, claro):
    fundo, texto, apoio_cor = (CREME, AZUL, "#3A4B63") if claro else (AZUL, "#fff", "#C9D3E0")
    tag_dest = "<span class=mk>{}</span>" if claro else "<span class=y>{}</span>"
    icone = _icone(spec.get("icone"), texto if claro else "#3A4B63", AMARELO)
    corpo = f"""
<div style='position:absolute;inset:0;background:{fundo}'></div>
{_brand(texto)}
<div style='position:absolute;right:70px;top:150px;width:300px;height:300px'>{icone}</div>
<div style='position:absolute;left:64px;top:230px;color:{texto if claro else AMARELO}' class='tag'>{html.escape(spec.get("etiqueta", ""))}<div class='bar'></div></div>
<div id='conteudo' style='position:absolute;left:64px;right:64px;top:560px;color:{texto}'>
  <div class='disp' style='font-size:108px;line-height:1.0'>{_titulo(spec.get("titulo", []), tag_dest)}</div>
  <div style='font-size:38px;font-weight:500;line-height:1.35;margin-top:44px;color:{apoio_cor};max-width:900px'>{_fmt(spec.get("apoio", ""), "<b>{}</b>")}</div>
</div>"""
    return _pagina(corpo)


def card_antes_depois(spec):
    ea = spec.get("enquadramento_antes", "50% 60%")
    ed = spec.get("enquadramento_depois", "50% 60%")
    corpo = f"""
<div style='position:absolute;left:0;right:0;top:0;height:300px;background:{AZUL}'></div>
{_brand()}
<div id='conteudo' class='disp' style='position:absolute;left:64px;right:64px;top:140px;font-size:58px;line-height:1.0'>{_titulo(spec.get("titulo", []), "<span class=y>{}</span>")}</div>
<div class='photo' style="top:300px;bottom:130px;left:0;right:543px;background-image:url('{_foto(spec['antes'])}');background-position:{ea}"></div>
<div class='photo' style="top:300px;bottom:130px;left:543px;right:0;background-image:url('{_foto(spec['depois'])}');background-position:{ed}"></div>
<div style='position:absolute;top:300px;bottom:130px;left:537px;width:6px;background:{AMARELO}'></div>
<div style='position:absolute;top:330px;left:40px'><span class='chip red'>ANTES</span></div>
<div style='position:absolute;top:330px;left:580px'><span class='chip yel'>DEPOIS</span></div>
<div style='position:absolute;left:0;right:0;bottom:130px;height:300px;background:linear-gradient(to top,rgba(11,22,36,.96) 55%,rgba(11,22,36,0))'></div>
<div style='position:absolute;left:40px;width:470px;bottom:160px;font-size:29px;font-weight:600;line-height:1.3'>{_fmt(spec.get("nota_antes", ""), "<span style=color:#FF8A8D>{}</span>")}</div>
<div style='position:absolute;left:580px;width:460px;bottom:160px;font-size:29px;font-weight:600;line-height:1.3'>{_fmt(spec.get("nota_depois", ""), "<span class=y>{}</span>")}</div>"""
    return _pagina(corpo)


def card_caso_real(spec):
    enq = spec.get("enquadramento", "50% 40%")
    corpo = f"""
<div class='photo' style="inset:0;bottom:130px;background-image:url('{_foto(spec['foto'])}');background-position:{enq}"></div>
<div style='position:absolute;left:0;right:0;top:0;height:260px;background:linear-gradient(to bottom,rgba(11,22,36,.8),rgba(11,22,36,0))'></div>
<div style='position:absolute;left:0;right:0;bottom:130px;height:640px;background:linear-gradient(to top,rgba(11,22,36,.97) 40%,rgba(11,22,36,0))'></div>
{_brand()}
<div id='conteudo' style='position:absolute;left:64px;right:64px;bottom:180px'>
  <div style='display:flex;align-items:center;gap:14px;font-weight:800;font-size:26px;letter-spacing:3px;text-transform:uppercase'><span style='width:16px;height:16px;border-radius:50%;background:#3DDC84;display:inline-block'></span>{html.escape(spec.get("etiqueta", "Caso real · Santa Teresa (ES)"))}</div>
  <div class='disp' style='font-size:96px;line-height:1.0;margin-top:24px'>{_titulo(spec.get("titulo", []), "<span class=y>{}</span>")}</div>
  <div style='font-size:34px;font-weight:500;color:#C9D3E0;margin-top:22px'>{_fmt(spec.get("apoio", ""), "<b>{}</b>")}</div>
</div>"""
    return _pagina(corpo)


NOVOS = {"revista": lambda s: card_tipografico(s, True),
         "destaque": lambda s: card_tipografico(s, False),
         "antes-depois": card_antes_depois,
         "caso-real": card_caso_real}
