===== ITEM devtest-0791 =====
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
Eğer teklif hakkında düşünmek ya da varş noktanız için gereken diğer evrakları temin etmek için (vize gibi) süreye ihtiyacınız olursa, sizin için rezervasyonunuzu bekletebilirler.

SOURCE:
يمكنليهم أيضًا يقومو بالحجز بالنيابة عليك إلا كان خاصك وقت باش تفكر فالعرض أولا تاخد وتائق يكونو معاك فالبلاصة اللي غادي ليها (فحال فيزا/تأشيرة).

CANDIDATE A:
Eğer bir teklif üzerinde düşünmek için zamanınız yoksa (viza/viza durumunda) sizinle birlikte olacak yerlerde rezervasyon yapabilirler.

CANDIDATE B:
Ayrıca, teklif üzerinde düşünmeye ya da sizinle gideceğiniz yerde (vize durumunda) olmak için bir bilet almak için vaktin olmadıkça sizin adınıza rezervasyon yapabilirler.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0600 =====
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
Hershey ve Chase, kendilerine ait DNA'ları bir bakteriye implantasyon yöntemi ile yerleştirmek amacıyla faj ve virüslerden yararlandı.

SOURCE:
استخدم هيرشي وتشيس العاثيات أو الفيروسات لإدخال الحمض النوويّ الخاصّ بهما إلى الجراثيم.

CANDIDATE A:
DNA'larını mikroplara yerleştirmek için bitkisel ilaçlar veya virüsler kullanın.

CANDIDATE B:
Hershey ve Chess, kendi DNA'larını mikroplara sokmak için antiboksiler veya virüsler kullanırlar.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0451 =====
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
Ayrıca her hanedanlık arasında bölünmüş bölgelerden oluşan istikrarsız bir dönem yaşandı. Bu dönemlerden en ünlüsü Han ve Jin Hanedanlıkları arasındaki 60 yıl boyunca süren Üç İmparatorluk çağıdır.

SOURCE:
كذلك ما بين كل سلالة كان واحد العصر غير مستقر بالنسبة للمقاطعات المقسمة. ومن أشهر هاذ الفترات كانت الحقبة ديال الممالك الثلاث التي استمرت 60 عام بين أسرة هان وسلالة جين.

CANDIDATE A:
Ayrıca her bir soy arasında bölünmüş iller için belirsiz bir dönem vardı. Bu dönemlerin en ünlülerinden biri Han ve Jin arasında 60 yıl süren Üç Krallık Çağıydı.

CANDIDATE B:
Ayrıca her han hanlığı ile Jin hanlığı arasında 60 yıl süren Üç Krallık dönemi, bölünmüş eyaletler için en ünlü dönemlerden biriydi.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0245 =====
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
Bununla birlikte, mekiğe hiçbir zarar vermedikleri düşünülmektedir.

SOURCE:
ولكن موحال واش تسبّبوا في أي ضرر للمكّوك.

CANDIDATE A:
Ama onlar uçağa herhangi bir zarara yol açmadılar .

CANDIDATE B:
Ama geminin herhangi bir hasara yol açması muhtemel değil .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0002 =====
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
Bazı diğer uzmanlar gibi o da, bu bulguların zaten Tip 1 diyabeti olan kişilerle bir ilişkisi olmadığına dikkat çekerek diyabetin tedavi edilebileceği ile ilgili şüpheci kalmıştır.

SOURCE:
حتى هو بحال بزاف ديال الخبراء لوخرين عندو شك فإمكانية علاج السكري، وكيشير أن نتائج هاد البحث معندهاش علاقة بالناس اللي عندهم داء السكري من النوع الأول.

CANDIDATE A:
Birçok uzmanın diyabet tedavisinin uygulanabilirliği hakkında şüpheleri olduğu da doğrudur. Bu araştırmanın sonuçlarının tip 1 diyabetli insanlarla hiçbir ilgisi olmadığını gösteriyor.

CANDIDATE B:
Bazı uzmanlar da şeker hastalığının tedavisinin mümkünlüğüne şüphe ediyor ve bu araştırmanın sonuçlarının birinci tip şeker hastası olan kişilerle ilgisi olmadığını gösteriyor.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0628 =====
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
Amazon Nehri'nin ana kolu 6,387 km'dir (3,980 mil). Binlerce küçük nehirden su toplar.

SOURCE:
الواد دأمازون فيه 6,378 كيلومتر (3,980 ميل). تيجمع لما نتاع آلاف الويدان الصغار.

CANDIDATE A:
Amazon Nehri 6.378 kilometrelik bir bölgede binlerce küçük balina yaşamaktadır.

