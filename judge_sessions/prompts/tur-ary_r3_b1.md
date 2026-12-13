===== ITEM devtest-0121 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
كان كيخدم أيضاً في نقش الأوراق النقدية لبزاف ديال الدول، ومن الأمثلة الحديثة على الخدمة دياله صور رئيس الوزراء على واجهة الأوراق النقدية الكندية الجديدة من فئة 5 دولارات و100 دولار.

SOURCE:
Ek olarak, Kanada'nın yeni 5 ve 100 dolarlık banknotlarının ön yüzünde bulunan Başbakanlık portreleri de dahil olmak üzere, birçok ülke için banknot gravürleri üzerine çalıştı.

CANDIDATE A:
وعلاوة على ذلك، عمل على رسم النقود النقدية للعديد من البلدان، بما في ذلك صور لرئيس الوزراء على الجبهة الأمامية للنقود النقدية الجديدة لـ 5 و 100 دولار في كندا.

CANDIDATE B:
وْكَانْ عَمّْرْ فْالْكْتَابْ دْيَالْ الْبْنْيَامْ اللِّي كَيْكُونْ فْوَجْهْ النُّقُوشْ الجّْدِيدَة دْيَالْ الْكَنْدَا دْيَالْ الْخَمْسْ وْالْعْشْرِينْ دْيَالْ الدَّالْ، وْبْحَالْ هَادْ الْكْتَابْ دْيَالْ الْبْنْيَامْ اللِّي كَيْكُونْ فْوَجْهْ النُّقُوشْ دْيَالْ كَنْدَا.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0327 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
مقدرش ياكل الدوا الي خاصه باش ميبقاش حاس بالوجع لحقاش ممنوع في الألعاب.

SOURCE:
Yarışmalarda yasaklı olduklarından acısını dindirmesi için ihtiyacı olan ilaçları alamadı.

CANDIDATE A:
عْلَاحْقَّاشْ تّْحَرّْمُو عْلِيهُمْ مْنْ السّْبَاقْ، مَا قَدْرْتْشْ تْلْقَى الدّْعَاوِي اللِّي كَتْحْتَاجْ لِيهَا بَاشْ تْخَفّْفْ الْأَلْمْ دْيَالْهَا.

CANDIDATE B:
حِيتْ كَانُو مَحْرُومِينْ عْلَى السّْبَابْ، مَا تّْسْتَاهْلْشْ الْعْدَاوَاتْ اللِّي كَيْخْدَمْهُمْ بَاشْ يْخَفّْفُو الْأَلْمْ دْيَالُه.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0514 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
حنا فاهمين بلّي الخيريّة هي البلاصة الآمنة بالنسبة لهاد الدراري.

SOURCE:
Koruyucu Aile Sistemi'ni bu çocuklar için bir güvenlik bölgesi olduğunu görüyoruz.

CANDIDATE A:
كَنْشُوفُو الْمُؤْمِنْ دْيَالْ الْعَائِلَة دْ الْحْمَايْنْ فْهَادْ الْأَوْلَادْ.

CANDIDATE B:
وْكَنْشُوفُو الْمْدِينَة دْيَالْ الْعَائِلَة كَتْكُونْ دْيَالْ الْأَمْنْ دْيَالْ هَادْ الْوْلَادْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0974 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
يمكن نقولو أنه كيسهل لقراية، واخا أن الكتابة معقدة إلى حد ما بسبب الحاجة للمعرفة واش الفعل أو الصفة كيستخدمو فشكل مثبت.

SOURCE:
Bir fiilin veya sıfatın isim formunda kullanılıp kullanılmadığını bulma ihtiyacı sebebiyle yazma biraz daha karmaşıklaşsa da muhtemelen okumayı da daha kolay hale getirir.

