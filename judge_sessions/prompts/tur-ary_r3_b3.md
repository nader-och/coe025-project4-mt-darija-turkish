===== ITEM devtest-0824 =====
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
الآفات تقدر تفسد الطعام وتسبب التهيج أو فأسوء الحالات تقدر تسبب أمراض الحساسية أو تنشر السم أو تنقل العدوى.

SOURCE:
Haşereler besinleri bozabilir, iritasyona sebep olabilir veya daha kötü bir vakada alerjik reaksiyonlara, zehir yaymaya sebep olabilir ya da enfeksiyon bulaştırabilir.

CANDIDATE A:
وْالْحْشَايْرْ كَيْقْدَرُو يْفَسّْدُو الْمَاكْلَة، وْكَيْتّْعَرّْضُو، وْفْالْحَادِي، كَيْتّْعَرّْضُو عْلَى الْأَرْضْ، وْكَيْتّْفَرّْقُو السّْمّْ، وْكَيْعَرّْضُو الْعْدَابْ.

CANDIDATE B:
يمكن لالحشرات تدمير الغذاء، تسبب الغضب، أو أسوأ، تسبب ردود الفعل الحساسية، وتنتشر السم، أو تتعدي.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0385 =====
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
واخا بزاف دلماكلات نتاع الرومانيين ممكن تكون مألوفة عندنا، كاين عندهم شي حوايج فشكل وماشي عادية فلعيد، بحال لحلالف دلغابة والطاوس ولغلال وواحد نوع دلفيران تيتسما زغبية.

SOURCE:
Onların yediklerinin birçoğuna aşina olduğumuz halde, Romalılar, yaban domuzu, tavus kuşu, salyangoz ve fındık faresi adı verilen bir tür kemirgen gibi garip ya da alışılmadık ziyafet öğelerinden paylarını almıştır.

CANDIDATE A:
وْحِيتْ كَنْعَرْفُو بْزَّافْ دْيَالْ الْمَاكْلَة دْيَالْهُمْ، رُومَا كَانُو كَيْدِيرُو الْعْيَادَاتْ دْيَالْهُمْ، كِمَا كَيْدِيرُو الْخْنَازِيرْ، وْالْعْجَلْ، وْالْعْجَلْ، وْالْفْرُوشْ.

CANDIDATE B:
وَاخَّا كَنْعَرْفُو بْزَّافْ مْنْ دَاكْشِّي اللِّي كَيْأْكُلُوهْ، كَانْ الرُّومَانِيِّينْ كَيْتّْعْطِيوْ مْنّْهُمْ مَاكْلَة غْرِيبَة وْمَا عَادِيشْ كَيْتّْعْطِيوْ، بْحَالْ الْخْنْزِيرَة، وْالْمَرْقَة، وْالْحَرْقَة.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0763 =====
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
واخا أن بزاف ديال حيوانات الحديقه مولّفا تشوف البشر. إلا أن الحياة البريه كتبقى بريه، مخصناش نوكلوهم أولا نصدعوهم.

SOURCE:
Parktaki hayvanların çoğu insan görmeye alışkın olsa da yaban hayatı yine de yabanidir ve hayvanlar beslenmemeli veya rahatsız edilmemelidir.

CANDIDATE A:
على الرغم من أن معظم الحيوانات في الحديقة مألوفة للبشر، إلا أن الحيوانات البرية ما تزال وحشة ولا يجوز إطعام الحيوانات أو إزعاجها.

CANDIDATE B:
وَاخَّا كْتَرْ دْيَالْ الْحَيَوَانَاتْ فْالْحَيَوَانْ كَيْتّْعَادْرُو النَّاسْ يْشُوفُوهُمْ، رَاهْ الْحَيَوَانَاتْ دْيَالْ الْحَيَوَانْ كَيْكُونُو دْيَالْ الْحَيَوَانَاتْ، وْمَا خَاصّْشْ يْتّْعَرّْضْ عْلِيهُمْ وْمَا خَاصّْشْ يْتّْعَرّْضُو عْلِيهُمْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0525 =====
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
الأبحاث ديال القرن العشرين بيّنات بلّي كاين جوج ديال المجموعات مَن الاختلاف الجيني: وحْده مخزونه ووحده باينا.