CANDIDATE B:
Amazon Vadisi 6.378 kilometre (3.980 mil) uzunluğundadır . Binlerce küçük vadinin bulunduğu bir bölgedir .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0082 =====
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
ABD Mühendisler Birliği, 6 inçlik yağışın daha önce zarar gören setleri aşabileceğine ihtimal vermiştir.

SOURCE:
سلاح المهندسين الأمريكيين قدَّر أن خَمْسطاش/15 سم من تساقطات الأمطار يمكن ليها تخترق السدود اللي متضررة من قبل.

CANDIDATE A:
Amerikan Mühendisler Ordusu'nun tahminlerine göre, 15 cm'lik bir yağış, daha önce zarar görmüş barajları geçebilir.

CANDIDATE B:
ABD Ordusu Mühendisler Kurulu, 15 ila 15 santimetre yağmurun önceden hasar görmüş barajlara nüfuz edebileceğini tahmin ediyor.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0113 =====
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
Hastalık domuzlar tarafından taşınır, daha sonra sivrisinekler yoluyla insanlara geçer.

SOURCE:
المرض تيكون فالحلالف وتينتاقل للإنسان عن طريق الناموس.

CANDIDATE A:
Hastalık ölümcül bir durumdur ve kanun yoluyla insana bulaşır .

CANDIDATE B:
Hastalık miras alınır ve kanun yoluyla insanlara aktarılır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0294 =====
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
Deneme gözlemlenirken ve verimliliği değerlendirilirken tamamlayıcı böcek ilaçlama denemesinde görev alan avcıların korucular tarafından yakından denetlenmesi planlandı.

SOURCE:
كان خاص لعساسة دلغابة يتابعو الرماة اللي كانو التجربة التكميلية لمكافحة الآفات اللي تمت مراقبتها وتقييم فعاليتها.

CANDIDATE A:
Özellikle etkililiği için izlenen ve değerlendirilmiş komplementer zararlı hayvan kontrol deneyi olan okçuları takip etmek motive ediciydi.

CANDIDATE B:
Bu, okulcuların gözlemlenen ve etkinliğinin değerlendirilmesi için yapılan pest kontrolü deneyinin bir parçası olan bir tutku kaynağıydı.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0836 =====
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
Köri, et veya sebzenin yanı sıra kuru otlar ve baharatlar içeren bir yemektir.

SOURCE:
الكاري هو طبق كيعتمد على الأعشاب والعطرية مع اللحم أو الخضر.

CANDIDATE A:
Kari , et veya yeşillikle birlikte bitkisel ve aromatik bir yemektir .

CANDIDATE B:
Kari, et veya sebze ile birlikte bitkisel ve aromatik bir yemektir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0100 =====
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
Enfekte bir kişi 1 yıl içerisinde 10 ila 15 yakın temasa hastalık bulaştırabilir.

SOURCE:
خلال عام واحد، يقدر الواحد المُصاب يعدي ما بين 10 حتى لـ 15 من المختلطين االقراب ليه.

CANDIDATE A:
Bir yıl içinde bir hastanın 10 ila 15 kişi arasında yakın akrabası olabilir .

CANDIDATE B:
Bir yıl içinde, enfekte bir kişinin 10 ila 15 karışık akrabası olduğu tahmin ediliyor.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0460 =====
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
Mekke'nin kuzeyindeki dağların birinin tepesinde yer alan mağara, dünyanın geri kalanından tamamen izoledir.

SOURCE:
الغار اللي فراس واحد من الجبال دشمال مكة معزول تماما على العالم.

CANDIDATE A:
Mekke'nin kuzeyindeki dağlardan biri dünyanın geri kalanından tamamen izole edilmiştir.

CANDIDATE B:
Mekke'nin kuzeyindeki dağların birinde bulunan bir mağara dünyadan tamamen uzaklaştırılmıştır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0011 =====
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
Bir antikor karışımı olan Zmapp başlangıçta umut vadediyordu ancak resmi çalışmalar ölümleri önlemede istenilenden daha az faydalı olduğunu gösterdi.

SOURCE:
بين المضاد الحيوي، ZMapp، أنه فعال فهاد المجال، ولكن الدراسات الرسمية كتقول أنه معندوش نفس التوقعات اللي كانت فأنه يعتق من الموت.

CANDIDATE A:
Antibiyotikler arasında, ZMapp, bu alanda etkili, ancak resmi çalışmalar öldüğünde olduğu gibi aynı tahminlere sahip olmadığını söylüyor.

CANDIDATE B:
Bu alanda etkili olan bir antibiyotik olan ZMapp var , ancak resmi çalışmalar ölüm beklentilerinin aynı olmadığını gösteriyor.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0834 =====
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
Pek çok Alman hamur işi ayrıca badem, fındık ve diğer ağaç yemişlerini içerir. Çok talep gören kekler genel olarak bir fincan şekersiz sade kahve ile özellikle iyi bir ikili oluşturur.

