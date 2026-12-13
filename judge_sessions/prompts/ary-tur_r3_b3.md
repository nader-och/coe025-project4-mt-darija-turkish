===== ITEM devtest-0824 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Haşereler besinleri bozabilir, iritasyona sebep olabilir veya daha kötü bir vakada alerjik reaksiyonlara, zehir yaymaya sebep olabilir ya da enfeksiyon bulaştırabilir.

SOURCE:
الآفات تقدر تفسد الطعام وتسبب التهيج أو فأسوء الحالات تقدر تسبب أمراض الحساسية أو تنشر السم أو تنقل العدوى.

CANDIDATE A:
Böcekler gıdaları bozabilir ve iritasyonu ya da en kötü durumlarda hassasiyet, toksin yayılması ya da enfeksiyonu taşıyabilir.

CANDIDATE B:
Böcekler gıdaları bozabilir ve sinirlendirebilir veya en kötüsü, alerjilere, toksinlere ya da enfeksiyonlara yol açabilir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0385 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Onların yediklerinin birçoğuna aşina olduğumuz halde, Romalılar, yaban domuzu, tavus kuşu, salyangoz ve fındık faresi adı verilen bir tür kemirgen gibi garip ya da alışılmadık ziyafet öğelerinden paylarını almıştır.

SOURCE:
واخا بزاف دلماكلات نتاع الرومانيين ممكن تكون مألوفة عندنا، كاين عندهم شي حوايج فشكل وماشي عادية فلعيد، بحال لحلالف دلغابة والطاوس ولغلال وواحد نوع دلفيران تيتسما زغبية.

CANDIDATE A:
Romalıların yemeklerinin birçoğu bize tanıdık olsa da, laurel, hindi, kaz ve Taurus adında bir delfin türü gibi resmi ve alışılmadık lezzetlere sahiptir.

CANDIDATE B:
Romalıların bazı yemekleri bizim için tanıdık olabilir, bazı şekil ve alışılmadık yemekler vardır, örneğin çılgın, sarhoş, sarhoş ve bir tür dolfinin adı da sarhoşluktir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0763 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Parktaki hayvanların çoğu insan görmeye alışkın olsa da yaban hayatı yine de yabanidir ve hayvanlar beslenmemeli veya rahatsız edilmemelidir.

SOURCE:
واخا أن بزاف ديال حيوانات الحديقه مولّفا تشوف البشر. إلا أن الحياة البريه كتبقى بريه، مخصناش نوكلوهم أولا نصدعوهم.

CANDIDATE A:
Bahçe hayvanlarının birçoğu insanları görmeye çok istekli olabilir . Ancak vahşi yaşam onları yemeden ya da dağıtmadan orada kalır .

CANDIDATE B:
Parkta yaşayan hayvanların birçoğu insanları görmekle ilgilenebilir, ancak hayvanları yemedik ya da dağıtmadıkça vahşi hayvanlar etkilenmez.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0525 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Yirminci yüzyılda gerçekleştirilen araştırmalar, iki farklı genetik varyasyon havuzu olduğunu göstermiştir: gizli ve dışa vurulan

SOURCE:
الأبحاث ديال القرن العشرين بيّنات بلّي كاين جوج ديال المجموعات مَن الاختلاف الجيني: وحْده مخزونه ووحده باينا.

CANDIDATE A:
20. yüzyılda yapılan araştırmalar iki gen çeşitliliği grubunun bulunduğunu gösterdi: tek bir depolama ve tek bir protein.

CANDIDATE B:
20. yüzyılda yapılan araştırmalar, genetik değişikliğin iki grubu olduğunu göstermiştir: biri depolanmış ve biri protein.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0653 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Kabuk daha ince olduğundan yan tarafta daha çok maria olabilir. Lav için yer yüzüne çıkmak daha kolaydı.

SOURCE:
غاتكون لماريا زايدة فجيهة لقريبة لاحقاش لكراست تيكون رقيق. كان ساهل أن الافا تطلع.

CANDIDATE A:
Maria'ya bir an önce bir daha yaklaşırken karaşın inceleşmesi . Alfa daha kolay çıkardı .

CANDIDATE B:
Kalınlaşmak için Maria'ya çok erken gitmek zorunda kalacaksın.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0078 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
ABD Başkanı George W. Bush, açıklamayı olumlu karşıladı.

SOURCE:
الرئيس ديال مِريكان جورج بوش كيرحّب بالقرار.

CANDIDATE A:
ABD Başkanı George Bush bu kararı memnuniyetle karşılıyor.