SOURCE:
Yirminci yüzyılda gerçekleştirilen araştırmalar, iki farklı genetik varyasyon havuzu olduğunu göstermiştir: gizli ve dışa vurulan

CANDIDATE A:
البحوث اللي جرت في القرن الحادي والعشرين دتلي شي نوعين مختلفين من الاختلافات الجينية: السرية و الضربة الخارجية.

CANDIDATE B:
أظهرت الأبحاث في القرن العشرين أن هناك مجموعتين متميزين من الاختلافات الوراثية: المخفية والمعروضة.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0653 =====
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
غاتكون لماريا زايدة فجيهة لقريبة لاحقاش لكراست تيكون رقيق. كان ساهل أن الافا تطلع.

SOURCE:
Kabuk daha ince olduğundan yan tarafta daha çok maria olabilir. Lav için yer yüzüne çıkmak daha kolaydı.

CANDIDATE A:
حِيتْ الْحُوضْ دْيَالْهُمْ كَيْكُونْ دْيَالْهُمْ مْزْيَانْ، وْكَيْكُونْ مْزْيَانْ كَيْكُونْ مْزْيَانْ فْالْجَنْبْ، وْكَيْكُونْ أَسْهَلْ لِيهُمْ يْطِيحُو عْلَى الْأَرْضْ.

CANDIDATE B:
عْلَاحْقَّاشْ الْغِيرَة هِيَ أَقْلَى، فِيهْ قَدْ يْكُونْ بْزَّافْ مَرْيَا عْلَى الجَنْبْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0078 =====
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
الرئيس ديال مِريكان جورج بوش كيرحّب بالقرار.

SOURCE:
ABD Başkanı George W. Bush, açıklamayı olumlu karşıladı.

CANDIDATE A:
رحب الرئيس الأمريكي جورج دبليو بوش بالإعلان.

CANDIDATE B:
الرئيس الأمريكي جورج دبليو بوش قَبّْلْ الْإِعْلَانْ بْالْإِيجَابْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0740 =====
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
الطاكسي لمشروك هو وسيلة سريعة ومريحة باش تسافر لبلايص لقريبة، بحال بارو (NU 150) وبوناخا (NU 200).

SOURCE:
Ortak kullanılabilen taksiler, Paro (Nu 150) ve Punakha (Nu 200) gibi yakın yerlere gitmek için süratli ve konforlu bir araçtır.

CANDIDATE A:
التاكسيات، اللي يمكن أن تكون مشتركة، هي طريقة سريعة ومريحة للوصول إلى أماكن قريبة مثل بارو (نو 150) و بوناخا (نو 200).

CANDIDATE B:
التاكسيات المشتركة هي وسيلة سريعة و مريحة للوصول إلى أماكن قريبة، مثل بارو (نوم 150) و بوناخا (نوم 200).

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0348 =====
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
خلط البدرتات مع بعضهم و بيدين فازجين صاوب منهم كرة.

SOURCE:
İki kaşık kuru tozu karıştırın, sonrasında temiz ve ıslak ellerinizle bir top haline getirene kadar şekil verin.

CANDIDATE A:
خَلّْطُو بِيهُمْ شْوِيَّة دْيَالْ الْفُوضَى، وْدِيرُو بِيهُمْ حْتَّى يْكُونُو كُلّْ حَاجَة بْيْدِّيكُمْ النّْقِيِّينْ وْالْمْرَاضِينْ.

CANDIDATE B:
خلي قاشقين من مسحوق جاف، و بعدين صبوه كرة بيدك النظيفة والرطبة.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0091 =====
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
لعلماء قالو أن لمادة لكحلا كتأثر على مادة كحلا أخرى بنفس الطريقة اللي كتأثر المادة العادية.

SOURCE:
Bilim insanları, karanlık maddenin diğer karanlık maddeleri tıpkı normal madde gibi etkilediği sonucuna ulaşabildi.

CANDIDATE A:
وصل العلماء إلى الإستنتاج إن المادة المظلمة تؤثر على المادة المظلمة الأخرى بنفس الطريقة التي تؤثر على المادة العادية.

