===== ITEM devtest-0372 =====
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
فاش واحد المجموعة صغيره ديال الكائنات الحية كتنفصَل على النوع الأصلي ديالها منين جات (مثلا ايلا انتقلو عبر الجبال أولا شي واد اولا مشاو لشي جزيرة فين ميمكنش يرجعو)، فغالباً غادي يلقاو راسهوم فواحد البيئة مَختالفا على لّي كانو فيها من قبل.

SOURCE:
Küçük bir canlı grubu (küçük bir popülasyon), geldikleri popülasyondan ayrıldığında (örneğin bir sıradağın ya da nehrin ardına giderlerse ya da geri dönmelerinin kolay olmayacağı yeni bir adaya giderlerse) genellikle kendilerini önceki çevrelerinden farklı bir çevrede bulacaklardır.

CANDIDATE A:
وْمْلِّي تّْفَرّْقْ جُمْهُورْ صْغِيرْ دْ الْحَيَوَانْ مْنْ جُمْهُورْهُمْ (مِثْلْ إِلَا تّْعَبّْرُو وَرْدْ الْعَاصِفَة وَلَا النَّهْرْ، وْلَا إِلَا تّْعَبّْرُو لْجَزِيرَة جْدِيدَة فِيهَا مَا كَيْكُونْشْ صْحِيحْ يْرْجْعُو لِيهَا) غَيْلْقَاوْ كُلّْهُمْ فْ

CANDIDATE B:
عندما تغادر مجموعة صغيرة من الكائنات الحية (مجموعة صغيرة من السكان) من السكان من حيث أتت (على سبيل المثال، إذا اتبعوا موجة جليدية أو نهر أو ذهبوا إلى جزيرة جديدة حيث ليس من السهل العودة) غالبًا ما يجدون أنفسهم في بيئة مختلفة عن بيئتهم السابقة.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0472 =====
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
سافروا وهوما راجعين لباريس في عربة داير بهم حشد كبير من الناس اللين كيغوتو ويهتفو ضد الملك والملكة.

SOURCE:
Kral ve Kraliçe'ye karşı bağıran ve tehditler savuran bir grup insanla çevrili olarak bir arabayla Paris'e geri döndüler.

CANDIDATE A:
محاطين بمجموعة من الناس يصرخون ويحددون الملك والملكة، عادوا إلى باريس في عربة.

CANDIDATE B:
وْرَجْعُو لْبَارِيسْ فْالْمَرْكَبَة، مْحَاطِينْ بْجُمْهُورْ دْ النَّاسْ اللِّي كَيْهْتَمُو وْكَيْتّْهَدّْدُو لْلْمَلِكْ وْالْمَلِكَة.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0432 =====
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
مقاس 35 ملم هو في الحقيقة 36 مم عرض و 24 ملم ارتفاع.

SOURCE:
35 mm formatın aslında 36 mm eninde ve 24 mm boyunda olması biraz kafa karıştırıcı.

CANDIDATE A:
فالصيغة 35 مليمتر، فالصيغة 36 مليمتر وعرضه 24 مليمتر، فالصيغة غير واضحة.

CANDIDATE B:
حقيقة أن شكل 35 ملم هو في الواقع 36 ملم بعرض و 24 ملم ارتفاع هو مشوش شوية.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0092 =====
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
هاذ النظرية كتقول أن اغلبية المادة المظلمة كتكون على شكل هالة كدُّور على المجرة .وكتْكَوَّن من بزاف ديال الجسيمات الصغيرة.

SOURCE:
Bu kuram, bir galaksinin çevresinde bulunan karanlık maddenin büyük bir kısmının galaksinin etrafında ışık halkasına benzer biçimde bulunduğunu ve çok sayıda ufak boyutta parçacıktan meydana geldiğini belirtiyor.

CANDIDATE A:
تشير هذه النظرية إلى أن معظم المادة المظلمة التي تحيط بالمجرة تشبه حلقة من الضوء وتتكون من عدد كبير من الجسيمات الصغيرة.

CANDIDATE B:
هادا النظرية كايضمن بلي كتير من المادة المظلمة اللي كاين حول مجرة ماشي على شكل حلقة ضوئية حول المجرة، و كتتكون من كتير من الجسيمات الصغيرة.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0408 =====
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
ف 15 غشت 1940، دخلو الحلفاء لجنوب فرنسا، الغزو تسمى "عملية دراغون".

SOURCE:
15 Ağustos 1940 tarihinde Müttefikler güney Fransa'yı işgal etti, işgal için "Dragoon Operasyonu" ismi kullanıldı.

