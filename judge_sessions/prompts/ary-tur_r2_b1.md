===== ITEM devtest-0121 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
كان كيخدم أيضاً في نقش الأوراق النقدية لبزاف ديال الدول، ومن الأمثلة الحديثة على الخدمة دياله صور رئيس الوزراء على واجهة الأوراق النقدية الكندية الجديدة من فئة 5 دولارات و100 دولار.

CANDIDATE A:
Ayrıca birçok ülkenin banknot çiziminde de çalışmıştır ve hizmetinin modern örneklerinden biri de Başbakan'ın 5 dolar ve 100 dolarlık Kanada'nın yeni banknotlarının ön yüzüdür.

CANDIDATE B:
Ayrıca birçok ülke için banknot kazıcı olarak görev yaptı ve hizmetinin son bir örneği, Kanada'nın yeni 5 dolar ve 100 dolarlık banknotlarının ön tarafındaki Başbakan'ın fotoğraflarıdır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0327 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
مقدرش ياكل الدوا الي خاصه باش ميبقاش حاس بالوجع لحقاش ممنوع في الألعاب.

CANDIDATE A:
Yasaklı bir spor etkinliği yüzünden ağrı hissetmemesi için kendi ilaçlarını alamadı.

CANDIDATE B:
Oyunlarda yasaklanmıştır . Bu yüzden kendi ilaçlarını almayı başaramıyor .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0514 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
حنا فاهمين بلّي الخيريّة هي البلاصة الآمنة بالنسبة لهاد الدراري.

CANDIDATE A:
Bu hastane için hayırseverlik en güvenli yer olduğunu biliyoruz.

CANDIDATE B:
Bu mağazanın güvenli yerinin hayır kuruluşları olduğuna inanıyoruz .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0974 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
يمكن نقولو أنه كيسهل لقراية، واخا أن الكتابة معقدة إلى حد ما بسبب الحاجة للمعرفة واش الفعل أو الصفة كيستخدمو فشكل مثبت.

CANDIDATE A:
Okuyabilmesi kolay olduğu söylenebilir , ama yazmak biraz karmaşık olabilir , çünkü bir fiilenin ya da bir özelliğin nasıl kullanılacağını bilmek zorundadır .

CANDIDATE B:
Okuyabilmenin kolay olduğu söylenebilir, ancak bir fiil ya da bir özelliğin sabit bir şekilde kullanılıp kullanılmayacağını bilmemek için yazmak biraz karmaşık.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0524 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
.بل كيطرح فكرة أنه هاد القدرات في تحليل السلوك البشري تقدر تكون مشتركة مع بعض الحيوانات، بحال الكلاب الأليفة

CANDIDATE A:
Bu , insan davranışlarını analiz etme yeteneğinin evcil köpekler gibi bazı hayvanlarla paylaşılabileceğini gösteriyor .

CANDIDATE B:
İnsan davranışlarını analiz etme yeteneklerinin evcil köpekler gibi bazı hayvanlarla ortaklaşa olabileceği fikrini ortaya koyuyor .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0662 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
كينتج على هاد السلوك فبزاف دالمرات خلافات مابين القادة وبقية الفريق.

CANDIDATE A:
Bu davranış liderler ve takımın geri kalanı arasında çok sayıda çatışmaya yol açtı.

CANDIDATE B:
Bu davranış liderler ve diğer takımlar arasında birçok anlaşmazlığa yol açtı .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0880 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
عادةً ما كتغطي الدورة التدريبية كاع القضايا اللي تناقشت هنا بتفصيل أكبر بزاف، وعادةً ما كيكون هاذشي من خلال الخبرة العملية.

CANDIDATE A:
Burada ele alınan konular genellikle daha büyük ayrıntılarla kapsamaktadır ve bu genellikle pratik deneyimle gerçekleşir.

CANDIDATE B:
Eğitim kursu genellikle burada tartışılan konuları daha ayrıntılı şekilde kapsar, genellikle pratik deneyim yoluyla.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0975 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
تيكون النطق نسبيا ساهل فالإيطالية لاحقاش الكلمات كتنطق كيفما كتكتب تماما.

CANDIDATE A:
İtalyanca oldukça kolay telaffuz edilir ve kelimeler tam olarak yazıldığı gibi telaffuz edilir .

CANDIDATE B:
İtaliyaca telaffuzu nispeten kolaydır, bu yüzden kelimeler yazıldığı gibi telaffuz edilir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0105 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
القيادة الإستراتيجية الأمريكية ديال مكتب وزارة الدفاع الأمريكية كتقوم بتعقب الأنقاض.