CANDIDATE B:
ABD Başkanı George Bush bu kararı hoş karşılıyor .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0740 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Ortak kullanılabilen taksiler, Paro (Nu 150) ve Punakha (Nu 200) gibi yakın yerlere gitmek için süratli ve konforlu bir araçtır.

SOURCE:
الطاكسي لمشروك هو وسيلة سريعة ومريحة باش تسافر لبلايص لقريبة، بحال بارو (NU 150) وبوناخا (NU 200).

CANDIDATE A:
Şirok için bir taksi, Paro (NU 150) ve Punaha (NU 200) gibi yakın yerlere gitmek için hızlı ve rahat bir yoldur.

CANDIDATE B:
Köpekbalığı taksi, Barrow (NU 150) ve Punaha (NU 200) gibi yakın yerlere gitmek için hızlı ve uygun bir yoldur.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0348 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
İki kaşık kuru tozu karıştırın, sonrasında temiz ve ıslak ellerinizle bir top haline getirene kadar şekil verin.

SOURCE:
خلط البدرتات مع بعضهم و بيدين فازجين صاوب منهم كرة.

CANDIDATE A:
Başlangıçları birbiriyle karıştırın ve iki elden bir topu toplayın .

CANDIDATE B:
İki el top kazanarak maçları bir araya getirin.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0091 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Bilim insanları, karanlık maddenin diğer karanlık maddeleri tıpkı normal madde gibi etkilediği sonucuna ulaşabildi.

SOURCE:
لعلماء قالو أن لمادة لكحلا كتأثر على مادة كحلا أخرى بنفس الطريقة اللي كتأثر المادة العادية.

CANDIDATE A:
Bilim adamları bir çözünürlükteki bir maddenin normal bir maddenin olduğu gibi başka bir maddenin de etkilendiğini söylüyor.

CANDIDATE B:
Bilim adamları bir solüsyonun bir solüsyonun diğer solüsyonun normal bir maddeyle aynı şekilde etkilendiğini söylüyor.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0570 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Belgenin ilk halka açık biçimde okunması John Nixon tarafından 8 Temmuz'da Bağımsızlık Salonu'nun bahçesinde gerçekleşti.

SOURCE:
أول قراية عمومية نتاع الوثيقة كان دارها جون نيكسون فالساحة نتا الاستقلال ف 8 يوليوز.

CANDIDATE A:
Belgenin ilk halka açık okuma, 8 Temmuz'da John Nixon'un Bağımsızlık Meydanı'ndaki evinde yapıldı.

CANDIDATE B:
Bu belgenin ilk halka açık okumaları 8 Temmuz'da John Nixon tarafından NTA Independence Plaza'da düzenlendi.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0550 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Donanmaların görevi geleneksel olarak bir yandan ülkenizin, halkınızı ve mallarınızı taşıma kabiliyetini korumak, bir yandan da düşmanın halkını ve mallarını taşıma kabiliyetine müdahale etmesini sağlamak olagelmiştir.

SOURCE:
لخدمة نتاع البحرية كانت أنها تضمن التنقل نتاع الناس والسلعة دبلادك، وفنفس الوقت، تتدخل فقدرة العدو ديالك على نقل الناس والسلعة ديالو.

CANDIDATE A:
Donanma hizmetinin amacı, ülkenizin insanların ve mallarının hareketini sağlamak ve aynı zamanda düşmanın insanların ve mallarının hareketine müdahale etmektir.

CANDIDATE B:
Donanma'nın görevi ülkenizin halkının ve mallarının hareketini sağlamak ve aynı zamanda düşmanınızın halkını ve mallarını taşıma yeteneğine müdahale etmekti.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0299 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Geçen ay bir cumhurbaşkanlığı komisyonu, önlem paketinin parçası olarak ülkeyi yeni bir seçime sokmak için CEP'in istifasını önerdi.

SOURCE:
قالت اللجنة الانتخابية الشهر اللي فات أن استقالة المجلس الانتخابي المؤقت جزء من الخطوات اللي غاتدفع البلاد لانتخابات جديدة.

CANDIDATE A:
Seçim Komisyonu geçen ay, geçici Seçim Konseyi'nin istifa edilmesinin ülkenin yeni seçimler için harekete geçeceği adımların bir parçası olduğunu söyledi.

CANDIDATE B:
Seçim Komisyonu geçen ay geçici seçim kurulunun istifa edilmesinin ülkenin yeni seçimler için harekete geçeceği adımların bir parçası olduğunu söyledi.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0978 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Farsça, görece kolay ve ağırlıklı olarak düzenli bir dilbilgisine sahiptir.