SOURCE:
بزاف دالبضائع المخبوزة الألمانية تيكون فيها اللوز، والفستق، ومكسرات أخرى دالأشجار. الكيكات المشهورة تاتكون ديما مع كأس قاسح دالقهوة.

CANDIDATE A:
Alman çöreklerinin çoğu elmalı , peynir ve diğer ağaç nekseleri içerir . Popüler kekler her zaman kahve kafası ile yapılır .

CANDIDATE B:
Birçok Alman kekinde badem, fıstık ve diğer ağaç fındığı bulunur.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0912 =====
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
Yerel telefon servis sağlayıcınız bu servise bağlanma konusunda daha fazla bilgi verebilmelidir.

SOURCE:
الشركة نتاع التيليفون لمحلية ديالك خاصها تعطيك معلومات على لكونيكسيون مع هاد سيرفيس.

CANDIDATE A:
Özel telefon şirketiniz bu hizmetle bağlantı hakkında bilgi verir .

CANDIDATE B:
Yerel telefon şirketiniz size bu hizmete nasıl bağlanacağınız hakkında bilgi verecektir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0701 =====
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
Avrupa etkisi ve sömürgeciliği 15. yüzyılda, Portekizli gezgin Vasco da Gama'nın Avrupa'dan Hindistan'a giden Cape Route'u keşfi ile başladı.

SOURCE:
بدأ النفوذ والاستعمار الأوروبي في القرن الخامس عشر، فاش لقا المستكشف البرتغالي فاسكو دا غاما طريق كيب من أوروبا إلى الهند.

CANDIDATE A:
Avrupa'nın etkisi ve sömürgeciliği, Portekiz keşifçisi Vasco da Gama'nın Avrupa'dan Hindistan'a giden Cape Road'u bulduğu 15. yüzyılda başladı.

CANDIDATE B:
Avrupa'nın nüfuzu ve sömürgelendirilmesi 15 . yüzyılda başladı. Portekizli keşifçi Vasco da Gama, Avrupa'dan Hindistan'a giden Cape yolu buldu.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0988 =====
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
Bitkiler doğal bir ortamda oldukları zaman en iyi halleriyle görünürler, bu nedenle "sadece bir" örneği bile almanın cazibesine direnin.

SOURCE:
النباتات تتكون زوينة فاش تتكون فمحيط طبيعي إذا تجنبو أنكم تحولو ولو "غير نموذج" واحد.

CANDIDATE A:
Bitkiler doğal bir ortamda oluşacak kadar güzeldir, eğer onları tek bir "model olmayan" haline getirmekten kaçınırsanız.

CANDIDATE B:
Bitkileri "bir modelden farklı" bir biçimden kaçınırsanız doğal bir ortamda kurmak için güzel olurlar .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0695 =====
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
Kuzeydeki geniş alanlar oldukça az nüfusa sahiptir ve bazıları neredeyse ıssız bir vahşi doğadan oluşmaktadır.

SOURCE:
أغلب المناطق فأقصى الشمال قليلة السكان وشي وحدين تقريبا مجرد خلا مامسكونش.

CANDIDATE A:
En kuzey bölgelerinin çoğu nadiren nüfuslu ve neredeyse yalıtılmış.

CANDIDATE B:
En kuzey bölgelerinin çoğu az nüfuslu ve neredeyse hiç yerleşmeyen bir bölgedir .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0321 =====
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
Dustin "Goldust" Runnels şöyle söylemiştir "Luna benim kadar tuhaftı...belki hatta daha fazla...onu seviyorum ve özleyeceğim...umarım daha iyi bir yerdedir."

SOURCE:
علق داستن "جولدست" رانلز وقال: "لونا كانت غريبة الأطوار بحالي... وربما أكثر مني... كنبغيها وغادي نتوحشها... كنتمنى تكون في بلاصة أفضل."

CANDIDATE A:
Dustin "Goldest" Runnels 'i eleştirdi ve şöyle dedi: " Eğer o şu anda çok tuhaf olsaydı ... ve belki de benden daha fazla olsaydı ... onu çok severdim ve onu korumak istiyordum ... Keşke daha iyi bir yerde olsaydı . "

CANDIDATE B:
Dustin "Goldest" Runnels'e değindi ve şöyle dedi: "Eğer şu anda garipse... ve belki de benden daha fazlasa... onu istiyorum ve onu avlamak istiyorum... keşke daha iyi bir yerde olsaydı".

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0215 =====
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
1993'te gösteriden ayrılmasına rağmen, baş yapımcı unvanını korudu ve her sezon telif ücreti olarak on milyonlarca dolar almaya devam etti.