CANDIDATE A:
وْالْكْتَابْ كَيْكُونْ مْعْقُولْ بْزَّافْ عْلَاحْقَّاشْ كَيْحْتَرْمْ إِلَا كَيْتّْعْمَلْ وَلَا كَيْتّْعْمَلْ فْالْإِسْمْ، وْمُمْكِنْ كَيْسَهّْلْ قْرَاءْهُمْ.

CANDIDATE B:
الكتابة أكثر تعقيدًا شوية لأنها تحتاج إلى معرفة ما إذا كان الفاعل أو العرف يستخدم في شكل اسم، ولكن من المحتمل أنه يجعل القراءة أسهل.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0524 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
.بل كيطرح فكرة أنه هاد القدرات في تحليل السلوك البشري تقدر تكون مشتركة مع بعض الحيوانات، بحال الكلاب الأليفة

SOURCE:
Hatta, insan davranışını yorumlamadaki bu tür yeteneklere evcil köpekler gibi hayvanların da sahip olabileceğini iddia ediyor.

CANDIDATE A:
حِيتْ كَيْݣُولْ بْلِّي الْحْيَوَانَاتْ، كِمَا كَيْݣُولُو الْكْلَابْ، كَيْقَدّْمُو هَادْ الْقْدْرَة فْالتَّفْسِيرْ دْيَالْ النَّاسْ.

CANDIDATE B:
في الواقع، يزعم إنه من الممكن أن الحيوانات، زيادة الكلاب المنزلية، ليها القدرة على تفسير السلوك البشري.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0662 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
كينتج على هاد السلوك فبزاف دالمرات خلافات مابين القادة وبقية الفريق.

SOURCE:
Bu davranış genellikle lider ve ekibin geri kalanı arasında anlaşmazlıklara sebep olur.

CANDIDATE A:
غالبًا ما يسبب هذا السلوك صراعات بين القائد وبين بقية الفريق.

CANDIDATE B:
وْهَادْ الْخْدْمَة كَتْبَعّْدْ عْلَى النّْقَاشْ بِينْ الرَّئِيسْ وْبِينْ النَّاسْ دْيَالْ الْفْرِيقْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0880 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
عادةً ما كتغطي الدورة التدريبية كاع القضايا اللي تناقشت هنا بتفصيل أكبر بزاف، وعادةً ما كيكون هاذشي من خلال الخبرة العملية.

SOURCE:
Bir kursta normalde burada tartışılan tüm konular, çoğunlukla pratik deneyimle ve çok daha ayrıntılı olarak anlatılır.

CANDIDATE A:
كُلّْ المواضيع اللِّي كَيْتّْدَارْكُو عَادْيًا هْنَا فْالدَّرْجَة كَتّْعْطَى عَادْيًا بْالتَّفْصِيلْ وْبْالْمَعْرُوفَة العمَالِيَّة.

CANDIDATE B:
وْالْأُمُورْ كُلّْهَا كَتّْدَارْ فْالْكُورْسْ، وْكَتّْكَتّْبُو بْالتَّجْرِبَة دْيَالْ النَّاسْ، وْكَتّْكَتّْبُو بْالتَّفْصِيلْ كْتَرْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0975 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
تيكون النطق نسبيا ساهل فالإيطالية لاحقاش الكلمات كتنطق كيفما كتكتب تماما.

SOURCE:
İtalyanca diğer dillere nazaran daha kolaydır çünkü İtalyanca'da çoğu kelime aynen yazıldığı gibi telaffuz edilir.

CANDIDATE A:
اللغة الإيطالية أسهل من اللغات التانية، عْلَاحْقَّاشْ كْتَابْ الْإِيطَالِي كْتُوبْ كْتَابْهْ كْتَابْهْ كْتَابْهْ كْتَابْهْ كْتَابْهُمْ كْتَابْهُمْ كْتَابْهُمْ كْتَابْهُمْ كْتَابْهُمْ كْتَابْهُمْ كْتَابْهُمْ كْتَابْهُمْ كْتَابْهُمْ كْتَابْهُمْ كْتَابْهُمْ.

