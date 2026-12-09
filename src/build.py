from PIL import Image
from urllib.parse import quote
import json, os
D = '/home/claude/site/'

def wa(msg='Olá! Vim pelo site da Blue Service e preciso de um orçamento. O serviço é: '):
    return 'https://wa.me/5562994620170?text=' + quote(msg)

def im(n, alt, sizes, cls='', lazy=True, pos=None, extra=''):
    w, h = Image.open(f'{D}img/{n}-960.webp').size
    m640 = f'img/{n}-640.webp 640w, ' if os.path.exists(f'{D}img/{n}-640.webp') else ''
    st = f' style="object-position:{pos}"' if pos else ''
    c = f' class="{cls}"' if cls else ''
    l = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return (f'<img{c} src="img/{n}-960.webp" srcset="img/{n}-480.webp 480w, {m640}img/{n}-960.webp {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"{l}{st}{extra}>')

SV = [
 ('Painéis elétricos e quadros de comando',
  'Projetamos e montamos o painel sob medida para a sua máquina ou linha de produção, com a fiação organizada para facilitar a manutenção depois.',
  'painel_aberto', 'Painel elétrico aberto com disjuntores e contatores, montado pela Blue Service', '50% 40%', 'um painel elétrico ou quadro de comando'),
 ('Automação industrial com CLP e IHM',
  'Automatizamos a máquina com CLP e tela IHM, para o operador ajustar temperatura, tempos e receitas direto na tela.',
  'ihm_forno', 'Tela IHM de controle de forno industrial', '50% 72%', 'automação com CLP e IHM'),
 ('Inversores de frequência e soft-starters',
  'Instalamos e configuramos inversores de frequência e soft-starters, para o motor partir suave e trabalhar na velocidade certa.',
  'inversores', 'Inversores de frequência instalados em painel elétrico', '50% 25%', 'instalação de inversor de frequência ou soft-starter'),
 ('Painéis de transferência rede e gerador',
  'Montamos o painel que troca a alimentação entre a rede e o gerador com segurança. Para quem não pode ficar sem energia, como na ordenha e no resfriador de leite.',
  'painel_gerador', 'Painel de transferência entre rede e gerador', '50% 40%', 'um painel de transferência rede e gerador'),
 ('Instalação e manutenção elétrica industrial',
  'Fazemos a instalação elétrica da indústria e a manutenção de painéis, comandos e instalações quando algo falha.',
  'painel_parede', 'Quadro de comando aberto instalado na parede de uma indústria', '50% 45%', 'instalação ou manutenção elétrica industrial'),
 ('Instalação de máquinas e equipamentos industriais',
  'Instalamos máquinas e equipamentos na sua empresa, da ligação elétrica aos testes de funcionamento.',
  None, None, None, 'instalação de máquina ou equipamento industrial'),
 ('Manutenção de motores, geradores e transformadores',
  'Manutenção de motores elétricos, geradores e transformadores para manter a produção em funcionamento.',
  None, None, None, 'manutenção de motor, gerador ou transformador'),
 ('Manutenção de sistemas hidráulicos e pneumáticos',
  'Cuidamos também da hidráulica e da pneumática da máquina. Você resolve a parte elétrica e a de acionamento em um só lugar.',
  None, None, None, 'manutenção de sistema hidráulico ou pneumático'),
]
def svc(i, s):
    t, d, n, alt, pos, msg = s
    ph = f'<div class="ph cut">{im(n, alt, "(min-width:960px) 1px, 92vw", pos=pos)}</div>' if n and i < 4 else ''
    di = f' data-img="{n}" data-pos="{pos}"' if n else ''
    link = wa(f'Olá! Vim pelo site da Blue Service e preciso de {msg}.')
    return (f'<li class="svc-item{" on" if i == 0 else ""}"{di}><h3>{t}</h3><p>{d}</p>'
            f'<a class="tl" href="{link}" target="_blank" rel="noopener">Pedir orçamento<span class="sr"> de {t[0].lower()+t[1:]}</span></a>{ph}</li>')

