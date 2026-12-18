# Genera la portada en los idiomas de la ficha (10) más hindi (18/12, pedido de Nico) desde una sola plantilla:
# así un cambio de texto o de lámina se hace una vez y no diez.
# Uso: python3 tools/web.py   (desde la raíz del repo; escribe index.html y <idioma>/index.html)
# Las láminas son las de la tienda 1.0.5 (tools/laminas.json = sus titulares, para el alt);
# las imágenes salen de /mnt/project-files/nox/capturas-1.0.5/<idioma>/6.9-1320x2868 a 600 px.
import json, os, html

APP = 'https://apps.apple.com/app/id6798909766'  # sin país: Apple abre la tienda del visitante
MAIL = 'nico.kskff@gmail.com'
ROLLOS = [('PRT', 'KD PRT', '400', 'Kodak Portra 400'), ('EKT', 'KD EKT', '100', 'Kodak Ektar 100'),
          ('PRO', 'KD PRO', '100', 'Kodak Pro Image 100'), ('4H', 'FJ 4H', '400', 'Fujifilm Pro 400H'),
          ('SUP', 'FJ SUP', '400', 'Fujifilm Superia X-TRA 400'), ('ETR', 'FJ ETR', '320', 'Fujifilm Eterna'),
          ('VLV', 'FJ VLV', '50', 'Fujifilm Velvia 50'), ('PRV', 'FJ PRV', '100', 'Fujifilm Provia 100F'),
          ('ACR', 'FJ ACR', '100', 'Fujifilm Neopan Acros 100'), ('H5', 'IL H5', '400', 'Ilford HP5 Plus')]
MARCAS = 'Kodak, Portra, Ektar, Pro Image, Fujifilm, Superia, Eterna, Velvia, Provia, Neopan, Acros, Ilford'