SOURCE:
واخا مبقاش فالبرنامج من عام 1993، إلا أنه احتفظ بلقب المنتج التنفيذي، وبقات كتوصلو عشرات الملايين من الدولارات كل موسم من حقوق الملكية الفكرية.

CANDIDATE A:
Program 1993'ten beri mevcut olmasa da, yönetici yapımcı unvanını korudu ve her sezon entelektüel mülkiyet haklarında on milyonlarca dolar almayı sürdürüyor.

CANDIDATE B:
Program 1993 yılından beri mevcut değilken, CEO unvanını korudu ve her sezon on milyonlarca dolarlık fikri mülkiyet hakları elde etti.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0406 =====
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
Normandiya Çıkarması ve sonraki savaşlar Fransa'nın kuzeyini özgürleştirdi ancak güney hala işgal altındaydı.

SOURCE:
انزالات د-داي العسكرية و المعارك الاحقة حررت شمال فرنسا و لكن ماحرراتش الجنوب.

CANDIDATE A:
D-Day askeri saldırıları ve gerçek savaşlar Fransa'nın kuzeyini özgürleştirdi , ama güneyi özgürleştirmedi .

CANDIDATE B:
D-Day inişleri ve gerçek savaşlar Kuzey Fransa'yı özgürleştirdi ama Güney'i özgürleştirmedi.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0257 =====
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
Üniversitedeki araştırmacılar, iki bileşik, böbrek işlevini engelleyebilecek kristaller meydana getirmek için birbiriyle reaksiyona giriyor, dediler.

SOURCE:
باحثون في الجامعة قالو أن المركبين كيتفاعلو مع بعض باش يكونو بلورات مكتخليش الكلوة دير خدمتها.

CANDIDATE A:
Üniversite araştırmacıları iki bileşenin birbiriyle etkileşime girerek birçoğu tarafından kullanılmayan kristal oluşturduğunu belirttiler.

CANDIDATE B:
Üniversitede araştırmacılar, bu iki bileşikin tamamen işlevsel olmayan kristaller oluşturmak için birbirleriyle etkileşime girdiğini söylüyor.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0356 =====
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
Uzaya bir uydu veya teleskop koymak için 30 metre boyundan daha uzun devasa bir rokete ihtiyaç vardır.

SOURCE:
كيتطلب الأمر صاروخاً كبير لارتفاع ديالو أكثر من 100 قدم باش يتحط قمر اصطناعي أو منظار في الفضاء.

CANDIDATE A:
Uzaya yapay bir uydu ya da bir bakış açısı yerleştirmek için 100 metreye kadar yüksekliğinde büyük bir roket gerekir.

CANDIDATE B:
Uzaya bir uydu ya da teleskop iniş için 100 metre yüksekliği olan büyük bir roket gerekir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0951 =====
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
Esasen bir toplu mezar alanını ve aynı zamanda dünya nüfusunun önemli bir kısmı için neredeyse ölçülemeyecek bir anlamı olan bir bölgeyi ziyaret ettiğinizi lütfen unutmayın.

SOURCE:
كون على بال أنك غاتزور واحد المقبرة جماعية، وبلاصة اللي اللي عندها معنى كبير عند بزاف دالناس فالعالم.

CANDIDATE A:
Unutmayın ki, bir toplu mezarı ziyaret ediyorsunuz. Bu yer dünyada birçok insan için çok anlamlı bir yer.

CANDIDATE B:
Bir topluluk mezarlığı ziyaret edeceğinizi unutmayın , bu dünyanın birçok insan için çok önemli bir yer .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0365 =====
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
Aslan sürüleri, davranış olarak şaşırtıcı bir şekilde aslanlara (fakat diğer büyük kedilere değil) benzeyen hayvanlar olan kurt veya köpek sürülerine çok benzer hareket eder ve ayrıca avlarına karşı çok ölümcüldürler.

SOURCE:
كتصرف زمر الأسود بحال قطعان الذئاب والكلاب حيوانات كتشبه للأسود (ولكن ماشي بحال القطط الكبيرة الأخرى) فالسلوك وشديدة الافتراس للفرائس ديالها.

CANDIDATE A:
Siyah aslanlar, kurt ve köpek sürüleri gibi (ama diğer büyük kediler gibi değil) diğer aslanlara benzeyen hayvanlar gibi davranır.

CANDIDATE B:
Siyah kediler davranışlarında kurt sürüsüne ve köpeklere benzer şekilde davranırlar (ama diğer büyük kediler gibi değiller) ve yırtıcılarına karşı oldukça yırtıcıdırlar.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