CANDIDATE B:
وْالْعِلْمِينْ قْدّْمُو لِيهُمْ بْلِّي الْمَسْأَلَة دْيَالْ الْمَسْأَلَة دْيَالْ الْمَسْأَلَة دْيَالْ الْمَسْأَلَة دْيَالْ الْمَسْأَلَة دْيَالْ الْمَسْأَلَة دْيَالْ الْمَسْأَلَة دْيَالْ الْمَسْأَلَة دْيَالْ الْمَسْأَلَة.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0570 =====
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
أول قراية عمومية نتاع الوثيقة كان دارها جون نيكسون فالساحة نتا الاستقلال ف 8 يوليوز.

SOURCE:
Belgenin ilk halka açık biçimde okunması John Nixon tarafından 8 Temmuz'da Bağımsızlık Salonu'nun bahçesinde gerçekleşti.

CANDIDATE A:
كانت أول قراءة علنية للوثيقة من قبل جون نيكسون في 8 يوليو في حديقة قاعة الاستقلال.

CANDIDATE B:
كان أول قراءة علنية للوثيقة من قبل جون نيكسون في 8 تموز في حديقة قاعة الاستقلال.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0550 =====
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
لخدمة نتاع البحرية كانت أنها تضمن التنقل نتاع الناس والسلعة دبلادك، وفنفس الوقت، تتدخل فقدرة العدو ديالك على نقل الناس والسلعة ديالو.

SOURCE:
Donanmaların görevi geleneksel olarak bir yandan ülkenizin, halkınızı ve mallarınızı taşıma kabiliyetini korumak, bir yandan da düşmanın halkını ve mallarını taşıma kabiliyetine müdahale etmesini sağlamak olagelmiştir.

CANDIDATE A:
المهمة ديال الأسطول كانت تقليديا لحماية قدرة بلادكم على حمل شعوبكم وممتلكاتكم، و لضمان أن العدو يمكن أن يتداخل مع قدرة العدو على حمل شعوبها وممتلكاتها.

CANDIDATE B:
وْالْفُلْدَانْ دْيَالْ الْفُلْدَانْ كَيْتّْكَلّْمُو بْالْقُدْرَة دْيَالْ الْبْلَادْ دْيَالْكُمْ وْشَعْبْكُمْ وْمَالْكُمْ، وْبْالْقُدْرَة دْيَالْ الْعْدُو دْيَالْكُمْ وْمَالْكُمْ تْدَخّْلُو فْالْقُدْرَة دْيَالْ الشَّعْبْ وْالْمَالْكُمْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0299 =====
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
قالت اللجنة الانتخابية الشهر اللي فات أن استقالة المجلس الانتخابي المؤقت جزء من الخطوات اللي غاتدفع البلاد لانتخابات جديدة.

SOURCE:
Geçen ay bir cumhurbaşkanlığı komisyonu, önlem paketinin parçası olarak ülkeyi yeni bir seçime sokmak için CEP'in istifasını önerdi.

CANDIDATE A:
الشهر الماضي، اقترحت لجنة رئاسية استقالة CEP كجزء من حزمة من الإجراءات ليحول البلاد لانتخابات جديدة.

CANDIDATE B:
وْالْحَيَاةْ دْيَالْ الْأُمَّة دْيَالْ الْأُمَّة دْيَالْ الْأُمَّة دْيَالْ الْأُمَّة دْيَالْ الْأُمَّة دْيَالْ الْأُمَّة دْيَالْ الْأُمَّة دْيَالْ الْأُمَّة دْيَالْ الْأُمَّة دْيَالْ الْأُمَّة دْيَالْ الْأُمَّة دْيَالْ الْأُمَّة دْيَالْ الْأُمَّة دْيَالْ الْأُمَّة دْيَالْ ال

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0978 =====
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
كاتميز اللغة الفارسية بقواعد لغوية ساهلة نسبيا وغالبا منتظمة.

SOURCE:
Farsça, görece kolay ve ağırlıklı olarak düzenli bir dilbilgisine sahiptir.