CANDIDATE B:
اللغة الإيطالية أسهل من اللغات الأخرى لأن في اللغة الإيطالية معظم الكلمات يتم تلفظها بالضبط كما كتبوها.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0105 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
القيادة الإستراتيجية الأمريكية ديال مكتب وزارة الدفاع الأمريكية كتقوم بتعقب الأنقاض.

SOURCE:
ABD Savunma Bakanlığının Birleşik Devletler Stratejik Komutanlığının enkazın izini sürüyor.

CANDIDATE A:
القيادة الاستراتيجية الأمريكية لوزارة الدفاع الأمريكية بتعقب الحطام.

CANDIDATE B:
القيادة الاستراتيجية الأمريكية ديال وزارة الدفاع د الأمريكا كايطلعو على الخراب.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0905 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
لوخرين كيتضمنو جزيرة ليفينستون و ديسيبشن اللي فيها واحد الكالديرا نتاع واحد لبركان مازال نشيط واللي كتعطي واحد المنظر طبيعي غزال.

SOURCE:
Diğerleri arasında Livingston Adası ve hala aktif olan bir volkanın su basmış kalderasının muhteşem bir doğal limana sebep olduğu Deception bulunmaktadır.

CANDIDATE A:
ومن بينها جزيرة ليفينغستون، و كالدرة المغرقة ديال البركان اللي مازالت نشطة، والتي سبب بيها ميناء طبيعي رائع.

CANDIDATE B:
ومن بين غيرها جزيرة ليفينغستون و خدعة، حيث كالدرة المغرقة من بركان لا يزال نشط خلق ميناء طبيعي رائع.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0228 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
خدا ديل بوترو ميزة مبكرة ف المجموعة الثانية، لكن هادشي تطلب أيضاً كسر التعادل بعد الوصول إلى 6-6.

SOURCE:
Del Potro, ikinci sette erken avantajı vardı ancak bu da 6-6'ya gelindikten sonra bir beraberlik molasını gerektirdi.

CANDIDATE A:
ديل بوترو كان بقدرة مبكرة في السباق التاني، و لكن هذا كان يحتاج إلى فترة تساوي بعد ما وصلنا إلى 6-6.

CANDIDATE B:
كان ديل بوترو يمضي مبكرًا في المجموعة الثانية، لكن كان يتطلب ذلك تساوي عندما وصلت إلى 6-6.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0916 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
غالبا غادي يكونو شي زيادات باش تسجل فهاد البروغرامات التعليميه.

SOURCE:
Genellikle bu eğitim programlarına kayıt için bir öğrenim harcı alınır.

CANDIDATE A:
عاديًا، كَتْكُونْ كَتّْكْسَبْ التَّعْلِيمْ عْلَى التَّسْلِيمْ دْيَالْهُمْ.

CANDIDATE B:
عادة ما يتم تحصيل الرسوم الدراسية للتسجيل في هذه البرامج التعليمية.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0615 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
لحسن الحظ، كيميلو السائقون أنهما يتصرفو في نطاق معقول الاتساق؛ بهاذ، تتمتع حركة المرور باتساق معقول، ويمكن التعبير عليها رياضيّاً بشكل تقريبي.

SOURCE:
Neyse ki, sürücüler makul surette istikrarlı bir aralıkta davranma eğilimi gösterir; böylelikle, trafik akışları kabul edilebilir bir tutarlılığa sahip olma eğilimi gösterir ve kabaca matematiksel olarak betimlenebilir.

CANDIDATE A:
لحسن الحظ، يميل السائقون إلى التصرف في نطاق مستقيم نسبياً، وبالتالي فإن تدفقات حركة المرور تميل إلى أن تكون متسقة مقبولة ويمكن وصفها تقريباً رياضياً.

