# Christianity Graph

## Estratégias

### Raspagem de texto

1. Raspar o catálogo do site (https://www.earlychristianwritings.com/) e criar um json com os seguintes campos:
    - title
    - url
2. Para cada url:
    - Criar o diretório "data/<title>"
    - Procurar a lista de textos na label "Text" do html
    - Entrar no primeiro link da lista (salvar título do link)
    - Se for no site www.earlychristianwritings.com, extrair texto principal.
    - Salvar o texto em "data/<title>/<titulo-do-link>.txt"
 
### NER

1. Para cada arquivo em "data":
    - Fazer o NER (Person, Location, Event)
    - Patterns para o spaCy (filtragem):

```python
patterns = [
    # ==========================================
    # 1. PESSOAS (Atores Históricos e Teológicos)
    # ==========================================
    {"label": "NODE_PESSOA:Jesus_de_Nazare", "pattern": "Jesus"},
    {"label": "NODE_PESSOA:Jesus_de_Nazare", "pattern": "Christ"},
    {"label": "NODE_PESSOA:Simao_Pedro", "pattern": "Peter"},
    {"label": "NODE_PESSOA:Simao_Pedro", "pattern": "Simon Peter"},
    {"label": "NODE_PESSOA:Simao_Pedro", "pattern": "Cephas"},
    {"label": "NODE_PESSOA:Tiago_o_Justo", "pattern": "James the Just"},
    {"label": "NODE_PESSOA:Tiago_o_Justo", "pattern": "James, brother of the Lord"},
    {"label": "NODE_PESSOA:Paulo_de_Tarso", "pattern": "Paul"},
    {"label": "NODE_PESSOA:Paulo_de_Tarso", "pattern": "Saul"},
    {"label": "NODE_PESSOA:Joao_Batista", "pattern": "John the Baptist"},
    {"label": "NODE_PESSOA:Maria_Madalena", "pattern": "Mary Magdalene"},
    {"label": "NODE_PESSOA:Judas_Iscariotes", "pattern": "Judas Iscariot"},
    {"label": "NODE_PESSOA:Poncio_Pilatos", "pattern": "Pilate"},
    {"label": "NODE_PESSOA:Poncio_Pilatos", "pattern": "Pontius Pilate"},
    {"label": "NODE_PESSOA:Imperador_Nero", "pattern": "Nero"},
    {"label": "NODE_PESSOA:Imperador_Tiberio", "pattern": "Tiberius"},
    
    # ==========================================
    # 2. EVENTOS (Marcos e Validações)
    # ==========================================
    {"label": "NODE_EVENTO:Crucificacao", "pattern": "crucifixion"},
    {"label": "NODE_EVENTO:Crucificacao", "pattern": "crucified"},
    {"label": "NODE_EVENTO:Ressurreicao", "pattern": "resurrection"},
    {"label": "NODE_EVENTO:Ressurreicao", "pattern": "rose from the dead"},
    {"label": "NODE_EVENTO:Batismo", "pattern": "baptism"},
    {"label": "NODE_EVENTO:Batismo", "pattern": "baptized"},
    {"label": "NODE_EVENTO:Destruicao_Templo", "pattern": "destruction of the temple"},
    {"label": "NODE_EVENTO:Incendio_Roma", "pattern": "fire of Rome"},
    {"label": "NODE_EVENTO:Martirio", "pattern": "martyrdom"},
    
    # ==========================================
    # 3. DOCUMENTOS E AUTORES (Early Christian Writings)
    # ==========================================
    {"label": "NODE_DOC:Passion_Narrative", "pattern": "Passion Narrative"},
    {"label": "NODE_DOC:Lost_Sayings_Gospel_Q", "pattern": "Lost Sayings Gospel Q"},
    {"label": "NODE_DOC:1_Thessalonians", "pattern": "1 Thessalonians"},
    {"label": "NODE_DOC:Philippians", "pattern": "Philippians"},
    {"label": "NODE_DOC:Galatians", "pattern": "Galatians"},
    {"label": "NODE_DOC:1_Corinthians", "pattern": "1 Corinthians"},
    {"label": "NODE_DOC:2_Corinthians", "pattern": "2 Corinthians"},
    {"label": "NODE_DOC:Romans", "pattern": "Romans"},
    {"label": "NODE_DOC:Philemon", "pattern": "Philemon"},
    {"label": "NODE_DOC:Colossians", "pattern": "Colossians"},
    {"label": "NODE_DOC:Signs_Gospel", "pattern": "Signs Gospel"},
    {"label": "NODE_DOC:Book_of_Hebrews", "pattern": "Book of Hebrews"},
    {"label": "NODE_DOC:Didache", "pattern": "Didache"},
    {"label": "NODE_DOC:Gospel_of_Thomas", "pattern": "Gospel of Thomas"},
    {"label": "NODE_DOC:Oxyrhynchus_1224_Gospel", "pattern": "Oxyrhynchus 1224 Gospel"},
    {"label": "NODE_DOC:Apocalypse_of_Adam", "pattern": "Apocalypse of Adam"},
    {"label": "NODE_DOC:Eugnostos_the_Blessed", "pattern": "Eugnostos the Blessed"},
    {"label": "NODE_DOC:Sophia_of_Jesus_Christ", "pattern": "Sophia of Jesus Christ"},
    {"label": "NODE_DOC:Gospel_of_Mark", "pattern": "Gospel of Mark"},
    {"label": "NODE_DOC:Epistle_of_James", "pattern": "Epistle of James"},
    {"label": "NODE_DOC:Egerton_Gospel", "pattern": "Egerton Gospel"},
    {"label": "NODE_DOC:Gospel_of_Peter", "pattern": "Gospel of Peter"},
    {"label": "NODE_DOC:Secret_Mark", "pattern": "Secret Mark"},
    {"label": "NODE_DOC:Fayyum_Fragment", "pattern": "Fayyum Fragment"},
    {"label": "NODE_DOC:Testaments_of_the_Twelve_Patriarchs", "pattern": "Testaments of the Twelve Patriarchs"},
    {"label": "NODE_DOC:Mara_Bar_Serapion", "pattern": "Mara Bar Serapion"},
    {"label": "NODE_DOC:2_Thessalonians", "pattern": "2 Thessalonians"},
    {"label": "NODE_DOC:Ephesians", "pattern": "Ephesians"},
    {"label": "NODE_DOC:Gospel_of_Matthew", "pattern": "Gospel of Matthew"},
    {"label": "NODE_DOC:1_Peter", "pattern": "1 Peter"},
    {"label": "NODE_DOC:Epistle_of_Barnabas", "pattern": "Epistle of Barnabas"},
    {"label": "NODE_DOC:Gospel_of_Luke", "pattern": "Gospel of Luke"},
    {"label": "NODE_DOC:Acts_of_the_Apostles", "pattern": "Acts of the Apostles"},
    {"label": "NODE_DOC:1_Clement", "pattern": "1 Clement"},
    {"label": "NODE_DOC:Gospel_of_the_Egyptians", "pattern": "Gospel of the Egyptians"},
    {"label": "NODE_DOC:Gospel_of_the_Hebrews", "pattern": "Gospel of the Hebrews"},
    {"label": "NODE_DOC:Christian_Sibyllines", "pattern": "Christian Sibyllines"},
    {"label": "NODE_DOC:Revelation", "pattern": "Revelation"},
    {"label": "NODE_DOC:Gospel_of_John", "pattern": "Gospel of John"},
    {"label": "NODE_DOC:1_John", "pattern": "1 John"},
    {"label": "NODE_DOC:2_John", "pattern": "2 John"},
    {"label": "NODE_DOC:3_John", "pattern": "3 John"},
    {"label": "NODE_DOC:Epistle_of_Jude", "pattern": "Epistle of Jude"},
    {"label": "NODE_DOC:Flavius_Josephus", "pattern": "Flavius Josephus"},
    {"label": "NODE_DOC:1_Timothy", "pattern": "1 Timothy"},
    {"label": "NODE_DOC:2_Timothy", "pattern": "2 Timothy"},
    {"label": "NODE_DOC:Titus", "pattern": "Titus"},
    {"label": "NODE_DOC:Apocalypse_of_Peter", "pattern": "Apocalypse of Peter"},
    {"label": "NODE_DOC:Secret_Book_of_James", "pattern": "Secret Book of James"},
    {"label": "NODE_DOC:Preaching_of_Peter", "pattern": "Preaching of Peter"},
    {"label": "NODE_DOC:Gospel_of_the_Ebionites", "pattern": "Gospel of the Ebionites"},
    {"label": "NODE_DOC:Gospel_of_the_Nazoreans", "pattern": "Gospel of the Nazoreans"},
    {"label": "NODE_DOC:Shepherd_of_Hermas", "pattern": "Shepherd of Hermas"},
    {"label": "NODE_DOC:2_Peter", "pattern": "2 Peter"},
    {"label": "NODE_DOC:Odes_of_Solomon", "pattern": "Odes of Solomon"},
    {"label": "NODE_DOC:Gospel_of_Eve", "pattern": "Gospel of Eve"},
    {"label": "NODE_DOC:Thunder_Perfect_Mind", "pattern": "Thunder, Perfect Mind"},
    {"label": "NODE_DOC:Book_of_Elchasai", "pattern": "Book of Elchasai"},
    {"label": "NODE_DOC:Ignatius_of_Antioch", "pattern": "Ignatius of Antioch"},
    {"label": "NODE_DOC:Polycarp_to_the_Philippians", "pattern": "Polycarp to the Philippians"},
    {"label": "NODE_DOC:Papias", "pattern": "Papias"},
    {"label": "NODE_DOC:Oxyrhynchus_840_Gospel", "pattern": "Oxyrhynchus 840 Gospel"},
    {"label": "NODE_DOC:Traditions_of_Matthias", "pattern": "Traditions of Matthias"},
    {"label": "NODE_DOC:Pliny_the_Younger", "pattern": "Pliny the Younger"},
    {"label": "NODE_DOC:Suetonius", "pattern": "Suetonius"},
    {"label": "NODE_DOC:Tacitus", "pattern": "Tacitus"},
    {"label": "NODE_DOC:Quadratus_of_Athens", "pattern": "Quadratus of Athens"},
    {"label": "NODE_DOC:Apology_of_Aristides", "pattern": "Apology of Aristides"},
    {"label": "NODE_DOC:Basilides", "pattern": "Basilides"},
    {"label": "NODE_DOC:Naassene_Fragment", "pattern": "Naassene Fragment"},
    {"label": "NODE_DOC:Valentinus", "pattern": "Valentinus"},
    {"label": "NODE_DOC:Apocryphon_of_John", "pattern": "Apocryphon of John"},
    {"label": "NODE_DOC:Gospel_of_Mary", "pattern": "Gospel of Mary"},
    {"label": "NODE_DOC:Dialogue_of_the_Savior", "pattern": "Dialogue of the Savior"},
    {"label": "NODE_DOC:Gospel_of_the_Savior", "pattern": "Gospel of the Savior"},
    {"label": "NODE_DOC:2nd_Apocalypse_of_James", "pattern": "2nd Apocalypse of James"},
    {"label": "NODE_DOC:Trimorphic_Protennoia", "pattern": "Trimorphic Protennoia"},
    {"label": "NODE_DOC:Gospel_of_Perfection", "pattern": "Gospel of Perfection"},
    {"label": "NODE_DOC:Genna_Marias", "pattern": "Genna Marias"},
    {"label": "NODE_DOC:Marcion", "pattern": "Marcion"},
    {"label": "NODE_DOC:Aristo_of_Pella", "pattern": "Aristo of Pella"},
    {"label": "NODE_DOC:Epiphanes_On_Righteousness", "pattern": "Epiphanes On Righteousness"},
    {"label": "NODE_DOC:Ophite_Diagrams", "pattern": "Ophite Diagrams"},
    {"label": "NODE_DOC:2_Clement", "pattern": "2 Clement"},
    {"label": "NODE_DOC:Gospel_of_Judas", "pattern": "Gospel of Judas"},
    {"label": "NODE_DOC:Epistle_of_Mathetes_to_Diognetus", "pattern": "Epistle of Mathetes to Diognetus"},
    {"label": "NODE_DOC:Epistula_Apostolorum", "pattern": "Epistula Apostolorum"},
    {"label": "NODE_DOC:Ptolemy", "pattern": "Ptolemy"},
    {"label": "NODE_DOC:Isidore", "pattern": "Isidore"},
    {"label": "NODE_DOC:Fronto", "pattern": "Fronto"},
    {"label": "NODE_DOC:Infancy_Gospel_of_James", "pattern": "Infancy Gospel of James"},
    {"label": "NODE_DOC:Infancy_Gospel_of_Thomas", "pattern": "Infancy Gospel of Thomas"},
    {"label": "NODE_DOC:Gospel_of_Truth", "pattern": "Gospel of Truth"},
    {"label": "NODE_DOC:Martyrdom_of_Polycarp", "pattern": "Martyrdom of Polycarp"},
    {"label": "NODE_DOC:Justin_Martyr", "pattern": "Justin Martyr"},
    {"label": "NODE_DOC:Excerpts_of_Theodotus", "pattern": "Excerpts of Theodotus"},
    {"label": "NODE_DOC:Heracleon", "pattern": "Heracleon"},
    {"label": "NODE_DOC:Ascension_of_Isaiah", "pattern": "Ascension of Isaiah"},
    {"label": "NODE_DOC:Interpretation_of_Knowledge", "pattern": "Interpretation of Knowledge"},
    {"label": "NODE_DOC:Testimony_of_Truth", "pattern": "Testimony of Truth"},
    {"label": "NODE_DOC:Acts_of_Peter", "pattern": "Acts of Peter"},
    {"label": "NODE_DOC:Acts_of_John", "pattern": "Acts of John"},
    {"label": "NODE_DOC:Acts_of_Paul", "pattern": "Acts of Paul"},
    {"label": "NODE_DOC:Acts_of_Andrew", "pattern": "Acts of Andrew"},
    {"label": "NODE_DOC:Acts_of_Peter_and_the_Twelve", "pattern": "Acts of Peter and the Twelve"},
    {"label": "NODE_DOC:Book_of_Thomas_the_Contender", "pattern": "Book of Thomas the Contender"},
    {"label": "NODE_DOC:Paraphrase_of_Shem", "pattern": "Paraphrase of Shem"},
    {"label": "NODE_DOC:Fifth_and_Sixth_Books_of_Esra", "pattern": "Fifth and Sixth Books of Esra"},
    {"label": "NODE_DOC:Authoritative_Teaching", "pattern": "Authoritative Teaching"},
    {"label": "NODE_DOC:Coptic_Apocalypse_of_Paul", "pattern": "Coptic Apocalypse of Paul"},
    {"label": "NODE_DOC:Prayer_of_the_Apostle_Paul", "pattern": "Prayer of the Apostle Paul"},
    {"label": "NODE_DOC:Discourse_on_the_Eighth_and_Ninth", "pattern": "Discourse on the Eighth and Ninth"},
    {"label": "NODE_DOC:Melchizedek", "pattern": "Melchizedek"},
    {"label": "NODE_DOC:Preaching_of_Paul", "pattern": "Preaching of Paul"},
    {"label": "NODE_DOC:Epistle_to_the_Laodiceans", "pattern": "Epistle to the Laodiceans"},
    {"label": "NODE_DOC:Questions_of_Mary", "pattern": "Questions of Mary"},
    {"label": "NODE_DOC:Allogenes_the_Stranger", "pattern": "Allogenes, the Stranger"},
    {"label": "NODE_DOC:Hypsiphrone", "pattern": "Hypsiphrone"},
    {"label": "NODE_DOC:Valentinian_Exposition", "pattern": "Valentinian Exposition"},
    {"label": "NODE_DOC:Act_of_Peter", "pattern": "Act of Peter"},
    {"label": "NODE_DOC:Concept_of_Our_Great_Power", "pattern": "Concept of Our Great Power"},
    {"label": "NODE_DOC:Acts_of_Pilate", "pattern": "Acts of Pilate"},
    {"label": "NODE_DOC:Anti_Marcionite_Prologues", "pattern": "Anti-Marcionite Prologues"},
    {"label": "NODE_DOC:Dialogue_Between_John_and_Jesus", "pattern": "Dialogue Between John and Jesus"},
    {"label": "NODE_DOC:Tatians_Address_to_the_Greeks", "pattern": "Tatian's Address to the Greeks"},
    {"label": "NODE_DOC:Claudius_Apollinaris", "pattern": "Claudius Apollinaris"},
    {"label": "NODE_DOC:Apelles", "pattern": "Apelles"},
    {"label": "NODE_DOC:Julius_Cassianus", "pattern": "Julius Cassianus"},
    {"label": "NODE_DOC:Octavius_of_Minucius_Felix", "pattern": "Octavius of Minucius Felix"},
    {"label": "NODE_DOC:Acts_of_Carpus", "pattern": "Acts of Carpus"},
    {"label": "NODE_DOC:Melito_of_Sardis", "pattern": "Melito of Sardis"},
    {"label": "NODE_DOC:Hegesippus", "pattern": "Hegesippus"},
    {"label": "NODE_DOC:Dionysius_of_Corinth", "pattern": "Dionysius of Corinth"},
    {"label": "NODE_DOC:Lucian_of_Samosata", "pattern": "Lucian of Samosata"},
    {"label": "NODE_DOC:Marcus_Aurelius", "pattern": "Marcus Aurelius"},
    {"label": "NODE_DOC:Diatessaron", "pattern": "Diatessaron"},
    {"label": "NODE_DOC:Dura_Europos_Gospel_Harmony", "pattern": "Dura-Europos Gospel Harmony"},
    {"label": "NODE_DOC:Muratorian_Canon", "pattern": "Muratorian Canon"},
    {"label": "NODE_DOC:Treatise_on_the_Resurrection", "pattern": "Treatise on the Resurrection"},
    {"label": "NODE_DOC:Letter_of_Peter_to_Philip", "pattern": "Letter of Peter to Philip"},
    {"label": "NODE_DOC:Thought_of_Norea", "pattern": "Thought of Norea"},
    {"label": "NODE_DOC:Athenagoras_of_Athens", "pattern": "Athenagoras of Athens"},
    {"label": "NODE_DOC:Irenaeus_of_Lyons", "pattern": "Irenaeus of Lyons"},
    {"label": "NODE_DOC:Rhodon", "pattern": "Rhodon"},
    {"label": "NODE_DOC:Theophilus_of_Caesarea", "pattern": "Theophilus of Caesarea"},
    {"label": "NODE_DOC:Galen", "pattern": "Galen"},
    {"label": "NODE_DOC:Celsus", "pattern": "Celsus"},
    {"label": "NODE_DOC:Letter_from_Vienna_and_Lyons", "pattern": "Letter from Vienna and Lyons"},
    {"label": "NODE_DOC:Passion_of_the_Scillitan_Martyrs", "pattern": "Passion of the Scillitan Martyrs"},
    {"label": "NODE_DOC:Theophilus_of_Antioch", "pattern": "Theophilus of Antioch"},
    {"label": "NODE_DOC:Acts_of_Apollonius", "pattern": "Acts of Apollonius"},
    {"label": "NODE_DOC:Bardesanes", "pattern": "Bardesanes"},
    {"label": "NODE_DOC:Kerygmata_Petrou", "pattern": "Kerygmata Petrou"},
    {"label": "NODE_DOC:Hippolytus_of_Rome", "pattern": "Hippolytus of Rome"},
    {"label": "NODE_DOC:Sentences_of_Sextus", "pattern": "Sentences of Sextus"},
    {"label": "NODE_DOC:1st_Apocalypse_of_James", "pattern": "1st Apocalypse of James"},
    {"label": "NODE_DOC:Gospel_of_Philip", "pattern": "Gospel of Philip"},
    {"label": "NODE_DOC:Clement_of_Alexandria", "pattern": "Clement of Alexandria"},
    {"label": "NODE_DOC:Maximus_of_Jerusalem", "pattern": "Maximus of Jerusalem"},
    {"label": "NODE_DOC:Polycrates_of_Ephesus", "pattern": "Polycrates of Ephesus"},
    {"label": "NODE_DOC:Talmud", "pattern": "Talmud"},
    {"label": "NODE_DOC:Victor_I", "pattern": "Victor I"},
    {"label": "NODE_DOC:Pantaenus", "pattern": "Pantaenus"},
    {"label": "NODE_DOC:Second_Discourse_of_Great_Seth", "pattern": "Second Discourse of Great Seth"},
    {"label": "NODE_DOC:Anonymous_Anti_Montanist", "pattern": "Anonymous Anti-Montanist"},
    {"label": "NODE_DOC:Inscription_of_Abercius", "pattern": "Inscription of Abercius"},
    {"label": "NODE_DOC:Tertullian", "pattern": "Tertullian"},
    {"label": "NODE_DOC:Serapion_of_Antioch", "pattern": "Serapion of Antioch"},
    {"label": "NODE_DOC:Apollonius", "pattern": "Apollonius"},
    {"label": "NODE_DOC:Caius", "pattern": "Caius"},
    {"label": "NODE_DOC:Philostratus", "pattern": "Philostratus"},
    {"label": "NODE_DOC:Acts_of_Thomas", "pattern": "Acts of Thomas"},
    {"label": "NODE_DOC:Ammonius_of_Alexandria", "pattern": "Ammonius of Alexandria"},
    {"label": "NODE_DOC:Zostrianos", "pattern": "Zostrianos"},
    {"label": "NODE_DOC:Three_Steles_of_Seth", "pattern": "Three Steles of Seth"},
    {"label": "NODE_DOC:Exegesis_on_the_Soul", "pattern": "Exegesis on the Soul"},
    {"label": "NODE_DOC:Didascalia", "pattern": "Didascalia"},
    {"label": "NODE_DOC:Books_of_Jeu", "pattern": "Books of Jeu"},
    {"label": "NODE_DOC:Pistis_Sophia", "pattern": "Pistis Sophia"},
    {"label": "NODE_DOC:Tripartite_Tractate", "pattern": "Tripartite Tractate"},
    {"label": "NODE_DOC:Hypostasis_of_the_Archons", "pattern": "Hypostasis of the Archons"},
    {"label": "NODE_DOC:Prayer_of_Thanksgiving", "pattern": "Prayer of Thanksgiving"},
    {"label": "NODE_DOC:Coptic_Apocalypse_of_Peter", "pattern": "Coptic Apocalypse of Peter"},
    {"label": "NODE_DOC:Apostolic_Church_Order", "pattern": "Apostolic Church Order"},
    {"label": "NODE_DOC:Holy_Book_of_the_Great_Invisible_Spirit", "pattern": "Holy Book of the Great Invisible Spirit"},
    {"label": "NODE_DOC:Monarchian_Prologues", "pattern": "Monarchian Prologues"},
    {"label": "NODE_DOC:Acts_of_Perpetua_and_Felicitas", "pattern": "Acts of Perpetua and Felicitas"},
    {"label": "NODE_DOC:Origen", "pattern": "Origen"},
    {"label": "NODE_DOC:Lucian_of_Antioch", "pattern": "Lucian of Antioch"},
    {"label": "NODE_DOC:Callistus", "pattern": "Callistus"},
    {"label": "NODE_DOC:Dionysius_of_Alexandria", "pattern": "Dionysius of Alexandria"},
    {"label": "NODE_DOC:Firmilian_of_Caesarea", "pattern": "Firmilian of Caesarea"},
    {"label": "NODE_DOC:Commodian", "pattern": "Commodian"},
    {"label": "NODE_DOC:Cyprian", "pattern": "Cyprian"},
    {"label": "NODE_DOC:Gospel_of_Mani", "pattern": "Gospel of Mani"},
    {"label": "NODE_DOC:Teachings_of_Silvanus", "pattern": "Teachings of Silvanus"},
    {"label": "NODE_DOC:Excerpt_from_the_Perfect_Discourse", "pattern": "Excerpt from the Perfect Discourse"},
    {"label": "NODE_DOC:Coptic_Apocalypse_of_Elijah", "pattern": "Coptic Apocalypse of Elijah"},
    {"label": "NODE_DOC:Apocalypse_of_Paul", "pattern": "Apocalypse of Paul"},
    {"label": "NODE_DOC:Pope_Cornelius", "pattern": "Pope Cornelius"},
    {"label": "NODE_DOC:Novatian", "pattern": "Novatian"},
    {"label": "NODE_DOC:Pope_Stephen", "pattern": "Pope Stephen"},
    {"label": "NODE_DOC:Dionysius_of_Rome", "pattern": "Dionysius of Rome"},
    {"label": "NODE_DOC:Theognostus", "pattern": "Theognostus"},
    {"label": "NODE_DOC:Gregory_Thaumaturgus", "pattern": "Gregory Thaumaturgus"},
    {"label": "NODE_DOC:Pope_Felix", "pattern": "Pope Felix"},
    {"label": "NODE_DOC:Victorinus_of_Pettau", "pattern": "Victorinus of Pettau"},
    {"label": "NODE_DOC:Methodius", "pattern": "Methodius"},
    {"label": "NODE_DOC:Marsanes", "pattern": "Marsanes"},
    {"label": "NODE_DOC:On_the_Origin_of_the_World", "pattern": "On the Origin of the World"},
    {"label": "NODE_DOC:De_Recta_in_Deum_Fide", "pattern": "De Recta in Deum Fide"},
    {"label": "NODE_DOC:Hesychius", "pattern": "Hesychius"},
    {"label": "NODE_DOC:Pierius", "pattern": "Pierius"},
    {"label": "NODE_DOC:Pamphilus_of_Caesarea", "pattern": "Pamphilus of Caesarea"},
    {"label": "NODE_DOC:Arnobius_of_Sicca", "pattern": "Arnobius of Sicca"},
    {"label": "NODE_DOC:Peter_of_Alexandria", "pattern": "Peter of Alexandria"},
    {"label": "NODE_DOC:Pseudo_Clementine_Homilies", "pattern": "Pseudo-Clementine Homilies"},
    {"label": "NODE_DOC:Eusebius_of_Caesarea", "pattern": "Eusebius of Caesarea"},
    {"label": "NODE_DOC:Manichean_Acts_of_Leucius_Charinus", "pattern": "Manichean Acts of Leucius Charinus"},
    {"label": "NODE_DOC:Letters_of_Paul_and_Seneca", "pattern": "Letters of Paul and Seneca"},
    {"label": "NODE_DOC:Apocalypse_of_Thomas", "pattern": "Apocalypse of Thomas"},
    {"label": "NODE_DOC:Freer_Logion", "pattern": "Freer Logion"},
    {"label": "NODE_DOC:Gospel_of_Gamaliel", "pattern": "Gospel of Gamaliel"},
    {"label": "NODE_DOC:Lactantius", "pattern": "Lactantius"},
    {"label": "NODE_DOC:Reticius_of_Autun", "pattern": "Reticius of Autun"},
    {"label": "NODE_DOC:Pseudo_Clementine_Recognitions", "pattern": "Pseudo-Clementine Recognitions"}
]
```

    - Script de sugestão para nós e relações

```python
# O script sabe que raspou a URL de Inácio
documento_fonte_atual = "NODE_DOC:Epistolas_Inacio" 

texto_raspado = "I, Ignatius, warn you against the false teachings found in the Gospel of Judas."
doc = nlp(texto_raspado)

arestas = []

for ent in doc.ents:
    # Desempacotando o label (ex: "NODE_DOC:Evangelho_Judas")
    tipo_no, id_alvo = ent.label_.split(":") 
    
    # Se o alvo for outro documento, a relação é "CITA"
    if tipo_no == "NODE_DOC":
        arestas.append({
            "source": documento_fonte_atual,
            "target": f"NODE_DOC:{id_alvo}",
            "relation": "CITA"
        })
        
    # Se o alvo for pessoa/evento, a relação é "MENCIONA"
    elif tipo_no in ["NODE_PESSOA", "NODE_EVENTO"]:
        arestas.append({
            "source": documento_fonte_atual,
            "target": f"{tipo_no}:{id_alvo}",
            "relation": "MENCIONA"
        })

print(arestas)
```

    - Resultado esperado:

```python
[
  {
    "source": "NODE_DOC:Epistolas_Inacio",
    "target": "NODE_DOC:Evangelho_Judas",
    "relation": "CITA"
  }
]
```
    - OBS: Categorizr os documentos em apócrifos, canônicos, etc.