# ruta = carpeta pública; el inglés vive en la raíz. priv = política de privacidad en ese idioma (si no, la inglesa).
T = {
'en': dict(nombre='English', ruta='', priv='privacy/',
  title='NOX Manual Film Camera for iPhone: analog 35mm look and real grain',
  desc='NOX is a manual film camera app for iPhone. Measured film looks, real grain and six manual controls. Photos come out finished. No subscription, no data collected.',
  h1='Film photos,<br>straight from the camera.',
  lead='NOX is a manual film camera for iPhone. The look is in the viewfinder before you press the shutter, so the photo comes out finished: no filters, no editing, nothing to export.',
  cta='Get NOX on the App Store', nota='Free to use · One purchase for 48 MP · No subscription',
  aria='NOX on the App Store', idioma='Language',
  rh2='Ten rolls. Pick one and load it.',
  rp='Each roll is its own film: its curve, its grain and its color, built from the published datasheet of the stock it is modeled on. Load one and shoot its 36 frames.',
  insp='Inspired by {}',
  rollos=['Warm skin, soft contrast.', 'Saturated color, very fine grain.', 'Warm everyday color.', 'Cool greens, pastel light.', 'Punchy consumer color.', 'Cinema negative, long and flat.', 'Slide film, deep saturation.', 'Slide film, neutral and clean.', 'Black and white, fine grain.', 'Black and white, classic grain.'],
  datos=['film rolls, each built from a published datasheet', 'manual numbers: exposure, ISO, shutter, focus, white balance, tint', 'frames per roll', 'accounts, ads, analytics or data collected'],
  th2="One tap if you don't know. Six numbers if you do.",
  tp='INSTA meters the scene the moment you tap and holds it. MANUAL hands you every value on a dial you can feel. Either way the grain, the curve and the color of the film are already in the frame.',
  ph2='Press', pp='Writing about NOX? Ask for a full-version code, photos and screenshots at {mail}. NOX is made by one person, Nicolas Kasakoff, in Argentina.',
  privacidad='Privacy', soporte='Support',
  legal=MARCAS + ' and HP5 are trademarks of their respective owners, named here only to describe the film each roll is modeled on. NOX is independent: it is not affiliated with, endorsed by, or licensed from any film manufacturer.'),
'es': dict(nombre='Español', ruta='es/', priv='es.html',
  title='NOX, cámara analógica manual para iPhone: look de película 35mm y grano real',
  desc='NOX es una cámara manual con look de película para iPhone. Película medida, grano real y seis controles manuales. La foto sale hecha. Sin suscripción y sin recolectar datos.',
  h1='Fotos de película,<br>directo de la cámara.',
  lead='NOX es una cámara manual con look de película para iPhone. El look está en el visor antes de disparar, así que la foto sale hecha: sin filtros, sin edición, nada que exportar.',
  cta='Descargar NOX en el App Store', nota='Gratis · Una sola compra para 48 MP · Sin suscripción',
  aria='NOX en el App Store', idioma='Idioma',
  rh2='Diez rollos. Elige uno y cárgalo.',
  rp='Cada rollo es su propia película: su curva, su grano y su color, construidos a partir de la hoja de datos publicada de la película en la que se basa. Carga uno y haz sus 36 fotos.',
  insp='Inspirado en {}',
  rollos=['Piel cálida, contraste suave.', 'Color saturado, grano muy fino.', 'Color cálido de todos los días.', 'Verdes fríos, luz pastel.', 'Color vivo de rollo de todos los días.', 'Negativo de cine, gran latitud y bajo contraste.', 'Diapositiva, saturación profunda.', 'Diapositiva, neutra y limpia.', 'Blanco y negro, grano fino.', 'Blanco y negro, grano clásico.'],
  datos=['rollos de película, cada uno construido desde una hoja de datos publicada', 'números manuales: exposición, ISO, obturador, foco, balance de blancos, tinte', 'cuadros por rollo', 'cuentas, anuncios, analíticas o datos recolectados'],
  th2='Un toque si no sabes. Seis números si sabes.',
  tp='INSTA mide la escena en el momento en que tocas y fija la exposición. MANUAL te da cada valor en un dial que sientes bajo el dedo. En los dos casos el grano, la curva y el color de la película ya están en el cuadro.',
  ph2='Prensa', pp='¿Vas a escribir sobre NOX? Pide un código de la versión completa, fotos y capturas a {mail}. NOX la hace una sola persona, Nicolas Kasakoff, en Argentina.',
  privacidad='Privacidad', soporte='Soporte',
  legal=MARCAS + ' y HP5 son marcas de sus respectivos dueños, nombradas aquí solo para describir la película en la que se basa cada rollo. NOX es independiente: no está afiliada a ningún fabricante de película ni cuenta con su aval o licencia.'),
'de': dict(nombre='Deutsch', ruta='de/',
  title='NOX Manuelle Filmkamera fürs iPhone: analoger 35-mm-Look und echtes Korn',
  desc='NOX ist eine manuelle Filmkamera-App fürs iPhone. Filmlooks auf Basis echter Messdaten, echtes Korn und sechs manuelle Einstellungen. Die Fotos kommen fertig heraus. Kein Abo, keine Datenerfassung.',
  h1='Filmfotos,<br>direkt aus der Kamera.',
  lead='NOX ist eine manuelle Filmkamera fürs iPhone. Der Look ist schon im Sucher, bevor du auslöst, also kommt das Foto fertig heraus: keine Filter, keine Bearbeitung, nichts zu exportieren.',
  cta='NOX im App Store laden', nota='Kostenlos nutzbar · Einmalkauf für 48 MP · Kein Abo',
  aria='NOX im App Store', idioma='Sprache',
  rh2='Zehn Filme. Wähle einen und leg ihn ein.',
  rp='Jeder Film hat seine eigene Kurve, sein Korn und seine Farbe, erstellt auf Basis des veröffentlichten Datenblatts des Originals, an das er angelehnt ist. Leg einen ein und belichte seine 36 Aufnahmen.',
  insp='Inspiriert von {}',
  rollos=['Warme Haut, weicher Kontrast.', 'Satte Farben, sehr feines Korn.', 'Warme Alltagsfarben.', 'Kühle Grüntöne, Pastelllicht.', 'Kräftige Farben, Film für jeden Tag.', 'Kinonegativ, großer Belichtungsspielraum, flach.', 'Diafilm, tiefe Sättigung.', 'Diafilm, neutral und klar.', 'Schwarzweiß, feines Korn.', 'Schwarzweiß, klassisches Korn.'],
  datos=['Filme, jeder auf Basis eines veröffentlichten Datenblatts', 'manuelle Werte: Belichtung, ISO, Verschlusszeit, Fokus, Weißabgleich, Tönung', 'Aufnahmen pro Film', 'Konten, Werbung, Analysen oder gesammelte Daten'],
  th2='Ein Tippen, wenn du es nicht weißt. Sechs Werte, wenn doch.',
  tp='INSTA misst die Szene in dem Moment, in dem du tippst, und hält die Belichtung fest. MANUAL gibt dir jeden Wert auf einem Rad, das du spürst. So oder so sind Korn, Kurve und Farbe des Films schon im Bild.',
  ph2='Presse', pp='Du schreibst über NOX? Frag unter {mail} nach einem Code für die Vollversion, nach Fotos und Screenshots. Hinter NOX steht eine einzige Person: Nicolas Kasakoff aus Argentinien.',
  privacidad='Datenschutz', soporte='Support',
  legal=MARCAS + ' und HP5 sind Marken ihrer jeweiligen Inhaber und werden hier nur genannt, um den Film zu beschreiben, an den jeder Film angelehnt ist. NOX ist unabhängig: weder mit einem Filmhersteller verbunden noch von einem solchen unterstützt oder lizenziert.'),
'fr': dict(nombre='Français', ruta='fr/',
  title='NOX Appareil argentique manuel pour iPhone : rendu 35 mm et vrai grain',
  desc='NOX est une app d’appareil photo argentique manuel pour iPhone. Des rendus de pellicule mesurés, un vrai grain et six réglages manuels. Les photos sortent finies. Sans abonnement, aucune donnée collectée.',
  h1='Le rendu argentique,<br>dès la prise de vue.',
  lead='NOX est un appareil argentique manuel pour iPhone. Le rendu est dans le viseur avant même de déclencher, alors la photo sort finie : sans filtre, sans retouche, rien à exporter.',
  cta='Télécharger NOX sur l’App Store', nota='Gratuit · Un seul achat pour le 48 MP · Sans abonnement',
  aria='NOX sur l’App Store', idioma='Langue',
  rh2='Dix pellicules. Choisissez-en une et chargez-la.',
  rp='Chaque pellicule a sa propre courbe, son grain et sa couleur, construits à partir de la fiche technique publiée du film dont elle s’inspire. Chargez-en une et prenez ses 36 vues.',
  insp='Inspirée de {}',
  rollos=['Peau chaude, contraste doux.', 'Couleurs saturées, grain très fin.', 'Couleurs chaudes du quotidien.', 'Verts froids, lumière pastel.', 'Couleurs vives grand public.', 'Négatif cinéma, grande latitude, rendu doux.', 'Diapositive, saturation profonde.', 'Diapositive, neutre et nette.', 'Noir et blanc, grain fin.', 'Noir et blanc, grain classique.'],
  datos=['pellicules, chacune construite à partir d’une fiche technique publiée', 'réglages manuels : exposition, ISO, vitesse, mise au point, balance des blancs, teinte', 'vues par pellicule', 'compte, publicité, statistique ou donnée collectée'],
  th2='Un simple toucher si vous débutez. Six réglages si vous maîtrisez.',
  tp='INSTA mesure la scène dès que vous touchez l’écran et mémorise la mesure. MANUAL vous donne chaque valeur sur une molette que l’on sent sous le doigt. Dans les deux cas, le grain, la courbe et la couleur de la pellicule sont déjà dans l’image.',
  ph2='Presse', pp='Vous écrivez sur NOX ? Demandez un code pour la version complète, des photos et des captures à {mail}. NOX est fait par une seule personne, Nicolas Kasakoff, en Argentine.',
  privacidad='Confidentialité', soporte='Assistance',
  legal=MARCAS + ' et HP5 sont des marques de leurs propriétaires respectifs, citées ici uniquement pour décrire le film dont s’inspire chaque pellicule. NOX est indépendant : il n’est affilié à aucun fabricant de pellicule, ni approuvé par l’un d’eux, ni produit sous licence.'),
'it': dict(nombre='Italiano', ruta='it/',
  title='NOX Fotocamera a pellicola manuale per iPhone: look analogico 35 mm e grana vera',
  desc='NOX è un’app di fotocamera a pellicola manuale per iPhone. Look di pellicola misurati, grana vera e sei controlli manuali. Le foto escono finite. Nessun abbonamento, nessun dato raccolto.',
  h1='Foto da pellicola,<br>direttamente dalla fotocamera.',
  lead='NOX è una fotocamera a pellicola manuale per iPhone. Il look è nel mirino prima ancora di scattare, così la foto esce finita: niente filtri, niente ritocchi, niente da esportare.',
  cta='Scarica NOX dall’App Store', nota='Gratis · Un solo acquisto per i 48 MP · Nessun abbonamento',
  aria='NOX sull’App Store', idioma='Lingua',
  rh2='Dieci rullini. Scegline uno e caricalo.',
  rp='Ogni rullino è una pellicola a sé: la sua curva, la sua grana e il suo colore, costruiti a partire dalla scheda tecnica pubblicata della pellicola a cui si ispira. Caricane uno e scatta i suoi 36 fotogrammi.',
  insp='Ispirato a {}',
  rollos=['Pelle calda, contrasto morbido.', 'Colori saturi, grana finissima.', 'Colori caldi di tutti i giorni.', 'Verdi freddi, luce pastello.', 'Colori vivaci da rullino di tutti i giorni.', 'Negativo cinema, ampia latitudine, contrasto basso.', 'Diapositiva, saturazione profonda.', 'Diapositiva, neutra e pulita.', 'Bianco e nero, grana fine.', 'Bianco e nero, grana classica.'],
  datos=['rullini, ognuno costruito da una scheda tecnica pubblicata', 'valori manuali: esposizione, ISO, tempo, fuoco, bilanciamento del bianco, tinta', 'fotogrammi per rullino', 'account, pubblicità, statistiche o dati raccolti'],
  th2='Un tocco se sei alle prime armi. Sei valori se sai cosa fai.',
  tp='INSTA misura la scena nel momento in cui tocchi e blocca l’esposizione. MANUAL ti dà ogni valore su una ghiera che senti sotto il dito. In entrambi i casi la grana, la curva e il colore della pellicola sono già nell’immagine.',
  ph2='Stampa', pp='Scrivi di NOX? Chiedi un codice per la versione completa, foto e schermate a {mail}. NOX è fatto da una sola persona, Nicolas Kasakoff, in Argentina.',
  privacidad='Privacy', soporte='Supporto',
  legal=MARCAS + ' e HP5 sono marchi dei rispettivi proprietari, citati qui solo per descrivere la pellicola a cui si ispira ogni rullino. NOX è indipendente: non è affiliato ad alcun produttore di pellicole, né approvato o concesso in licenza da alcuno di essi.'),
'pt-BR': dict(nombre='Português', ruta='pt-br/',
  title='NOX Câmera de filme manual para iPhone: visual analógico 35 mm e grão real',
  desc='NOX é um app de câmera de filme manual para iPhone. Simulações de filme medidas, grão real e seis controles manuais. As fotos já saem prontas. Sem assinatura, nenhum dado coletado.',
  h1='Fotos de filme,<br>direto da câmera.',
  lead='NOX é uma câmera de filme manual para iPhone. O visual já está no visor antes de você disparar, então a foto sai pronta: sem filtros, sem edição, nada para exportar.',
  cta='Baixar o NOX na App Store', nota='Grátis para usar · Compra única para 48 MP · Sem assinatura',
  aria='NOX na App Store', idioma='Idioma',
  rh2='Dez filmes. Escolha um e carregue.',
  rp='Cada filme tem sua própria curva, seu grão e sua cor, construídos a partir da ficha técnica publicada do filme em que se inspira. Carregue um e faça suas 36 poses.',
  insp='Inspirado em {}',
  rollos=['Pele quente, contraste suave.', 'Cores saturadas, grão muito fino.', 'Cores quentes do dia a dia.', 'Verdes frios, luz pastel.', 'Cores vivas de filme popular.', 'Negativo de cinema, grande latitude e baixo contraste.', 'Diapositivo, saturação profunda.', 'Diapositivo, neutro e limpo.', 'Preto e branco, grão fino.', 'Preto e branco, grão clássico.'],
  datos=['filmes, cada um construído a partir de uma ficha técnica publicada', 'valores manuais: exposição, ISO, obturador, foco, balanço de branco, matiz', 'poses por filme', 'contas, anúncios, análises ou dados coletados'],
  th2='Um toque se você não sabe. Seis números se você sabe.',
  tp='O INSTA mede a cena no momento em que você toca e a mantém. O MANUAL te dá cada valor em um dial que dá para sentir. Nos dois casos, o grão, a curva e a cor do filme já estão no quadro.',
  ph2='Imprensa', pp='Vai escrever sobre o NOX? Peça um código da versão completa, fotos e capturas de tela em {mail}. O NOX é feito por uma só pessoa, Nicolas Kasakoff, na Argentina.',
  privacidad='Privacidade', soporte='Suporte',
  legal=MARCAS + ' e HP5 são marcas de seus respectivos titulares, citadas aqui apenas para descrever o filme em que cada rolo se inspira. O NOX é independente: não é afiliado a nenhum fabricante de filmes, nem endossado ou licenciado por eles.'),
'ja': dict(nombre='日本語', ruta='ja/',
  title='NOX マニュアル・フィルムカメラ for iPhone：35mmアナログの質感と本物の粒子',
  desc='NOXはiPhoneのためのマニュアル・フィルムカメラアプリです。測定にもとづくフィルムの描写、本物の粒子、6つのマニュアル設定。写真は撮った時点で仕上がっています。サブスクなし、データ収集なし。',
  h1='フィルムの写真を、<br>カメラからそのまま。',
  lead='NOXはiPhoneのためのマニュアル・フィルムカメラです。シャッターを切る前から、ファインダーにフィルムの描写が映っています。だから写真は撮った時点で完成。フィルターも、編集も、書き出しもいりません。',
  cta='App StoreでNOXを入手', nota='無料で使えます · 48MPは買い切り · サブスクなし',
  aria='App StoreのNOX', idioma='言語',
  rh2='10本のフィルム。1本選んで、装填する。',
  rp='それぞれのフィルムが、固有のカーブ、粒子、色を持っています。どれも、もとになったフィルムの公開データシートから組み立てました。1本装填して、36枚を撮りきってください。',
  insp='{}から着想',
  rollos=['暖かい肌色、やわらかなコントラスト。', '鮮やかな色、ごく細かな粒子。', '暖かみのある日常の色。', '涼しげな緑、パステル調の光。', '元気な色の定番カラーネガ。', '映画用ネガ、ラチチュードが広くフラット。', 'リバーサル、深い彩度。', 'リバーサル、ニュートラルでクリア。', 'モノクロ、細かな粒子。', 'モノクロ、クラシックな粒子。'],
  datos=['本のフィルム。どれも公開データシートから構築', 'つのマニュアル値：露出、ISO、シャッター、ピント、ホワイトバランス、色かぶり補正', '枚撮り', 'アカウント、広告、解析、データ収集'],
  th2='わからなければ、タップひとつ。わかるなら、6つの数値。',
  tp='INSTAはタップした瞬間にシーンを測光し、その露出を保持します。MANUALでは、すべての値を手応えのあるダイヤルで操作できます。どちらでも、フィルムの粒子、カーブ、色はすでに写真の中にあります。',
  ph2='プレス', pp='NOXについて記事を書かれる方へ。製品版のコード、写真、スクリーンショットは {mail} までご連絡ください。NOXはアルゼンチンのNicolas Kasakoffがひとりで作っています。',
  privacidad='プライバシー', soporte='サポート',
  legal='Kodak、Portra、Ektar、Pro Image、Fujifilm、Superia、Eterna、Velvia、Provia、Neopan、Acros、Ilford、HP5は各社の商標であり、ここでは各フィルムが何をもとにしているかを説明するためにのみ記載しています。NOXは独立したアプリであり、いずれのフィルムメーカーとも提携・承認・ライセンス関係はありません。'),
'ko': dict(nombre='한국어', ruta='ko/',
  title='NOX iPhone용 수동 필름 카메라: 35mm 아날로그 룩과 진짜 그레인',
  desc='NOX는 iPhone용 수동 필름 카메라 앱입니다. 측정으로 만든 필름 룩, 진짜 그레인, 여섯 가지 수동 설정. 사진은 찍는 순간 완성됩니다. 구독 없음, 데이터 수집 없음.',
  h1='필름 사진을,<br>카메라에서 바로.',
  lead='NOX는 iPhone용 수동 필름 카메라입니다. 셔터를 누르기 전부터 뷰파인더에 필름의 룩이 보이고, 그래서 사진은 찍는 순간 완성됩니다. 필터도, 보정도, 내보내기도 필요 없습니다.',
  cta='App Store에서 NOX 받기', nota='무료로 사용 · 48MP는 한 번 구매 · 구독 없음',
  aria='App Store의 NOX', idioma='언어',
  rh2='필름 10롤. 하나를 골라 장전하세요.',
  rp='각 롤은 저마다의 필름입니다. 곡선, 그레인, 색을 모두 바탕이 된 필름의 공개 데이터시트로 만들었습니다. 하나를 장전하고 36컷을 찍어 보세요.',
  insp='{}에서 영감을 받음',
  rollos=['따뜻한 피부, 부드러운 대비.', '선명한 색, 아주 고운 그레인.', '따뜻한 일상의 색.', '차가운 초록, 파스텔 빛.', '생생한 대중 필름의 색.', '시네마 네거티브, 관용도가 넓고 플랫한 톤.', '슬라이드 필름, 깊은 채도.', '슬라이드 필름, 중립적이고 깨끗한 색.', '흑백, 고운 그레인.', '흑백, 클래식한 그레인.'],
  datos=['롤의 필름, 모두 공개 데이터시트로 제작', '가지 수동 값: 노출, ISO, 셔터, 초점, 화이트 밸런스, 색조', '컷, 롤 하나당', '계정, 광고, 분석, 데이터 수집'],
  th2='모르면 탭 한 번. 알면 숫자 여섯 개.',
  tp='INSTA는 탭하는 순간 장면을 측광하고 그 노출을 유지합니다. MANUAL에서는 모든 값을 손끝에 감기는 다이얼로 조절합니다. 어느 쪽이든 필름의 그레인, 곡선, 색은 이미 사진 안에 있습니다.',
  ph2='언론 문의', pp='NOX에 대해 글을 쓰시나요? 정식 버전 코드, 사진, 스크린샷은 {mail}로 요청해 주세요. NOX는 아르헨티나의 Nicolas Kasakoff 한 사람이 만듭니다.',
  privacidad='개인정보', soporte='지원',
  legal='Kodak, Portra, Ektar, Pro Image, Fujifilm, Superia, Eterna, Velvia, Provia, Neopan, Acros, Ilford, HP5는 각 소유자의 상표이며, 각 롤이 어떤 필름을 바탕으로 했는지 설명하기 위해서만 표기했습니다. NOX는 독립 앱으로, 어떤 필름 제조사와도 제휴, 보증, 라이선스 관계가 없습니다.'),
'zh-Hans': dict(nombre='简体中文', ruta='zh-hans/',
  title='NOX iPhone 手动胶片相机：35mm 模拟质感与真实颗粒',
  desc='NOX 是一款 iPhone 手动胶片相机应用。经过测量的胶片质感、真实颗粒和六项手动设置。照片拍完即成片。无订阅，不收集任何数据。',
  h1='胶片质感的照片，<br>相机直出。',
  lead='NOX 是一款 iPhone 手动胶片相机。按下快门之前，取景器里就已经是胶片的样子，所以照片拍完即成片：无需滤镜，无需后期，无需导出。',
  cta='在 App Store 下载 NOX', nota='免费使用 · 一次购买解锁 48MP · 无订阅',
  aria='App Store 上的 NOX', idioma='语言',
  rh2='十款胶卷。选一卷，装进去。',
  rp='每一卷都是独立的胶片：它的曲线、颗粒和色彩，都依据所参考胶片公开的技术资料构建。装上一卷，拍完它的 36 张。',
  insp='灵感来自 {}',
  rollos=['肤色温暖，反差柔和。', '色彩饱和，颗粒极细。', '温暖的日常色彩。', '清冷的绿色，粉彩般的光线。', '鲜明的大众胶卷色彩。', '电影负片，宽容度大，影调平。', '反转片，饱和度深。', '反转片，中性干净。', '黑白，细颗粒。', '黑白，经典颗粒。'],
  datos=['款胶卷，均依据公开技术资料构建', '项手动数值：曝光、ISO、快门、对焦、白平衡、色调', '张/卷', '账号、广告、统计分析或数据收集'],
  th2='不懂，就轻点一下。懂，就有六个数字。',
  tp='INSTA 在你轻点的瞬间测光并保持。MANUAL 让你用有手感的拨盘调整每一个数值。无论哪种，胶片的颗粒、曲线和色彩都已经在画面里。',
  ph2='媒体', pp='想报道 NOX？可发邮件至 {mail} 索取完整版兑换码、照片和截图。NOX 由 Nicolas Kasakoff 一人在阿根廷开发。',
  privacidad='隐私', soporte='支持',
  legal='Kodak、Portra、Ektar、Pro Image、Fujifilm、Superia、Eterna、Velvia、Provia、Neopan、Acros、Ilford 和 HP5 是其各自所有者的商标，此处仅用于说明每卷胶片所参考的原型。NOX 为独立应用，与任何胶片制造商均无关联，亦未获其认可或授权。'),
'zh-Hant': dict(nombre='繁體中文', ruta='zh-hant/',
  title='NOX iPhone 手動底片相機：35mm 類比質感與真實顆粒',
  desc='NOX 是一款 iPhone 手動底片相機 App。經過量測的底片質感、真實顆粒與六項手動設定。照片拍完即成品。無訂閱，不收集任何資料。',
  h1='底片質感的照片，<br>相機直出。',
  lead='NOX 是一款 iPhone 手動底片相機。按下快門之前，觀景窗裡就已經是底片的樣子，所以照片拍完即成品：不需濾鏡，不需後製，不需匯出。',
  cta='在 App Store 下載 NOX', nota='免費使用 · 一次購買解鎖 48MP · 無訂閱',
  aria='App Store 上的 NOX', idioma='語言',
  rh2='十款底片。選一卷，裝進去。',
  rp='每一卷都是獨立的底片：它的曲線、顆粒與色彩，都依據所參考底片公開的技術資料建構。裝上一卷，拍完它的 36 張。',
  insp='靈感來自 {}',
  rollos=['膚色溫暖，反差柔和。', '色彩飽和，顆粒極細。', '溫暖的日常色彩。', '清冷的綠色，粉彩般的光線。', '鮮明的大眾底片色彩。', '電影負片，寬容度大，影調平。', '正片，飽和度深。', '正片，中性乾淨。', '黑白，細顆粒。', '黑白，經典顆粒。'],
  datos=['款底片，皆依據公開技術資料建構', '項手動數值：曝光、ISO、快門、對焦、白平衡、色調', '張/卷', '帳號、廣告、數據分析或資料收集'],
  th2='不懂，就輕點一下。懂，就有六個數字。',
  tp='INSTA 在你輕點的瞬間測光並保持。MANUAL 讓你用有手感的撥盤調整每一個數值。無論哪一種，底片的顆粒、曲線與色彩都已經在畫面裡。',
  ph2='媒體', pp='想報導 NOX？請來信 {mail} 索取完整版兌換碼、照片與截圖。NOX 由 Nicolas Kasakoff 一人在阿根廷開發。',
  privacidad='隱私權', soporte='支援',
  legal='Kodak、Portra、Ektar、Pro Image、Fujifilm、Superia、Eterna、Velvia、Provia、Neopan、Acros、Ilford 與 HP5 為其各自所有者之商標，此處僅用於說明每卷底片所參考的原型。NOX 為獨立 App，與任何底片製造商皆無關聯，亦未獲其認可或授權。'),
'hi': dict(nombre='हिन्दी', ruta='hi/',
  title='NOX iPhone के लिए मैनुअल फ़िल्म कैमरा: 35mm एनालॉग लुक और असली ग्रेन',
  desc='NOX iPhone के लिए एक मैनुअल फ़िल्म कैमरा ऐप है। असली माप पर आधारित फ़िल्म लुक, असली ग्रेन और छह मैनुअल कंट्रोल। तस्वीर कैमरे से ही तैयार निकलती है। कोई सब्सक्रिप्शन नहीं, कोई डेटा इकट्ठा नहीं किया जाता।',
  h1='फ़िल्म जैसी तस्वीरें,<br>सीधे कैमरे से।',
  lead='NOX iPhone के लिए एक मैनुअल फ़िल्म कैमरा है। शटर दबाने से पहले ही फ़िल्म का लुक व्यूफ़ाइंडर में दिखता है, इसलिए तस्वीर तैयार निकलती है: न फ़िल्टर, न एडिटिंग, न कुछ एक्सपोर्ट करने की ज़रूरत।',
  cta='App Store से NOX पाएँ', nota='मुफ़्त इस्तेमाल · 48 MP के लिए एक बार की ख़रीद · कोई सब्सक्रिप्शन नहीं',
  aria='App Store पर NOX', idioma='भाषा',
  rh2='दस फ़िल्म रोल। एक चुनें और लोड करें।',
  rp='हर रोल अपनी अलग फ़िल्म है: उसका अपना कर्व, अपना ग्रेन और अपना रंग, जो उस फ़िल्म की प्रकाशित डेटाशीट से बनाया गया है जिस पर वह आधारित है। एक लोड करें और उसके 36 फ़्रेम खींचें।',
  insp='{} से प्रेरित',
  rollos=['गर्म स्किन टोन, नरम कंट्रास्ट।', 'चटख, भरपूर रंग, बहुत बारीक ग्रेन।', 'रोज़मर्रा के गर्म रंग।', 'ठंडे हरे रंग, पेस्टल रोशनी।', 'चटख रंगों वाली रोज़ की फ़िल्म।', 'सिनेमा नेगेटिव, लंबी रेंज और कम कंट्रास्ट।', 'स्लाइड फ़िल्म, गहरा सैचुरेशन।', 'स्लाइड फ़िल्म, न्यूट्रल और साफ़।', 'ब्लैक एंड व्हाइट, बारीक ग्रेन।', 'ब्लैक एंड व्हाइट, क्लासिक ग्रेन।'],
  datos=['फ़िल्म रोल, हर एक प्रकाशित डेटाशीट से बना', 'मैनुअल नंबर: एक्सपोज़र, ISO, शटर, फ़ोकस, व्हाइट बैलेंस, टिंट', 'फ़्रेम प्रति रोल', 'अकाउंट, विज्ञापन, एनालिटिक्स या इकट्ठा किया गया डेटा'],
  th2='नहीं जानते तो एक टैप। जानते हैं तो छह नंबर।',
  tp='INSTA टैप करते ही सीन की रोशनी मापता है और उसे लॉक कर देता है। MANUAL आपको हर वैल्यू एक ऐसे डायल पर देता है जिसे आप उंगली से महसूस कर सकते हैं। दोनों ही मोड में फ़िल्म का ग्रेन, कर्व और रंग पहले से फ़्रेम में होता है।',
  ph2='प्रेस', pp='NOX के बारे में लिख रहे हैं? फ़ुल वर्ज़न का कोड, तस्वीरों और स्क्रीनशॉट्स के लिए {mail} पर लिखें। NOX को अर्जेंटीना में एक ही व्यक्ति, Nicolas Kasakoff, बनाते हैं।',
  privacidad='प्राइवेसी', soporte='सपोर्ट',
  legal=MARCAS + ' और HP5 अपने-अपने मालिकों के ट्रेडमार्क हैं। इनका नाम यहाँ सिर्फ़ यह बताने के लिए है कि हर रोल किस फ़िल्म पर आधारित है। NOX स्वतंत्र है: यह किसी भी फ़ोटोग्राफ़िक फ़िल्म बनाने वाली कंपनी से जुड़ा, उसके द्वारा समर्थित या लाइसेंस प्राप्त नहीं है।'),
}
DOM = 'https://noxcamera.com/'
LAM = json.load(open('tools/laminas.json', encoding='utf-8'))
NUM = ['10', '6', '36', '0']