CANDIDATE B:
وْالْحَقّْ هُوَ بْلِّي السَّافِرِينْ كَيْدِيرُو فْمُقْدَرَة مْقْيَدَة، وْهَكَّا كَيْدِيرُو التَّحَرُّكْ دْيَالْ السّْفَرْ كَيْكُونْ مْتَابْعْ وْكَيْتّْعْرَفْ بْالْحَدِيثْ الْقْبِيرْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0636 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
الفيلسوف أرسطو كان شايف أن كل حاجة كتتكون من مزيج من عنصر أو أكثر من أربعة عناصر. وهي التراب والماء والهواء والنار.

SOURCE:
Bir filozof olan Aristoteles, her şeyin dört elementten bir veya daha fazlasının karışımından oluştuğunu teorileştirdi. Bunlar toprak, su, hava ve ateşti.

CANDIDATE A:
أرسطو، الفيلسوف، كَانْ كَيْتّْعْلَمْ بْلِّي كُلّْ حَاجَة كَتْكُونْ مْخْلُوطَة مْنْ أَرْبْعْ عْيُونْ: الْأَرْضْ، وْالْمَا، وْالْهَوَاء، وْالنَّارْ.

CANDIDATE B:
قال أرسطو، الفيلسوف، إن كل شي يتكون من خليط من عنصر واحد أو أكثر من الأربعة: الأرض والمياه والهواء والنار.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0569 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
فالليل طبعو ما بين 150 (ميا و خمسين) حتّا ل 200 (ميتين) نسخة و لّي معروفه دابا بسميت "متسعة دونلاب".

SOURCE:
Şimdi "Dunlap broadsides" olarak bilinen bildirilerden bir gecede 150 ila 200 kopya hazırlandı.

CANDIDATE A:
المعروف الآن باسم "Dunlap broadsides"، تم إنتاج 150 إلى 200 نسخة في ليلة واحدة.

CANDIDATE B:
اللِّي كَيْتّْعْرَفْ دَابَا بْالْإِعْلَامْ دْيَالْ "دُنْلَابْ بُرْدْسِيدْ" كَانْ دْيَالْهُمْ دْيَالُه دْيَالُو دْيَالُه دْيَالُه دْيَالُه دْيَالُه دْيَالُه دْيَالُه دْيَالُه دْيَالُه دْيَالُه دْيَالُه، دْيَالُه دْيَالُه دْيَالُه دْيَالُه دْيَالُه دْيَالُه

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0430 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
فعلى سبيل المثال، تنسيق تصوير الصور الساكنة الأكثر شيوعاً في العالم هو 35 ميليمتراً، وهو حجم الفيلم المسيطر في نهاية عصر الفيلم التناظري.

SOURCE:
Mesela, dünyadaki en yaygın hareketsiz görüntü fotoğrafçılığı biçimi, analog film çağının bitiminde baskın film boyutu olan 35 mm'dir.

CANDIDATE A:
على سبيل المثال، الشكل الأكثر شيوعًا للفوتوغرافيا الثابتة في العالم هو 35 مم، وهو حجم الفيلم المهيمن في نهاية عصر الأفلام التناظرية.

CANDIDATE B:
على سبيل المثال، الشكل الأكثر شيوعًا في التصوير الصناعي غير المتحرك في العالم هو 35 مليمتر، والذي كان الحجم الرئيسي للفيلم في نهاية عصر الفيلم التناظري.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0802 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
خاص أي واحد تيسوق الطوموبيل دياله في خطوط العرض العالية أو فوق الممرات في الجبل يفكر في أنه ممكن يطيح الثلج أو الجليد أو درجات الحرارة تحت الصفر.

SOURCE:
Yüksek enlemlerde veya dağ geçitlerinde araç kullanacak olan herhangi bir kimse kar, buz veya donma ihtimalini göz önünde bulundurmalıdır.

CANDIDATE A:
أي واحد من يرغب في القيادة على خطوط العرض العالية أو الممرات الجبلية، فكر في إمكانية الثلوج، الجليد، أو الجليد.

