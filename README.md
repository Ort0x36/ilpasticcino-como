# Site Il Pasticcino Como (prévia)

- Gerar: `python3 assets-src/build.py` (dentro de `site/`). Imagem do link: `python3 assets-src/make_og.py`.
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html` (vazio na prévia; o telefone público 031 612 4987 é fixo, então a ação principal é ligar). Quando a pasticceria passar um celular com WhatsApp, preencha no formato `"393xxxxxxxxx"`.
- Prenotazione: gustos em `GUSTI`, festas do ano em `FESTE` (a Páscoa é calculada; a festa da mamãe é o 2º domingo de maio). Datas de retirada: os próximos 14 dias no fuso de Roma.
- Teste de data e hora: `?data=2027-05-01&t=08:30` (muda o "oggi" do calendário, dos dias de retirada e do aviso de horário).
- Horário: só é público "domingo abre às 7:00" (Google). O aviso no "Dove siamo" é neutro; quando o dono confirmar a semana, troque o bloco "ora a Como" por um status de aberto/fechado.
- Logo: `assets-src/logo.py` gera `assets-src/logo_svg.py` (letras em curvas com Cormorant Garamond, Pinyon Script e Karla; anel e bignè desenhados). Comparação com o original: `../docs/logo-comparacao.png`.
- Fotos: posts do Instagram @ilpasticcinocomo (HD) e 2 quadros do reel de 27/11/2026 (`../docs/frames/`). Nenhuma foto com crianças.