SEG = [('Sopro PET', 'Painéis elétricos e automação para máquinas de sopro PET.'),
       ('Empacotamento e pesagem', 'Parte elétrica e automação de máquinas de empacotamento e de pesagem.'),
       ('Fornos industriais', 'Controle de temperatura e de receitas pela tela IHM.'),
       ('Esteiras', 'Quadros de comando e acionamento de esteiras.'),
       ('Propriedades rurais', 'Instalação e manutenção elétrica de ordenha e de resfriador de leite.')]

STEPS = [('Contato', 'Você chama no WhatsApp ou liga e conta o que precisa. Foto ou vídeo da máquina e do painel ajudam muito.'),
         ('Avaliação e orçamento', 'Entendemos a máquina, o processo e o que precisa ser feito. Depois passamos o orçamento.'),
         ('Execução', 'Montamos o painel na nossa bancada ou fazemos o serviço no local.'),
         ('Teste e entrega', 'Testamos, ligamos o equipamento e mostramos ao operador como usar.')]

PORT = [('painel_inversor', 'Painel elétrico aberto com inversor de frequência e contatores', 'Painel com inversor de frequência', '50% 40%'),
        ('cfw500', 'Painel elétrico com inversor de frequência e disjuntores', 'Painel de acionamento', '50% 35%'),
        ('ihm_temp', 'Tela IHM de controle de temperatura', 'Controle de temperatura por IHM', '50% 50%'),
        ('painel_esteiras', 'Painel de comando de esteiras com sinaleiros e botoeiras', 'Comando de esteiras', '50% 50%'),
        ('gabinete_duplo', 'Painel elétrico de duas portas com inversores e contatores', 'Painel de duas portas', '50% 40%'),
        ('clp_logo', 'Relé programável instalado em quadro de comando', 'Relé programável', '50% 50%'),
        ('painel_rele', 'Quadro de comando aberto com disjuntores, contatores e bornes', 'Quadro de comando', '50% 40%'),
        ('ihm_receitas', 'IHM instalada em máquina, com botão de emergência', 'IHM instalada na máquina', '50% 45%')]

FAQ = [('O que preciso mandar para pedir um orçamento?',
        'Diga qual é a máquina e o que você precisa: painel novo, automação, instalação ou manutenção. Fotos do painel atual e da placa do motor ou do equipamento ajudam a avaliar.'),
       ('Vocês atendem propriedade rural?',
        'Sim. Atendemos propriedades rurais, com serviços na parte elétrica de ordenha e de resfriador de leite. Também montamos painéis de transferência rede e gerador.'),
       ('Vocês atendem fora de Nerópolis?',
        'Nossa base fica em Nerópolis, Goiás. Para serviço em outra cidade ou em propriedade rural, mande a localização pelo WhatsApp que a gente avalia o atendimento.'),
       ('Vocês trabalham com o CLP ou o inversor que eu já tenho na máquina?',
        'Depende do equipamento. Mande a marca e o modelo pelo WhatsApp, de preferência com foto da etiqueta, que a gente avalia e responde.')]

LD = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Blue Service Automação Industrial",
 "description": "Montagem de painéis elétricos e quadros de comando, automação industrial com CLP e IHM e manutenção elétrica para indústrias e propriedades rurais, em Nerópolis, Goiás.",
 "url": "https://blueserviceautomacao.com.br/", "image": "https://blueserviceautomacao.com.br/img/og.jpg", "telephone": "+55-62-99462-0170", "email": "blueserviceautomacao@gmail.com", "foundingDate": "2014-07",
 "founder": {"@type": "Person", "name": "Jurany Ribeiro dos Santos"},
 "address": {"@type": "PostalAddress", "streetAddress": "Rua 04, Quadra 09, Lote 18, esquina com Rua 12, Jardim Paraíso", "addressLocality": "Nerópolis", "addressRegion": "GO", "postalCode": "75466-383", "addressCountry": "BR"},
 "knowsAbout": ["Painéis elétricos", "Quadros de comando", "Automação industrial", "CLP", "IHM", "Inversor de frequência", "Soft-starter", "Painel de transferência rede e gerador"],
 "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Serviços da Blue Service Automação Industrial",
  "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s[0], "description": s[1]}} for s in SV]}}