CANDIDATE A:
ABD Savunma Bakanlığı'nın Amerikan Stratejik Komutanlık Ofisi, kalıntıları takip ediyor.

CANDIDATE B:
ABD Savunma Bakanlığı Bürosunun ABD Stratejik Komutanlığı harabeleri takip ediyor .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0905 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
لوخرين كيتضمنو جزيرة ليفينستون و ديسيبشن اللي فيها واحد الكالديرا نتاع واحد لبركان مازال نشيط واللي كتعطي واحد المنظر طبيعي غزال.

CANDIDATE A:
Diğerleri ise Levinston Adası ve Deception adasıdır. Bu adada aktif olan bir kaldeira ve bir volkan var. Bu da kargaşalı bir manzarayı verir.

CANDIDATE B:
Diğerleri de Livingston Adası ve bir aktif caldera ve güzel bir manzara veren aktif bir volkanı içermektedir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0228 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
خدا ديل بوترو ميزة مبكرة ف المجموعة الثانية، لكن هادشي تطلب أيضاً كسر التعادل بعد الوصول إلى 6-6.

CANDIDATE A:
Del Potro ikinci grupta erken bir avantaj kazandı , ancak bu da 6-6'a ulaştıktan sonra eşitliğin kırılmasını gerektirdi .

CANDIDATE B:
Del Potro ikinci grupta erken bir önderlik yaptı, ancak bu da 6-6'a ulaştıktan sonra bir eşleşme gerektirdi.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0916 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
غالبا غادي يكونو شي زيادات باش تسجل فهاد البروغرامات التعليميه.

CANDIDATE A:
Bu eğitim programlarında kayıt için büyük ihtimalle bir artış olacak .

CANDIDATE B:
Muhtemelen bu eğitim programlarına katılımcıların sayısı artacak.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0615 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
لحسن الحظ، كيميلو السائقون أنهما يتصرفو في نطاق معقول الاتساق؛ بهاذ، تتمتع حركة المرور باتساق معقول، ويمكن التعبير عليها رياضيّاً بشكل تقريبي.

CANDIDATE A:
Neyse ki, sürücüler mantıklı bir şekilde tutarlı davranmaya eğilimlidir; bu nedenle, trafik mantıklı bir şekilde tutarlıdır ve yaklaşık olarak matematiksel olarak ifade edilebilir.

CANDIDATE B:
Neyse ki, sürücüler mantıklı bir tutarlılık aralığında hareket ederler; bu, trafikin mantıklı bir tutarlılığa sahip olmasıdır ve yaklaşık olarak sporsal olarak ifade edilebilir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0636 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
الفيلسوف أرسطو كان شايف أن كل حاجة كتتكون من مزيج من عنصر أو أكثر من أربعة عناصر. وهي التراب والماء والهواء والنار.

CANDIDATE A:
Filozof Aristotle her şeyin toprağın, suyun , havanın ve ateşin dört veya daha fazla elementinin bir karışımından oluştuğunu biliyordu.

CANDIDATE B:
Filosof Aristoteles, her şeyin dört ya da daha fazla unsurdan oluştuğunu gördü: yer, su, hava ve ateş.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0569 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
فالليل طبعو ما بين 150 (ميا و خمسين) حتّا ل 200 (ميتين) نسخة و لّي معروفه دابا بسميت "متسعة دونلاب".

CANDIDATE A:
Şimdi "Dokuz Donlaps" olarak bilinen kitabın 150 (yüz elli) ila 200 (iki yüz) kopyasını bastı.

CANDIDATE B:
Geceleri 150 (yüze elli) ila 200 (yüze yirmi) adet basılıyordu ve şimdi "Download Nine" olarak bilinmektedir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0430 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
فعلى سبيل المثال، تنسيق تصوير الصور الساكنة الأكثر شيوعاً في العالم هو 35 ميليمتراً، وهو حجم الفيلم المسيطر في نهاية عصر الفيلم التناظري.

CANDIDATE A:
Örneğin, dünyanın en yaygın sessiz fotoğraf çekim biçimi 35 mm'dir, bu da analog film çağının sonlarında kontrol edilen bir film büyüklüğüdür.

CANDIDATE B:
Örneğin, dünyanın en yaygın fotoğraf biçimi 35 mm, analog film çağının sonunda baskın film boyutudur.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0802 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
خاص أي واحد تيسوق الطوموبيل دياله في خطوط العرض العالية أو فوق الممرات في الجبل يفكر في أنه ممكن يطيح الثلج أو الجليد أو درجات الحرارة تحت الصفر.