CANDIDATE A:
في 15 أغسطس 1940، غزو الحلفاء جنوب فرنسا، واستخدموا الاسم "عملية التنين" لغزو.

CANDIDATE B:
في 15 أغسطس 1940، غزو المتحالفون فرنسا الجنوبية، واستخدمت الاسم "العملية دراغون" للغزو.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0972 =====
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
الأسماء كلها، بالإضافة لكلمة Sie بالنسبة لك، كتبدأ دايماً بحرف كبير، حتى في النص ديال الجملة.

SOURCE:
Siz anlamına gelen Sie ile birlikte tüm isimler her zaman, cümle ortasında dahi, büyük harfle başlar.

CANDIDATE A:
كُلْ أسماء مع Sie، وْهُوَ كَيْعْنِي نْتَ، دِيمَا بْحَرْفْ كْبِيرْ، حْتَّى فْوَسْطْ الجّْمَاعَة.

CANDIDATE B:
وْكِتْعْنِي إِنّْكْ، كُلّْ اسْمْ كَيْبْدَى بْالْحَرْفْ الْكْبِيرْ، حْتَّى فْوَسْطْ الجّْمَاعَة.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0599 =====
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
التجربة نتاع هيرشي وشيز كانت من بين لقتراحات أن لادي إن مادة جينية.

SOURCE:
The Hershey and Chase deneyi, DNA'nın genetik bir madde olduğuna dair önde gelen önerilerinden biriydi.

CANDIDATE A:
التجربة ديال هيرشي و تشايس كانت واحدة من التوصيات الرائدة لكون الحمض النووي مادة جينية.

CANDIDATE B:
كانت تجربة هيرشي تشايس واحدة من الإشارات الرائدة بأن الحمض النووي هو مواد جينية.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0567 =====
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
واضح بشكل كاف أن العالم تبدل بزاف بسبب التقدم العلمي والتقنية للبشرية، وولات المشاكل أكبر بسبب زيادة السكان ونمط الحياة المترف للإنسان.

SOURCE:
İnsanoğlunun bilimsel ve teknolojik ilerlemeleri nedeniyle dünyanın çok değiştiği, sorunların aşırı nüfus ve insanlığın savurgan yaşam tarzı nedeniyle sorunların daha da büyük hale geldiği yeterince açıktır.

CANDIDATE A:
وْكَيْبَيّْنْ بْلِّي الدّْنْيَا تّْغَيّْرَاتْ بْزَّافْ بْسْبَابْ التّْقَدّْمَاتْ دْيَالْ النَّاسْ فْالْمْعْرِفَة وْالتَّقْدِيمْ دْيَالْ التَّكْبِيرْ وْالْحَيَاةْ الْمْفْسُودَة دْيَالْ النَّاسْ.

CANDIDATE B:
وْكَيْبَانْ بْالصَّحْ بْلِّي الْعَالَمْ كَيْتّْحَوّْلْ بْزَّافْ بْسْبَابْ التَّقْوِيَّة وْالتَّقْوِيَّة دْيَالْ النَّاسْ، وْالْمْشَاكِلْ كَيْزِيدُو بْزَّافْ بْسْبَابْ التَّعَدُّو وْالطّْرِيقْ دْيَالْ الْحَيَاةْ اللِّي كَيْفْرَحْ النَّاسْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0510 =====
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
تقنية السقالات تقدر تكون فيغتيوال أو حضورية، وبطريقة أخرى تيكون الأستاذ أولا ليباج اللي ف ميكروسوفت أوفيس بحال شي سقالة.

SOURCE:
Yönlendirme desteği, hem sanal hem gerçek olabilir, başka bir deyişle bir öğretmen yönlendiricidir ama çok Microsoft Office'teki küçük ataş adam da öyledir.

CANDIDATE A:
الدعم ديال التوجيه يمكن أن يكون على حد سواء مجازي وواقعي، و بالمعنى التوجيه ديال المعلم، و لكن الشاب الصغير في مايكروسوفت أوفيس كان كذلك.

CANDIDATE B:
الدعم لالتوجيه يمكن أن يكون على حد سواء افتراضي و حقيقي، وبعبارة أخرى توجيه المعلم، ولكن كذلك هو الشاب الصغير في مايكروسوفت أوفيس.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0888 =====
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
التيارات هي التدفق اللي تيرجع من الموجات وتيدخل لبلاية (الشاطئ)، غالبا فالشعاب المرجانية أو بحال هكاك.

SOURCE:
Rip akıntıları sıklıkla bir resife veya benzer şekilde sahile kırılan dalgalardan geri dönen akışıdır.