CANDIDATE A:
اللغة الفرسية مُسْكِينَة وْمُوجَدَة بْزَّافْ.

CANDIDATE B:
اللغة الفارسية بسهولة نسبيًا ومتنظمة جدًا.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0468 =====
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
طلّع كتعني خاصّك تحط الراس و تدفع القوس ديال الكمنجا لفوق. هبَّط كتعني خاصك تحط لتحث ديال القوس و تجر لتحث.

SOURCE:
Yukarı uçta başlayıp yayı ittirmeniz gerektiği, aşağı ise sap (elinizin yayı tuttuğu yer) kısmından başlayıp yayı çekmeniz gerektiği anlamına gelir.

CANDIDATE A:
كَتْعْنِي بْلِّي كَتْبْدَاوْ مْنْ الطّْرَفْ الْعْلَى وْكَتّْدَفّْعُو السِّهْرْ، وْمْنْ دْنَا كَتْبْدَاوْ مْنْ الْحَاشْرَة وْكَتّْدَفّْعُو السِّهْرْ.

CANDIDATE B:
وْكَيْعْنِي بْلِّي كَتْبْدِيوْ فْالْفُوقْ دْيَالْكُمْ، وْكَتْبْدِيوْ فْالْفُوقْ دْيَالْكُمْ، وْكَتْبْدِيوْ فْالْفُوقْ دْيَالْكُمْ، وْكَتْبْدِيوْ فْالْفُوقْ دْيَالْكُمْ، وْكَتْبْدِيوْ فْالْفُوقْ دْيَالْكُمْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0144 =====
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
"هادا مغيكونش وداع هادا هو نهاية ديال هاد الفصل و البداية ديال فصل جديد"

SOURCE:
Bu bir veda olmayacak. Bu bir bölümün kapanışı ve bir yenisinin açılışıdır.

CANDIDATE A:
مَا غَيْكُونْشْ الْبَايْعْ، هُوَ الْغْلْفْ دْيَالْ وَاحْدْ الجُزْرَة وْالْفَتْحْ دْيَالْ جْدِيدْ.

CANDIDATE B:
مَا غَيْكُونْشْ هَادْ الْوَقْتْ، وَلَكِنْ هَادْ الْوَقْتْ كَيْغْلَقْ وْكَيْتّْحَلّْ وَاحْدْ جْدِيدْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0897 =====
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
يقدر أن الناس ميفهموش أن هاد الصب والتفهم حتا هما ضروريين للمسافرين اللي راجعين لبلادهم.

SOURCE:
İnsanlar, ülkeye dönen yolculara karşı sabırlı ve anlayışlı olmaları gerektiğini öngöremeyebilir.

CANDIDATE A:
وْمَا كَيْفَكّْرُوشْ النَّاسْ بْلِّي خَاصّْهُمْ يْكُونُو صَابْرِينْ وْمْفْهُومِينْ مْعَ الرّْجَالْ اللِّي رَاجْعِينْ.

CANDIDATE B:
وْالنَّاسْ مَا كَيْتّْفَكّْرُوشْ بْلِّي خَاصّْهُمْ يْكُونُو صَابْرِينْ وْمْفْهُومِينْ مْعَ الرّْجَالْ اللِّي كَيْرْجْعُو لْدَارْهُمْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0660 =====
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
وبالعكس، كيتحول الواحد لفرد ما يمكنش تتعرف عليه وكيحس أنه خاصه يبدل كاع داكشي اللي كان كيدير الفريق وخاصه يبقى من الممتلكات دياله.

SOURCE:
Spektrumun diğer ucunda kişi, ekibin yaptığı her şeyi değiştirip kendisi yapması gerektiğini düşünen tanınamaz bir bireye dönüşür.

CANDIDATE A:
وْفْالْفُوق دْيَالْ السّْبْكَة، كَيْوَلِّي شِي وَاحْدْ مَا كَيْعْرَفْشْ وْكَيْدِيرْ كُلّْ مَا كَيْدِيرْ وْكَيْشُوفْ بْلِّي هُوَ كَيْدِيرْ كُلّْ مَا كَيْدِيرْ.