WA = wa()
WAI = '<svg aria-hidden="true"><use href="#wa"/></svg>'
CSS = open(D + 'site.css').read()
JS = open(D + 'site.js').read()

html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Painéis elétricos e automação em Nerópolis, GO | Blue Service</title>
<meta name="description" content="Montagem de painéis elétricos e quadros de comando, automação com CLP e IHM e manutenção elétrica industrial em Nerópolis, GO. Peça orçamento no WhatsApp.">
<meta property="og:type" content="website">
<meta property="og:title" content="Blue Service Automação Industrial | Painéis elétricos em Nerópolis, GO">
<meta property="og:description" content="Painéis elétricos, automação e manutenção para indústrias e propriedades rurais. Em Nerópolis, GO, desde 2014.">
<meta property="og:image" content="https://blueserviceautomacao.com.br/img/og.jpg">
<meta property="og:url" content="https://blueserviceautomacao.com.br/">
<link rel="canonical" href="https://blueserviceautomacao.com.br/">
<meta property="og:locale" content="pt_BR">
<meta name="theme-color" content="#081E39">
<link rel="icon" href="img/icon.png">
<link rel="preload" as="image" href="img/painel_aberto-960.webp" imagesrcset="img/painel_aberto-480.webp 480w, img/painel_aberto-960.webp 960w" imagesizes="(min-width:980px) 34vw, 100vw">
<link rel="preload" as="font" type="font/woff2" href="fonts/barlow-condensed-700.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="fonts/barlow-400.woff2" crossorigin>
<script type="application/ld+json">{json.dumps(LD, ensure_ascii=False)}</script>
<style>
{CSS}
</style>
</head>
<body>
<noscript><style>.mnav[hidden]{{display:flex;position:static}}.mb{{display:none}}</style></noscript>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><symbol id="mk" viewBox="0 0 470 455"><g fill="currentColor"><path id="pl" d="M5 165 L196 22 C210 11 222 4 235 3 L467 3 L388 105 L205 108 C192 109 185 113 170 126 L122 167 Z"/><use href="#pl" transform="translate(0,145)"/><use href="#pl" transform="translate(0,294)"/></g></symbol>
<symbol id="wa" viewBox="0 0 32 32"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7c-2 0-4-.6-5.7-1.6l-.4-.2-3.9 1 1-3.8-.2-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-1-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.7 5 2.1.9 3 1 4 .8.7-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></symbol></defs></svg>

<header class="hd" id="hd">
<div class="wrap">
<a class="logo" href="#topo" aria-label="Blue Service, voltar ao início"><img src="img/logo_white.png" alt="Blue Service Automação Industrial" width="400" height="76"></a>
<nav class="nav" aria-label="Principal">
<a href="#sobre">Sobre</a><a href="#servicos">Serviços</a><a href="#segmentos">Segmentos</a><a href="#trabalhos">Trabalhos</a><a href="#duvidas">Dúvidas</a>
<a class="btn sm" href="#contato">Orçamento</a>
</nav>
<button class="mb" id="mb" aria-label="Abrir menu" aria-expanded="false" aria-controls="mnav"><svg class="i1" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 7h18M3 12h18M3 17h18"/></svg><svg class="i2" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button>
</div>
</header>
<nav class="mnav" id="mnav" aria-label="Menu" hidden>
<a href="#sobre">Sobre</a><a href="#servicos">Serviços</a><a href="#segmentos">Segmentos</a><a href="#trabalhos">Trabalhos</a><a href="#duvidas">Dúvidas</a><a href="#contato">Contato</a>
<a class="btn" href="{WA}" target="_blank" rel="noopener">{WAI}Chamar no WhatsApp</a>
</nav>