SOURCE:
كاتميز اللغة الفارسية بقواعد لغوية ساهلة نسبيا وغالبا منتظمة.

CANDIDATE A:
Pers dili nispeten basit ve sıklıkla düzenli bir dilbilgisi ile karakterize edilir.

CANDIDATE B:
Farsça, nispeten kolay ve genellikle düzenli bir dil kuralı ile seçilir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0468 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Yukarı uçta başlayıp yayı ittirmeniz gerektiği, aşağı ise sap (elinizin yayı tuttuğu yer) kısmından başlayıp yayı çekmeniz gerektiği anlamına gelir.

SOURCE:
طلّع كتعني خاصّك تحط الراس و تدفع القوس ديال الكمنجا لفوق. هبَّط كتعني خاصك تحط لتحث ديال القوس و تجر لتحث.

CANDIDATE A:
Kafanı yere indir ve caminga'nın yayını yukarı doğru it.

CANDIDATE B:
Başını yere bırakmak ve kaminanın yayını yukarı çekmek anlamına gelir . Aşağı indirmek , yayın yayını yere bırakmak ve koşmak anlamına gelir .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0144 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Bu bir veda olmayacak. Bu bir bölümün kapanışı ve bir yenisinin açılışıdır.

SOURCE:
"هادا مغيكونش وداع هادا هو نهاية ديال هاد الفصل و البداية ديال فصل جديد"

CANDIDATE A:
"Bu hoşça kal değil, bu dönem sona erdi ve yeni bir dönem başladı".

CANDIDATE B:
"Bu bir veda olmayacak . Bu, bu yılın sonu ve yeni bir yılın başlangıcı olacak "

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0897 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
İnsanlar, ülkeye dönen yolculara karşı sabırlı ve anlayışlı olmaları gerektiğini öngöremeyebilir.

SOURCE:
يقدر أن الناس ميفهموش أن هاد الصب والتفهم حتا هما ضروريين للمسافرين اللي راجعين لبلادهم.

CANDIDATE A:
İnsanlar bu tür bir anlayışın kendi ülkelerine geri dönen yolcular için de gerekli olduğunu anlamıyor olabilirler.

CANDIDATE B:
İnsanlar bu anlayışın ve anlayışın ülkelerine geri dönen yolcular için de çok önemli olduğunu anlamayabilir .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0660 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Spektrumun diğer ucunda kişi, ekibin yaptığı her şeyi değiştirip kendisi yapması gerektiğini düşünen tanınamaz bir bireye dönüşür.

SOURCE:
وبالعكس، كيتحول الواحد لفرد ما يمكنش تتعرف عليه وكيحس أنه خاصه يبدل كاع داكشي اللي كان كيدير الفريق وخاصه يبقى من الممتلكات دياله.

CANDIDATE A:
Tersine , bir kişi tanımlanamayan bir kişiye dönüşür ve takım yöneticisi olan ve kendi mülkünü koruyan bir kişiyi değiştirmek zorunda kalır .

CANDIDATE B:
Aksine, bir kişi, takımı yöneten biri tarafından değiştirilmesi gerektiğini düşünen tanınmaz bir bireye dönüşür ve kendi mülkiyetini kalır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0720 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
PBS’in özel programı Afrika Dünyasının Harikaları boyunca Henry Louis Gates'in en önemli duraklarından biriydi.

SOURCE:
كانت وحدة من أكبر الوقفات فالبرنامج ديال هنري لويس غيتس عجائب عالم إفريقيا.

CANDIDATE A:
Bu, Henry Lewis Gates'in Afrika Dünya Mucizeleri programında en büyük duraklardan biriydi.

CANDIDATE B:
Henry Louis Gates'in Afrika Dünya Mucizeleri'nde en büyük durağın biriydi.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0733 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Sundarban, UNESCO tarafından Dünya Mirası ilan edilmiştir. Ormanın Hindistan sınırları içinde kalan kısmı Sundarban Ulusal Parkı olarak adlandırılır.

SOURCE:
ديكلارات اليونيسكو أن السانداربنز بلاصة نتاع التراث العلمي. الجهة نتاع الغابة اللي داخلة فالهند كاتسما سانداربنز ناشيونال بارك.

CANDIDATE A:
Sundarbans, UNESCO tarafından Dünya Mirası olarak ilan edilmiştir. Hindistan'daki ormanın bir kısmı Sundarbans Ulusal Parkı olarak belirlenmiştir.