CANDIDATE B:
في الطرف الآخر من الطيف، يصبح الشخص فرد مجهول الذي يغير كل ما يفعله الفريق ويظن أنه يجب أن يفعل ذلك بنفسه.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0720 =====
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
كانت وحدة من أكبر الوقفات فالبرنامج ديال هنري لويس غيتس عجائب عالم إفريقيا.

SOURCE:
PBS’in özel programı Afrika Dünyasının Harikaları boyunca Henry Louis Gates'in en önemli duraklarından biriydi.

CANDIDATE A:
البرنامج الخاص لبي بي إس كان واحد من أهم محطات هنري لويس غيتس خلال العجائب ديال العالم الأفريقي.

CANDIDATE B:
كان المسلسل الخاص لشركة بي بي إس واحد من أهم محطات هنري لويس غيتس خلال معجزات العالم الأفريقي.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0733 =====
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
ديكلارات اليونيسكو أن السانداربنز بلاصة نتاع التراث العلمي. الجهة نتاع الغابة اللي داخلة فالهند كاتسما سانداربنز ناشيونال بارك.

SOURCE:
Sundarban, UNESCO tarafından Dünya Mirası ilan edilmiştir. Ormanın Hindistan sınırları içinde kalan kısmı Sundarban Ulusal Parkı olarak adlandırılır.

CANDIDATE A:
الصندربان مُعلنة من قِبَلْ الْوَرْثْ الدّْنْيَا دْيَالْ الْوَلْدْ دْيَالْ الْوَلْدْ دْيَالْ الْحَيَوَانْ دْيَالْ الْحَيَوَانْ دْيَالْ الْحَيَوَانْ دْيَالْ الْحَيَوَانْ دْيَالْ الْحَيَوَانْ دْيَالْ الْحَيَوَانْ دْيَالْ الْحَيَوَانْ دْيَالْ الْحَيَوَانْ.

CANDIDATE B:
أعلنت اليونسكو أن سوندربان هيارث العالم. الجزء المتبقي من الغابة داخل حدود الهند يسمى حديقة سوندربان الوطنية.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0591 =====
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
الهدف الرئيسي نتاع العلم هو يعرف الطريقة اللي تيخدم بيها العالم باستعمال الطريقة العلمية. ةهاد الطريقة هي اللي كتوجه البحث العلمي.

SOURCE:
Bilimin temel amacı, bilimsel yöntemle dünyanın nasıl işlemekte olduğunu ortaya çıkarmaktır. Bu yöntem aslında çoğu bilimsel araştırmaya yön gösterir.

CANDIDATE A:
الغرض الأساسي للعلوم هو الكشف عن كيفية عمل العالم من خلال الطريقة العلمية، والتي هي في الواقع محور معظم البحوث العلمية.

CANDIDATE B:
وْالْمُهِمَّة دْيَالْ الْعِلْمْ هِيَ بْالْإِسْتِعْمَالْ دْيَالْ الْعَالَمْ، وْالْإِسْتِعْمَالْ دْيَالْ الْعَالَمْ كَيْشُوفْ بْزَّافْ دْ الْأُمُورْ الْعَالْمِينْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0316 =====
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
فاش كان خدام فسبيطار (لوبيطال)، ليغينز بدا كيحقق فوقت الفراغ فالمشكل ديال الولادة قْبل الوقت.

SOURCE:
Liggins, hastanede çalışmaktayken, işten arta kalan zamanda prematüre doğumu incelemeye başladı.

CANDIDATE A:
بدأت ليغينز، بينما كانت تعمل في المستشفى، تدرس الولادة المبكرة في فترة خارج الموسم.

CANDIDATE B:
وْمْلِّي كَانْ كَيْخْدَمْ فْالْمْدِينَة، بْدَا كَيْتّْعَرّْفُو الْوْلَادَة مْنْ قْبَلْ الْعْمَلْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0025 =====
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
هاد الإعلان جا من بعدما اتصل ترامب بالرئيس ديال تركيا طيب أردوغان.

SOURCE:
Duyuru, Trump'ın Türkiye Cumhurbaşkanı Recep Tayyip Erdoğan ile yaptığı telefon görüşmesinden sonra yapıldı.