CANDIDATE B:
وْكُلّْ وَاحْدْ اللِّي كَيْمْشِي فْالْعَرْضْ الْعَالِيَّة، وْلَا فْالْجِهَادْ دْيَالْ الجّْبَالْ، خَاصُّه يْتّْفَكّْرْ فْالْبْرَدْ وْالْجَلْدْ وْالْإِحْتِرَامْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0586 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
التهاب الدماغ هو مرض ممكن يقيس الجهاز العصبي الأوسط اللي كيتكون من الدماغ والنخاع الشوكي والعصب البصري.

SOURCE:
MS; beyin, omurilik ve optik sinirden oluşan merkezi sinir sistemini etkileyen bir hastalıktır.

CANDIDATE A:
السَّلْمَة دْيَالْ السَّلْمَة دْيَالْ السَّلْمَة دْيَالْ السَّلْمَة دْيَالْ السَّلْمَة دْيَالْ الدّْنُوبْ، وْالْمُصْلَمَة دْيَالْ السَّلْمَة دْيَالْ السَّلْمَة دْيَالْ السَّلْمَة دْيَالْ السَّلْمَة دْيَالْ السَّلْمَة دْيَالْ السَّلْمَة دْيَالْ السَّلْمَة دْيَالْ السَّلْمَة دْيَالْ السَّلْ

CANDIDATE B:
المرض هو المرض الذي يؤثر على الجهاز العصبي المركزي الذي يتكون من الدماغ والحبل الشوكي والأعصاب البصرية.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0560 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
هادي ولاّت ممارسة معروفة لكن الحديد عاون الروايض/العجلات ديال الخشب باش يرشاو.

SOURCE:
Bu yaygın bir uygulama haline geldi, ancak demir vagonların ahşap tekerleklerinde daha fazla aşınmaya neden oldu.

CANDIDATE A:
وْكَانْ هَادْ الْأَمْرْ مْزْيَانْ، وَلَكِنْ هَادْ الْأَمْرْ دْيَالُه دْيَالُه كَيْدِّي لْلْإِبْرَاءْ دْ الْحَدِيدْ دْيَالْ الْمَرْكَبَاتْ دْ الْحَدِيدْ.

CANDIDATE B:
أصبح هذا ممارسة شائعة، ولكنه أدى إلى زيادة التآكل على العجلات الخشبية للعربات الحديدية.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0862 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
كيحتوي التعريف على اختلافات جغرافية، حيث يقد يكون الحد العمري أقصر فشي بلايص بحال أمريكا الشمالية كتر من في أوروبا.

SOURCE:
Yaş sınırı, Kuzey Amerika gibi bölgelerde Avrupa'dakinden daha kısa olabileceği için antika tanımı coğrafyaya göre değişmektedir.

CANDIDATE A:
ف المناطق مثل أمريكا الشمالية، يمكن أن يكون الحد من العمر أقصر من الأوروبا، وذلك عشان تعريف الأثرية يختلف حسب الجغرافيا.

CANDIDATE B:
يختلف تعريف الآثار القديمة حسب الجغرافيا، لأن الحدود العمرية قد تكون أقصر في مناطق مثل أمريكا الشمالية من في أوروبا.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0748 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
بداو سبليونيين لاستعمار ديالهم اللي دوز تلاتة دلقرون.

SOURCE:
İspanyollar üç asır süren kolonileşme dönemini başlattı.

CANDIDATE A:
الإسبانيين بَدّْلُو الزمن دْيَالْ الْعْمُورْ الْمُعْتَمْرَة اللِّي دَامْ تْلَاتْ القْدَمْ.

CANDIDATE B:
بدأ الاسبان ففترة مستعمرة استمرت ثلاث قرون.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0795 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
خاصك تعرف أنه واخا توقف الموسيقى فالمسرح الرئيسي تقدر شي مواد نتاع لاحتفال تبقى كتلعب الموسيقى حتال شي وقت معطل بالليل.

SOURCE:
Ana sahnelerde müzik bitmiş olsa bile festivalin gece geç saatlere kadar müzik çalmaya devam edecek olan kısımları olabileceğini unutmayın.