<main id="conteudo">
<section class="hero" id="topo">
<div class="hero-bg" aria-hidden="true">{im('painel_aberto', '', '100vw', lazy=False, pos='50% 30%')}</div>
<div class="wrap hero-grid">
<div class="hero-txt">
<p class="kick hx"><svg viewBox="0 0 470 455" aria-hidden="true"><use href="#mk"/></svg>Automação industrial em Nerópolis, Goiás</p>
<h1><span class="ln"><span>Painéis elétricos</span></span> <span class="ln"><span>que colocam</span></span> <span class="ln"><span>sua produção</span></span> <span class="ln"><span>para rodar.</span></span></h1>
<p class="lead hx">Montamos painéis elétricos e quadros de comando, automatizamos máquinas com CLP e IHM e fazemos manutenção elétrica para indústrias e propriedades rurais.</p>
<div class="ctas hx" id="heroctas">
<a class="btn" href="{WA}" target="_blank" rel="noopener">{WAI}Pedir orçamento no WhatsApp</a>
<a class="tl light" href="#servicos">Ver serviços</a>
</div>
</div>
<div class="hero-ph cut" aria-hidden="true">{im('painel_aberto', '', '(min-width:980px) 34vw, 100vw', lazy=False, pos='50% 35%')}</div>
</div>
<div class="wrap"><ul class="hero-meta hx" role="list"><li>Empresa desde 2014</li><li>Na área elétrica desde 1988</li><li>Indústrias e propriedades rurais</li></ul></div>
</section>

<section class="sec" id="sobre">
<div class="wrap about">
<div>
<h2 class="rv"><span>Na área elétrica desde 1988.</span> <span>Em Nerópolis desde 2014.</span></h2>
<p class="rv">A Blue Service Automação Industrial está no mercado desde julho de 2014, em Nerópolis, Goiás. O responsável, Jurany Ribeiro dos Santos, trabalha na área elétrica desde 1988.</p>
<p class="rv">Montamos painéis elétricos e quadros de comando, automatizamos máquinas com CLP e IHM e cuidamos da manutenção elétrica de indústrias e propriedades rurais. Cada painel é montado para a máquina do cliente, não tirado de prateleira.</p>
<dl class="stats rv">
<div><dt>1988</dt><dd>Início na área elétrica</dd></div>
<div><dt>2014</dt><dd>Fundação da Blue Service</dd></div>
</dl>
</div>
<div class="about-img rv">
<div class="im cut">{im('bancada_cfw300', 'Painel elétrico com inversor de frequência sobre a bancada da Blue Service', '(min-width:960px) 22vw, 45vw', pos='50% 60%')}</div>
<div class="im cut">{im('montagem', 'Placa de montagem de painel elétrico na bancada, com bornes e canaletas', '(min-width:960px) 22vw, 45vw', pos='50% 70%')}</div>
</div>
</div>
</section>

<section class="sec svc" id="servicos">
<div class="wrap">
<div class="svc-head">
<h2 class="rv">Painéis elétricos, automação e manutenção industrial</h2>
<p class="rv">Da montagem do painel à manutenção do motor, cuidamos da parte elétrica e da automação da sua máquina.</p>
</div>
<div class="svc-grid">
<div class="svc-vis cut" id="svcvis" aria-hidden="true"></div>
<ul class="svc-list" id="svclist" role="list">
{chr(10).join(svc(i, s) for i, s in enumerate(SV))}
</ul>
</div>
</div>
</section>