CANDIDATE A:
التدفقات الرابية هي التدفقات اللي عادة ما تعود من الشاطئ أو الموجات اللي تكسرت على الشاطئ.

CANDIDATE B:
التيارات التيارية هي غالبًا التيارات التي تعود إلى الشاطئ من الشعاب المرجانية أو الموجات المكسورة على نحو مماثل.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0119 =====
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
كتتميز أعماله بجودة وتفاصيل مميزة لدرجة خلاته أحد "الأسماء المعروفة" القليلة للغاية من بين هواة جمع الطوابع. بعض الناس تخصصوا في جمع أعماله فقط.

SOURCE:
Eserleri öylesine saygın kalite ve detaya sahiptir ki, filatelistler arasında çok az sayıdaki "ünlü" kişiden biridir. Bazı kişilerin tek uzmanlık alanı onun eserlerini toplamaktır.

CANDIDATE A:
كانت أعماله من نوعية ومفصلات محترمة لدرجة أنه واحد من الشخصيات القليلة "المشهورة" بين الفيلاتيل.

CANDIDATE B:
وبالرغم من الجودة و التفاصيل البارزة للكتاب، إلا أنه واحد من القليل من الأشخاص "البارزين" بين الفيلاليين.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0435 =====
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
قاعدة الثلث اللي كتستخدم بشكل غالط بزاف وكيستهزءو بها ديما هي واحد لمبدأتوجيهي تيخلق ديناميكية وتيحافظ على النظام فالتصويرة.

SOURCE:
Gereğinden fazla kullanılan ve çoğunlukla tiye alınan üçler kuralı, bir fotoğrafta ölçüyü korurken dinamizm yaratan basit bir kuraldır.

CANDIDATE A:
قاعدة الثلث المستخدمة بشكل مفرط وغالبًا ما يتم استخدامها بشكل مفرط هي قاعدة بسيطة تخلق ديناميكية مع الحفاظ على الحجم في الصورة.

CANDIDATE B:
القاعدة ديال التلاثة المفروضة، وغالبا ما تُسْتْعْمَلْ، هي القاعدة البسيطة اللِّي كَتْخْلَقْ الديناميزِمْ مْلِّي كَتْحْفَظْ الْعَدَدْ فْالصُّورْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0518 =====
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
الخصائص المميزة دلانترنت جابت أبعاد زايدة بخصوص النهج دالاستخدامات والإشباع.

SOURCE:
İnternetin belirgin özellikleri, kullanım ve memnuniyet yaklaşımı açısından ek boyutlar kazandırır.

CANDIDATE A:
الخصائص النابعة لإنترنت كايضيفو أبعاد إضافية من حيث النهج ديال الاستخدام والرضا.

CANDIDATE B:
الخصائص المميزة لإنترنت يضيفان بعدة إضافية من حيث الاستخدام ومقاربة الرضا.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0821 =====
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
فشي بلايص كتكفي غير دقيقة باش يغلي لما، وشي بلايص أخرين خاصها بزاف نتاع دقايق.

SOURCE:
Bazı bölgelerde suyu bir dakika kaynatmak yeterlidir, diğer bölgelerde ise suyun kaynaması için birkaç dakika daha gerekir.

CANDIDATE A:
فْبْحَالْ بْعْضْ الْمُوضْعَاتْ، كَتْكُونْ الْمُدَّة دْيَالْ الْمَا كَتْغَيّْنْ، وْفْبْحَالْ بْعْضْ الْمُوضْعَاتْ، كَتْكُونْ الْمُدَّة دْيَالْ الْمَا كَتْغَيّْنْ.

CANDIDATE B:
فْبَعْضْ الْمُوضْعَاتْ، كَيْطْلَبْ دِيقَة وَحْدَة بَاشْ يْطْبَخْ الْمَا، وْفْبَعْضْ الْمُوضْعَاتْ، كَيْطْلَبْ بْزَّافْ دِيقَاتْ بَاشْ يْطْبَخْ الْمَا.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0768 =====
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
أبيا هي عاصمة ساموا. وهاذ المدينة كاينة في جزيرة أوبولو وعدد السكان ديال أقل بشوية من 40 ألف نسمة.

SOURCE:
Apia, Samoa'nın başkentidir. Şehir Upolu adasındadır ve 40.000'in biraz altında bir nüfusa sahiptir.

CANDIDATE A:
أبيا هي العاصمة لساموا. المدينة تقع على جزيرة أوبولو ولديها عدد من السكان أقل من 40 ألف نسمة.