CANDIDATE B:
UNESCO , Sandarbens ' i bilimsel miras alanı ilan etti . Hindistan ' ın içindeki ormanın bir kısmı Sandarbens Ulusal Parkı olarak adlandırıldı .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0591 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Bilimin temel amacı, bilimsel yöntemle dünyanın nasıl işlemekte olduğunu ortaya çıkarmaktır. Bu yöntem aslında çoğu bilimsel araştırmaya yön gösterir.

SOURCE:
الهدف الرئيسي نتاع العلم هو يعرف الطريقة اللي تيخدم بيها العالم باستعمال الطريقة العلمية. ةهاد الطريقة هي اللي كتوجه البحث العلمي.

CANDIDATE A:
Bilimin ana amacı, dünyanın bilimsel yöntemi nasıl kullandığını anlamaktır.

CANDIDATE B:
Bilimin başlıca amacı, dünyanın bilimsel yöntemle nasıl kullandığını öğrenmektir. Bu yöntem bilimsel araştırmayı yönlendirir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0316 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Liggins, hastanede çalışmaktayken, işten arta kalan zamanda prematüre doğumu incelemeye başladı.

SOURCE:
فاش كان خدام فسبيطار (لوبيطال)، ليغينز بدا كيحقق فوقت الفراغ فالمشكل ديال الولادة قْبل الوقت.

CANDIDATE A:
Bir hastane çalışanı olarak, Leggins erken doğumdan sonra işten izin almaya başladı.

CANDIDATE B:
Bir hastane çalışanı olarak, Leighins, doğum öncesi sorunlarında boş zaman aramaya başladı.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0025 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Duyuru, Trump'ın Türkiye Cumhurbaşkanı Recep Tayyip Erdoğan ile yaptığı telefon görüşmesinden sonra yapıldı.

SOURCE:
هاد الإعلان جا من بعدما اتصل ترامب بالرئيس ديال تركيا طيب أردوغان.

CANDIDATE A:
Bu açıklama Trump ' ın Türkiye Başkanı Tayyip Erdoğan ' ı aramasından beri geçerli .

CANDIDATE B:
Bu duyuru, Trump'ın Türkiye Başkanı Tayyip Erdoğan ile temas kurmasından sonra gerçekleşti.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0868 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Ziyaret edeceğiniz ülke bir seyahat uyarısına tabi olursa, seyahat sağlık sigortanız veya seyahat iptal sigortanız bundan etkilenebilir.

SOURCE:
إذا ولات الدولة اللي غتزورها خاضعة لمشاورة كتعلق بالسفر، يقدر يتأثر التأمين الصحي للسفر أو تأمين إلغاء الرحلة.

CANDIDATE A:
Ziyaret ettiğiniz ülkenin seyahatle ilgili danışmanlığa maruz kalması, seyahat sağlık sigortası veya seyahat iptal sigortası etkilenebilir.

CANDIDATE B:
Ziyaret ettiğiniz ülke seyahat ile ilgili bir danışmanlığa maruz kalırsa, seyahat sağlık sigortası veya seyahat iptal sigortası etkilenebilir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0727 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Hong Kong Adası, Hong Kong bölgesine adını verir ve pek çok ziyaretçinin asıl odak noktası olarak değerlendirdiği yerdir.

SOURCE:
كتعطي جزيرة هونج كونج إقليم هونج كونج السمية ديالو وهي المكان اللي كيعتبروه بزاف دالسواح لقبلة ديالهم.

CANDIDATE A:
Hong Kong adası Hong Kong bölgesini kendi adıyla adlandırıyor ve birçok turist bu bölgeyi kendi öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbür öbürüdür .

CANDIDATE B:
Hong Kong Adası, birçok turist tarafından kendi memleketleri olarak kabul edilen Hong Kong bölgesine adını veriyor.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0377 =====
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

A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
Bu sürece yeni türlerin oluşumu anlamına gelen türleşme diyoruz. Türleşme, kaçınılmaz bir sonuç ve evrimin çok önemli bir parçasıdır.

SOURCE:
كنسميو هاد العملية بالانتواع و لّي كتعني التكوين ديال أنواع جديدة. و الانتواع هو واحد العملية لّي ميمكنش نهربو منها و هو جزء ضروري بزاف فالتطور.

CANDIDATE A:
Biz bu sürece tür diyoruz, yani yeni türlerin oluşumu. Türler kaçamayacağımız tek süreçlerdir ve evrimin önemli bir parçasıdır.

CANDIDATE B:
Bu sürece türler diyoruz ve bu yeni türlerin oluşumu anlamına geliyor. Türler ise evrimin çok önemli bir parçası olan kaçınılmaz bir süreçtir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