CANDIDATE A:
Arabasını yüksek kenarlık çizgilerinde veya dağ geçitlerinde kullanan biri kar, buz veya sıfırın altındaki sıcaklıkların düşebileceğini düşünmelidir.

CANDIDATE B:
Arabasını yüksek boyutlarda veya dağ geçitlerinde kullanan herkes kar, buz veya sıfır altında sıcaklık düşmesini düşünmelidir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0586 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
التهاب الدماغ هو مرض ممكن يقيس الجهاز العصبي الأوسط اللي كيتكون من الدماغ والنخاع الشوكي والعصب البصري.

CANDIDATE A:
Brahiterapi, beyin, omurgan ve optik sinirden oluşan merkezi sinir sistemini etkileyebilecek bir hastalıktır.

CANDIDATE B:
Beyin iltihabı , beyin , spinal cord ve optik sinirden oluşan orta sinir sistemini etkileyebilecek bir hastalıktır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0560 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
هادي ولاّت ممارسة معروفة لكن الحديد عاون الروايض/العجلات ديال الخشب باش يرشاو.

CANDIDATE A:
Bu bilinen bir uygulama değil , ancak demirler ahşap tekerleklerin kırılmasına yardımcı olur .

CANDIDATE B:
Bu bilinen bir uygulama değil, ama demir ahşap tekerleklerin parçalanmasına yardımcı olur.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0862 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
كيحتوي التعريف على اختلافات جغرافية، حيث يقد يكون الحد العمري أقصر فشي بلايص بحال أمريكا الشمالية كتر من في أوروبا.

CANDIDATE A:
Tanımcılık coğrafi olarak farklıdır, çünkü Kuzey Amerika gibi yerlerde yaş sınırı Avrupa'dan daha kısıtlı olabilir.

CANDIDATE B:
Bu tanım coğrafi farklılıklara sahiptir, çünkü yaş sınırı Kuzey Amerika gibi yerlerde Avrupa'dan daha kısa olabilir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0748 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
بداو سبليونيين لاستعمار ديالهم اللي دوز تلاتة دلقرون.

CANDIDATE A:
İspanyollar üç dolarlık bir sömürgeye başladılar .

CANDIDATE B:
İki İspanyol üç on yıllık sömürgelerini başlattı.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0795 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
خاصك تعرف أنه واخا توقف الموسيقى فالمسرح الرئيسي تقدر شي مواد نتاع لاحتفال تبقى كتلعب الموسيقى حتال شي وقت معطل بالليل.

CANDIDATE A:
Bilmelisiniz ki, müzik ana tiyatroda durursa, parti malzemelerinin bir kısmını gece geç saatlere kadar çalabilirsiniz.

CANDIDATE B:
Bilmelisiniz ki konser konserleri sona erinceye kadar müzik çalmaya devam edebilirsiniz .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0786 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
تيخرجو القروش ولكن قليل فين تيهاجمو البشر. أغلب القروش تيخافو من البشر وتيعومو بعيد.

CANDIDATE A:
Köpekbalıkları dışarı çıkıyor ama az sayıda insan tarafından saldırılıyor. Köpekbalıkların çoğu insanlardan korkuyor ve çok uzakta.

CANDIDATE B:
Köpekbalıkları dışarı çıkıyor ama az sayıda insan saldırıyor . Köpekbalıkların çoğu insan korkusuyla uzaklarda yaşıyor .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0502 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
غالبا أفراد ثقافة فرعية تيميزو راسهم باستخدام متميز ورمزي للأسلوب اللي ممكن يكون فالباس والتصرفات و اللهجة.

CANDIDATE A:
Bir alt kültürün bireyleri genellikle başlarını bas, davranış ve konuşma tarzında olabilecek bir karakter ve simge kullanılarak ayırt ediyorlar.

CANDIDATE B:
Bir alt kültürün bireyleri genellikle ton, hareket ve diyalekte olabilecek bir stilin ayırt edici ve sembolik kullanımı ile kendilerini ayırt ederler.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0769 =====
You are a careful bilingual translation reviewer.
Source language: Moroccan Arabic (Darija), written in Arabic script. Target language: Turkish.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Turkish. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.

SOURCE:
أبيا تأسست في خمسينيات القرن التاسع عشر وكانت هي العاصمة الرسمية ديال ساموا من عام 1959.

CANDIDATE A:
Apia, 19. yüzyılın 1850'lerinde kuruldu ve 1959'dan beri Samoa'nın resmi başkenti oldu.

CANDIDATE B:
Apia 1850'lerde kuruldu ve 1959'dan beri Samoa'nın resmi başkentidir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