<section class="sec seg" id="segmentos">
<div class="wrap seg-grid">
<div class="seg-head">
<h2 class="rv">Máquinas e setores que atendemos</h2>
<svg class="seg-mark" viewBox="0 0 470 455" aria-hidden="true"><use href="#mk"/></svg>
</div>
<div>
<ul class="seg-list rv" role="list">
{chr(10).join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in SEG)}
<li class="seg-cta"><h3>Não achou a sua máquina?</h3><p>Chame no WhatsApp com uma foto da máquina ou do painel. A gente avalia e diz se consegue atender.</p><a class="btn" href="{wa('Olá! Vim pelo site da Blue Service. Vou mandar a foto da minha máquina para vocês avaliarem.')}" target="_blank" rel="noopener">{WAI}Mandar uma foto</a></li>
</ul>
</div>
</div>
</section>

<section class="sec" id="como-trabalhamos">
<div class="wrap">
<h2 class="rv h2s">Do primeiro contato à máquina rodando</h2>
<ol class="steps rv" role="list">
{chr(10).join(f'<li class="step"><b aria-hidden="true">{i+1}</b><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(STEPS))}
</ol>
</div>
</section>

<section class="sec port" id="trabalhos">
<div class="wrap">
<h2 class="rv">Painéis e automações montados pela Blue Service</h2>
<div class="port-grid rv">
{chr(10).join(f'<figure>{im(n, alt, "(min-width:900px) 23vw, 46vw", pos=pos)}<figcaption>{cap}</figcaption></figure>' for n, alt, cap, pos in PORT)}
</div>
</div>
</section>

<section class="sec faq" id="duvidas">
<div class="wrap faq-grid">
<h2 class="rv h2s">Perguntas frequentes</h2>
<div class="rv">
{chr(10).join(f'<details><summary><h3>{q}</h3></summary><p>{a}</p></details>' for q, a in FAQ)}
</div>
</div>
</section>

<section class="sec ct" id="contato">
<div class="wrap ct-grid">
<div>
<h2 class="rv">Conte o que a sua máquina precisa</h2>
<p class="lead rv">Mande uma mensagem dizendo qual é a máquina e o que está acontecendo. Se puder, envie foto do painel e da placa do equipamento. Assim a gente já avalia o seu caso.</p>
<a class="btn rv" id="ctbtn" href="{WA}" target="_blank" rel="noopener">{WAI}Chamar no WhatsApp</a>
</div>
<address class="ct-list rv">
<div class="ct-row"><small>Responsável</small><span>Jurany Ribeiro dos Santos</span></div>
<a class="ct-row" href="tel:+5562994620170"><small>Telefone</small><span>(62) 99462-0170</span></a>
<a class="ct-row" href="mailto:blueserviceautomacao@gmail.com"><small>E-mail</small><span class="em">blueserviceautomacao<wbr>@gmail.com</span></a>
<a class="ct-row" href="https://www.google.com/maps/search/?api=1&amp;query=Blue+Service+Automa%C3%A7%C3%A3o+Industrial+Ner%C3%B3polis" target="_blank" rel="noopener"><small>Endereço</small><span class="ad">Rua 04, Quadra 09, Lote 18, esquina com Rua 12, Jardim Paraíso, Nerópolis, GO, 75466-383<i>Abrir no Google Maps</i></span></a>
</address>
</div>
</section>
</main>

<footer class="ft">
<div class="wrap">
<img src="img/logo_white.png" alt="Blue Service Automação Industrial" width="400" height="76" loading="lazy">
<span>Painéis elétricos, automação e manutenção industrial em Nerópolis, GO, desde 2014.</span>
<span>© <span id="yr">2026</span> Blue Service</span>
</div>
</footer>

<a class="wa" id="wafab" href="{WA}" target="_blank" rel="noopener" aria-label="Conversar no WhatsApp"><svg aria-hidden="true"><use href="#wa"/></svg></a>

<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js" defer></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js" defer></script>
<script>
{JS}
</script>
</body>
</html>
'''
open(D + 'index.html', 'w').write(html)
assert '—' not in html and '–' not in html
print(len(html))