CANDIDATE A:
وْكُونْ الْمُوسِيقَة فْالْمُوضْعَاتْ الْكْبِيرَة مَا كَتْمْشِي فْالْمُوسِيقَة، تْكُونْ الْمُوسِيقَة دْيَالْ الْمُوسِيقَة دْيَالْ الْمُوسِيقَة دْيَالْ الْمُوسِيقَة دْيَالْ الْمُوسِيقَة دْيَالْ الْمُوسِيقَة دْيَالْ الْمُوسِيقَة حْتَّى فْاللِّيلْ.

CANDIDATE B:
خَاصّْكْ تْفَكّْرْ بْلِّي حْتَّى إِلَا كَانْ الْمُوسِيقَة مْكْمُولَة فْالْمْدَايْنْ الرّْأَسِيَّة، رَاهْ غَيْكُونُو بْزَّافْ دْ الْمُوسِيقَة دْيَالْ الْعِيدْ اللِّي كَيْدِيرْهَا حْتَّى فْالْعَشِيَّة دْيَالْ اللِّيلْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0786 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
تيخرجو القروش ولكن قليل فين تيهاجمو البشر. أغلب القروش تيخافو من البشر وتيعومو بعيد.

SOURCE:
Köpekbalıkları bulunur, ama insanlara oldukça seyrek saldırırlar. Köpekbalıklarının çoğu insanlardan korkar ve yüzerek kaçarlar.

CANDIDATE A:
كاين أسماك القرش، و لكن نادرا ما يهاجمون البشر، و معظمهم يخافون من البشر و يفرون يسبحون.

CANDIDATE B:
كَيْكُونُو دْيَالْ السّْمَاعَانْ، وَلَكِنْ مَا كَيْتّْعَدّْدُوشْ عْلَى النَّاسْ، وْكْتَارْ دْيَالْ السّْمَاعَانْ كَيْخَافُو مْنْ النَّاسْ وْكَيْتّْسَافْرُو.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0502 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
غالبا أفراد ثقافة فرعية تيميزو راسهم باستخدام متميز ورمزي للأسلوب اللي ممكن يكون فالباس والتصرفات و اللهجة.

SOURCE:
Bir alt kültürün mensupları, o kültürün bir parçası olduklarını çoğu zaman moda, tavır ve argoyu içeren farklı ve sembolik bir tarz kullanarak ifade eder.

CANDIDATE A:
وْالنَّاسْ دْ الْعْضَايْدْ دْ الْعْضَايْدْ كَيْبَيّْنُو بْلِّي هُمَ وْحْدِينْ مْنْ الْعْضَايْدْ دْ الْعْضَايْدْ دْ الْعْضَايْدْ دْ الْعْضَايْدْ دْ الْعْضَايْدْ، وْبْزَّافْ كَيْعْطِيوْ الطّْرِيقْ وْالْمَنْظَرْ وْالْمَنْظَرْ.

CANDIDATE B:
غالبًا ما يعبر أعضاء ثقافة فرعية عن أنهم جزء من تلك الثقافة باستخدام أسلوب مختلف ومثل يشمل الأزياء والموقف والأناقة.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0769 =====
You are a careful bilingual translation reviewer.
Source language: Turkish. Target language: Moroccan Arabic (Darija), written in Arabic script.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in Moroccan Arabic (Darija), written in Arabic script. Ignore which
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
أبيا تأسست في خمسينيات القرن التاسع عشر وكانت هي العاصمة الرسمية ديال ساموا من عام 1959.

SOURCE:
Apia 1850'lerde kurulmuştur ve 1959'dan beri Samoa'nın resmi başkentidir.

CANDIDATE A:
تأسست أبيا في عام 1850 و كانت العاصمة الرسمية لساموا من عام 1959.

CANDIDATE B:
تأسست أبيا في الخمسينيات من القرن الماضي وكانت العاصمة الرسمية لساموا منذ عام 1959.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