CANDIDATE A:
تم الإعلان بعد محادثة ترامب على الهاتف مع الرئيس التركي رجب طيب أردوغان.

CANDIDATE B:
هَادْ الْإِعْلَانْ جَا مْنْ بَعْدْ الْمُتّْصَرّْفْ دْيَالْ رَجْبْ طَايِبْ أَرْدُوقَانْ بْالْهْدِيَّة دْيَالْ الرَّاجْلْ دْيَالْ رَجْبْ طَايِبْ أَرْدُوقَانْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0868 =====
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
إذا ولات الدولة اللي غتزورها خاضعة لمشاورة كتعلق بالسفر، يقدر يتأثر التأمين الصحي للسفر أو تأمين إلغاء الرحلة.

SOURCE:
Ziyaret edeceğiniz ülke bir seyahat uyarısına tabi olursa, seyahat sağlık sigortanız veya seyahat iptal sigortanız bundan etkilenebilir.

CANDIDATE A:
وْإِلَا كَانْ الْبْلَادْ اللِّي بْغِيتْ تْزُورْ فِيهَا كَيْتّْعَرّْضْ عْلِيهَا، غَيْتّْعَرّْضْ التَّأْمِينْ دْيَالْ الطَّبِيعَة دْيَالْكْ دْيَالْ السّْفَرْ وْالتَّأْمِينْ دْيَالْكْ دْيَالْ التَّأْمِينْ دْيَالْ السّْفَرْ.

CANDIDATE B:
إِلَا كَانْ الْبْلَادْ اللِّي كَتْزُورْ فِيهَا كَتّْحَذّْرْ بِيهَا، فِيهَا غَتْتّْأَثّْرْ التَّأْمِينْ دْيَالْ الصَّحْبْ دْيَالْكْ وْلَا التَّأْمِينْ دْيَالْ الْإِبْطَالْ دْيَالْ السّْفَرْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0727 =====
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
كتعطي جزيرة هونج كونج إقليم هونج كونج السمية ديالو وهي المكان اللي كيعتبروه بزاف دالسواح لقبلة ديالهم.

SOURCE:
Hong Kong Adası, Hong Kong bölgesine adını verir ve pek çok ziyaretçinin asıl odak noktası olarak değerlendirdiği yerdir.

CANDIDATE A:
أعطت جزيرة هونغ كونغ اسمها لمنطقة هونغ كونغ وتعتبر نقطة محورية الرئيسية للعديد من الزوار.

CANDIDATE B:
الجزيرة ديال هونغ كونغ تلقيت اسمها على منطقة هونغ كونغ، و هيكم المكان اللِّي كَيْتّْعَرّْفُو بِيهْ بْزَّافْ دْ النَّاسْ اللِّي كَيْجِيوْ لْهَادْ الْبْلَادْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0377 =====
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
كنسميو هاد العملية بالانتواع و لّي كتعني التكوين ديال أنواع جديدة. و الانتواع هو واحد العملية لّي ميمكنش نهربو منها و هو جزء ضروري بزاف فالتطور.

SOURCE:
Bu sürece yeni türlerin oluşumu anlamına gelen türleşme diyoruz. Türleşme, kaçınılmaz bir sonuç ve evrimin çok önemli bir parçasıdır.

CANDIDATE A:
وْهَادْ التّْنْزِيلْ كَيْعْنِي التّْنْزِيلْ، اللِّي كَيْعْنِي التّْنْزِيلْ، وْالتّْنْزِيلْ كَيْكُونْ حَاجَة مَا كَتْمْنَعْشْ، وْكَيْكُونْ مْزْيَانْ فْالتَّنْزِيلْ.

CANDIDATE B:
هَادْ الْأُمُورْ كَنْسَمُّوهَا تَحْكِيمْ النَّاسْ، وْهَادْ الْأُمُورْ كَتْعْنِي تَحْكِيمْ النَّاسْ الجّْدِيدِينْ، اللِّي هُوَ عَاقْبَة مَا كَتْمْنَعْشْ وْكَتْكُونْ دَايْرَة مْزْيَانَة فْالتَّوْقُّعْ.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