CANDIDATE B:
أبيا هي العاصمة ديال ساموا، والمدينة كاينة على جزيرة أوبولو، واللي بيحي عدد من السكان أقل شوية من 40 ألف نسمة.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0887 =====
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
خاس المتحولين جنسيا ميتوقعوش أن السكانير اللي كيتدار قبل العملية ميقيسش الخصوصية والكرامة ديالهم.

SOURCE:
Ameliyat öncesi trans bireyler, mahremiyetleri ve itibarları bozulmadan tarayıcılardan geçmeyi ümit etmemelidir.

CANDIDATE A:
اللِّي كَيْتّْجَرّْدُو مْنْ قْبَلْ الْخْدْمَة، مَا خَاصّْهُمْشْ يْتّْمَنُّو بْلِّي غَيْمْشِيوْ فْالْمَسْحَاتْ بْلَا كَيْتّْعَدّْبُو عْلِيهُمْ وْمَا كَيْتّْعَدّْبُوشْ عْلِيهُمْ.

CANDIDATE B:
لا ينبغي على الأفراد المتحولين قبل العملية التشغيلية أن يتوقعوا أن يمروا من خلال الماسحات دون أن يتعرضوا لخطر في خصوصيتهم وسمعتهم.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0614 =====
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
للأسف، باش تدرس الإنسيابيه ديال الطريق، راه صعيبا حيتاش التصرفات ديال الشوافريا ميمكنش نتنبؤو بيهم ميا فالما.

SOURCE:
Maalesef, trafik akışı üzerinde çalışmak zordur çünkü sürücü davranışı yüzde yüz doğrulukla tahmin edilemeyebilir.

CANDIDATE A:
للأسف، من الصعب العمل على تدفق حركة المرور لأن سلوك السائق لا يمكن التنبؤ بهاد الدقة بنسبة 100٪.

CANDIDATE B:
وْعْلَى الْحَقِيقَة، كَيْكُونْ صْعِيبْ يْتّْعَمّْلْ عْلَى التّْجَرّْدْ دْيَالْ السّْفِيرْ عْلَاحْقَّاشْ مَا كَيْقْدَرْشْ يْتّْعْرَفْ بْالْحَقِيقَة دْيَالْ السّْفِيرْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0896 =====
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
فاش سافرت للخارج فاللول، كانو الناس كيصبرو معايا و كيتفهّموني، عارفين بلي المسافر لي جاي من بلاد اخرى خاصو يتأقلم.

SOURCE:
İlk başta yurtdışına gittiğinizde, insanlar muhtemelen sabırlı ve anlayışlı olurlar, yeni bir ülkedeki yolcuların uyum sağlaması gerektiğini bilirler.

CANDIDATE A:
وْمْلِّي كَتْمْشِي لْبْلَادْ أُخْرَى، كَيْكُونُو النَّاسْ صَابْرِينْ وْمْفْهُومِينْ، وْكَيْعَرْفُو بْلِّي النَّاسْ اللِّي كَيْمْشِيوْ لْبْلَادْ أُخْرَى خَاصّْهُمْ يْتّْعَدّْمُو.

CANDIDATE B:
وْمْلِّي كَتْمْشِي لْلْبْلَادْ اللّْوّْلَة، غَيْكُونُو النَّاسْ صَابْرِينْ وْمْفْهُومِينْ، وْكَيْعَرْفُو بْلِّي النَّاسْ اللِّي مْشَاوْ فْالدّْنْيَا الجّْدِيدَة خَاصّْهُمْ يْتّْعَدّْمُو.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0970 =====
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
المطبخ المايوركي، بحال دوك اللي فمنطقة البحر الأبيض المتوسط، كيركز على الخبز، والخضر واللحم (خصوصا لحلوف)، وكيستعمل زيت الزيتون.

SOURCE:
Mallorca mutfağı, Akdeniz'deki benzer bölgelerde olduğu gibi ekmek, sebze ve ete (özellikle domuz etine) dayalıdır ve bütün yemeklerde zeytinyağı kullanır.

CANDIDATE A:
المطبخ ديال مالوركا بيعتمد على الخبز والخضروات واللحوم (خاصة لحوم الخنزير) زيادة في المناطق المماثلة في البحر الأبيض المتوسط.

CANDIDATE B:
تستند المطبخ في Mallorca على الخبز والخضروات واللحوم (وخاصة لحم الخنزير) ، كما هو الحال في المناطق المماثلة في البحر الأبيض المتوسط، و تستخدم زيت الزيتون في جميع الأطباق.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0407 =====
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
كانت كتحكمها "فيشي" الفرنسية. هادو فرنسيين اللي دارو السلام مع ألمانيا ف 1940 و خدمو مع المستعمرين عوض ما يضاربو معاهم.