def pagina(L):
    t = T[L]; up = '../' if t['ruta'] else ''
    url = DOM + t['ruta']; img = f'{up}app/img/'
    e = html.escape
    alts = '\n'.join(
        f'    <img src="{img}laminas/{L.lower()}/{i:02d}.jpg" width="600" height="1304" alt="{e(h)} {e(s)}" loading="{"eager" if i < 4 else "lazy"}">'
        for i, (h, s) in enumerate(LAM[L], 1))
    rollos = '\n'.join(
        f'      <li><img src="{img}rollos/{k}.png" width="52" height="52" alt=""><div><b>{n} <span>{iso}</span></b><em>{e(t["insp"].format(ref))}</em><small>{e(d)}</small></div></li>'
        for (k, n, iso, ref), d in zip(ROLLOS, t['rollos']))
    datos = '\n'.join(f'    <div><dt>{n}</dt><dd>{e(d)}</dd></div>' for n, d in zip(NUM, t['datos']))
    alt = '\n'.join(f'<link rel="alternate" hreflang="{k}" href="{DOM}{v["ruta"]}">' for k, v in T.items())
    idiomas = ' '.join(
        f'<a href="{(up + v["ruta"]) or "./"}" hreflang="{k}" lang="{k}"' + (' aria-current="page"' if k == L else '') + f'>{v["nombre"]}</a>'
        for k, v in T.items())
    mail = f'<a href="mailto:{MAIL}?subject=NOX%20press">{MAIL}</a>'
    priv = up + t.get('priv', 'privacy/')
    ld = json.dumps({"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "NOX Manual Film Camera",
                     "operatingSystem": "iOS", "applicationCategory": "MultimediaApplication", "inLanguage": L,
                     "description": t['desc'], "url": url, "downloadUrl": APP, "image": DOM + "app/img/icon.png",
                     "screenshot": f"{DOM}app/img/laminas/{L.lower()}/01.jpg",
                     "author": {"@type": "Person", "name": "Nicolas Kasakoff"},
                     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<meta name="apple-itunes-app" content="app-id=6798909766">
<link rel="canonical" href="{url}">
{alt}
<link rel="alternate" hreflang="x-default" href="{DOM}">
<link rel="icon" href="{img}icon.png">
<link rel="apple-touch-icon" href="{img}icon.png">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:image" content="{DOM}app/img/laminas/{L.lower()}/01.jpg">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#000000">
<script type="application/ld+json">
{ld}
</script>
<link rel="stylesheet" href="{up}app/nox.css">
</head>
<body>
<header>
  <a class="marca" href="./"><img src="{img}icon.png" width="36" height="36" alt="">NOX</a>
  <a class="idioma" href="#idiomas">{e(t['idioma'])}: {t['nombre']}</a>
</header>
<main>
  <section class="hero">
    <h1>{t['h1']}</h1>
    <p class="lead">{e(t['lead'])}</p>
    <a class="cta" href="{APP}">{e(t['cta'])}</a>
    <p class="nota">{e(t['nota'])}</p>
  </section>
  <section class="laminas" aria-label="{e(t['aria'])}">
{alts}
  </section>
  <section class="texto rollos" id="rolls">
    <h2>{e(t['rh2'])}</h2>
    <p>{e(t['rp'])}</p>
    <ul>
{rollos}
    </ul>
  </section>
  <dl class="datos">
{datos}
  </dl>
  <section class="texto">
    <h2>{e(t['th2'])}</h2>
    <p>{e(t['tp'])}</p>
    <a class="cta" href="{APP}">{e(t['cta'])}</a>
  </section>
  <section class="texto prensa">
    <h2>{e(t['ph2'])}</h2>
    <p>{e(t['pp']).replace('{mail}', mail)}</p>
  </section>
</main>
<footer>
  <nav class="idiomas" id="idiomas" aria-label="{e(t['idioma'])}">{idiomas}</nav>
  <p><a href="{priv}">{e(t['privacidad'])}</a> <a href="{up}support.html">{e(t['soporte'])}</a></p>
  <p class="legal">{e(t['legal'])}</p>
</footer>
<script data-goatcounter="https://noxcamera.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
'''


for L, t in T.items():
    destino = (t['ruta'] or '') + 'index.html'
    os.makedirs(os.path.dirname(destino) or '.', exist_ok=True)
    open(destino, 'w', encoding='utf-8').write(pagina(L))
    print(destino)