SOURCE:
Vichy Fransızları tarafından yönetiliyordu. Bunlar, 1940'ta Almanlarla barışan ve onlarla savaşmak yerine işgalcilerle çalışan Fransızlardı.

CANDIDATE A:
كانت فيشي تحت حكم الفرنسيين، والذين عقدوا السلام مع الألمان في عام 1940 وعملوا مع الغزاة بدلاً من القتال معهم.

CANDIDATE B:
كان تحت قيادة فيتشي من قبل الفرنسيين، اللذين عقدوا الصالحة مع الألمان في عام 1940، واللي عملوا مع الاحتلال بدل ما حاربوهم.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0537 =====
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
مقدار السلام ديال داخل الانسان كيرتبط بشكل عكسي بكمية التوتر في الجسد والروح ديالو.

SOURCE:
Bir kişinin sahip olduğu iç huzur, bedenindeki ve ruhundaki gerginliğin miktarıyla ters bir şekilde ilişkilidir.

CANDIDATE A:
وْالْهْنَا دْيَالْ الْإِنْسَانْ كَيْتّْعَلّْقْ بْالْوْجْهْ دْيَالُه وْالْعْقُولْ دْيَالُه.

CANDIDATE B:
يرتبط السلم الداخلي للفرد بالعكس مع كمية التوتر في جسمه وروحه.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0264 =====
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
وقع حاكم ولاية كاليفورنيا أرنولد شوارزنيجر على مشروع قانون يحظر بيع أو تأجير ألعاب الفيديو العنيفة للقصر.

SOURCE:
Kaliforniya Valisi Arnold Schwarzenegger şiddet içeren video oyunlarının küçük yaştakilere satılmasını veya kiralanmasını yasaklayan bir yasa tasarısını imzaladı.

CANDIDATE A:
وقع حاكم كاليفورنيا أرنولد شوارزنيجر مشروع قانون يحظر بيع أو تأجير ألعاب الفيديو العنيفة للأطفال.

CANDIDATE B:
حاكم كاليفورنيا أرنولد شوارزنيجر وافق على مشروع قانون يمنع البيع أو الإيجار للاطفال ديال الألعاب الفيديو العنيفة.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0864 =====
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
تربية الغزلان ضرورية للعيش عند الشعب السامي، والثقافة نتاع البيع والشرا ديالهم مهمة لبزاف دالحرفات أخرين.

SOURCE:
Ren geyiği yetiştiriciliği Sami halkı için önemli bir geçim kaynağıdır ve ticareti çevreleyen kültür diğer mesleklerdeki birçok kişi için de önemlidir.

CANDIDATE A:
كَتْكُونْ الزّْرْعَة مْزْيَانَة لْشَعْبْ سَامِي، وْالْكُلْ مْزْيَانَة دْيَالْ التّْجْرِيدْ مْزْيَانَة لْكْتِيرْ النَّاسْ فْالْمْصْنَعْ دْيَالْهُمْ.

CANDIDATE B:
زراعة الغزال رين هي مصدر مهم لعيش الشعب السامي، والثقافة المحيطة بالتجارة مهمة أيضًا للكثير من المهن الأخرى.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0996 =====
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
كاتحدد حتى مسارات المشي لمسافات طويلة وركوب الدراجات المشهور.

SOURCE:
Ayrıca popüler doğa yürüyüşü ve bisiklet parkurları için de rotaları belirliyorlar.

CANDIDATE A:
وْكَيْعْطِيوْ طَرِيقَاتْ لْلْمْشِيّاتْ وْالْبِيسْكِلَاتْ اللِّي كَيْتّْسَافْرُو فِيهُمْ.

CANDIDATE B:
كتحدد أيضًا طرق للمشيات الطبيعية الشعبية وطرق الدراجات.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0577 =====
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
تقريباً كاع البِّيسيّات المستعملة ليوم كتعتامد غِير على اللعْب بالمعلومات لّي مكتوبة بالنظام ديال جوج أرقام.

SOURCE:
Günümüzde kullanımda olan neredeyse tüm bilgisayarlar, ikili değer şeklinde kodlanmış bilgilerin suistimaline dayanır.

CANDIDATE A:
تقريباً كافة الكمبيوترات اللِّي كَيْتّْعْمَلُو دْيَالْنَا كَيْتّْعْمَلُو بْالْمَعْرُوفْ اللِّي كَيْتّْعْمَلْ بْالْقِيمَة دْيَالْهُمْ.

CANDIDATE B:
تقريباً كل الكمبيوترات المستخدمة اليوم تعتمد على سوء الاستخدام للمعلومات المشفرة باعتبارها قيم ثنائية.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

