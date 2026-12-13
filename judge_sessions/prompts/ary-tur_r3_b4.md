===== ITEM devtest-0372 =====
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
Küçük bir canlı grubu (küçük bir popülasyon), geldikleri popülasyondan ayrıldığında (örneğin bir sıradağın ya da nehrin ardına giderlerse ya da geri dönmelerinin kolay olmayacağı yeni bir adaya giderlerse) genellikle kendilerini önceki çevrelerinden farklı bir çevrede bulacaklardır.

SOURCE:
فاش واحد المجموعة صغيره ديال الكائنات الحية كتنفصَل على النوع الأصلي ديالها منين جات (مثلا ايلا انتقلو عبر الجبال أولا شي واد اولا مشاو لشي جزيرة فين ميمكنش يرجعو)، فغالباً غادي يلقاو راسهوم فواحد البيئة مَختالفا على لّي كانو فيها من قبل.

CANDIDATE A:
Küçük bir organizma grubu kendi yerli türlerinden ayrıldığında (örneğin dağlar veya vadilerden önce geri dönemedikleri bir adaya taşınarak), genellikle kendileri bir zamanlar olduklarından farklı bir ortamda bulurlar.

CANDIDATE B:
Bir küçük organizma türünün geldiği yerden ayrıldığında (örneğin dağlardan geçtiklerinde ya da daha önce geri dönemeyen bir adaya doğru ilerlediklerinde), daha önce yaşadıkları yerden farklı bir ortamda başlarını bulurlar.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0472 =====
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
Kral ve Kraliçe'ye karşı bağıran ve tehditler savuran bir grup insanla çevrili olarak bir arabayla Paris'e geri döndüler.

SOURCE:
سافروا وهوما راجعين لباريس في عربة داير بهم حشد كبير من الناس اللين كيغوتو ويهتفو ضد الملك والملكة.

CANDIDATE A:
Büyük bir Kyōgō kalabalığı kral ve kraliçeye karşı bağırarak Paris'e geri döndüler.

CANDIDATE B:
Paris'e geri dönerken bir otobüsle büyük bir Kiboto kalabalığı ve kral ve kraliçeye karşı çığlık atıyorlardı.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0432 =====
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
35 mm formatın aslında 36 mm eninde ve 24 mm boyunda olması biraz kafa karıştırıcı.

SOURCE:
مقاس 35 ملم هو في الحقيقة 36 مم عرض و 24 ملم ارتفاع.

CANDIDATE A:
35 mm büyüklüğü aslında 36 mm genişliği ve 24 mm yüksekliğidir.

CANDIDATE B:
35 mm büyüklüğü aslında 36 mm genişliği ve 24 mm yüksekliğidir .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0092 =====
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
Bu kuram, bir galaksinin çevresinde bulunan karanlık maddenin büyük bir kısmının galaksinin etrafında ışık halkasına benzer biçimde bulunduğunu ve çok sayıda ufak boyutta parçacıktan meydana geldiğini belirtiyor.

SOURCE:
هاذ النظرية كتقول أن اغلبية المادة المظلمة كتكون على شكل هالة كدُّور على المجرة .وكتْكَوَّن من بزاف ديال الجسيمات الصغيرة.

CANDIDATE A:
Bu teori, karanlık maddenin çoğunluğunun bir gökada küresi şeklinde olduğunu ve birçok küçük parçacıktan oluştuğunu belirtir.

CANDIDATE B:
Bu teori, karanlık maddenin büyük çoğunluğunun galakside yuvarlak bir halo şeklinde oluştuğunu ve çok küçük parçacıklardan oluştuğunu belirtir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0408 =====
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
15 Ağustos 1940 tarihinde Müttefikler güney Fransa'yı işgal etti, işgal için "Dragoon Operasyonu" ismi kullanıldı.

SOURCE:
ف 15 غشت 1940، دخلو الحلفاء لجنوب فرنسا، الغزو تسمى "عملية دراغون".

CANDIDATE A:
15 Ağustos 1940 tarihinde müttefikler, "Operasyon Dragon" olarak adlandırılan bir istila ile Güney Fransa'ya girdi.

CANDIDATE B:
15 Ağustos 1940'da Müttefikler Güney Fransa'ya girdi.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0972 =====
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
Siz anlamına gelen Sie ile birlikte tüm isimler her zaman, cümle ortasında dahi, büyük harfle başlar.

SOURCE:
الأسماء كلها، بالإضافة لكلمة Sie بالنسبة لك، كتبدأ دايماً بحرف كبير، حتى في النص ديال الجملة.

CANDIDATE A:
Tüm isimler , sizin için Sie kelimesine ek olarak , her zaman büyük bir harfle başlar , hatta cümle metniyle bile .

CANDIDATE B:
Tüm isimler ve sizin için Sie kelimesi her zaman büyük harflerle başlar, cümle metninde bile.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0599 =====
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
The Hershey and Chase deneyi, DNA'nın genetik bir madde olduğuna dair önde gelen önerilerinden biriydi.

SOURCE:
التجربة نتاع هيرشي وشيز كانت من بين لقتراحات أن لادي إن مادة جينية.

CANDIDATE A:
Herchi ve Peynir'in deneyi, Leydi'nin genetik bir malzemesi olduğuna dair önerilerden biriydi.

CANDIDATE B:
Hershey ve Cheese ' in deneyi, Lady 'in genetik bir madde olduğu önerilerinden biriydi.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0567 =====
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
İnsanoğlunun bilimsel ve teknolojik ilerlemeleri nedeniyle dünyanın çok değiştiği, sorunların aşırı nüfus ve insanlığın savurgan yaşam tarzı nedeniyle sorunların daha da büyük hale geldiği yeterince açıktır.

SOURCE:
واضح بشكل كاف أن العالم تبدل بزاف بسبب التقدم العلمي والتقنية للبشرية، وولات المشاكل أكبر بسبب زيادة السكان ونمط الحياة المترف للإنسان.

CANDIDATE A:
İnsanlığın bilimsel ve teknolojik ilerlemesi nedeniyle dünyanın çarpıcı bir şekilde değiştiği yeterince açık, sorunlar ise nüfus artışı ve insani bir yaşam tarzı ile daha da kötüleşmektedir.

CANDIDATE B:
İnsanlığın bilimsel ve teknolojik ilerlemesiyle dünya büyük ölçüde değiştiği, nüfus artışı ve insanlık için rahat bir yaşam tarzı ile sorunların daha büyük olduğu açıktır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0510 =====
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
Yönlendirme desteği, hem sanal hem gerçek olabilir, başka bir deyişle bir öğretmen yönlendiricidir ama çok Microsoft Office'teki küçük ataş adam da öyledir.

SOURCE:
تقنية السقالات تقدر تكون فيغتيوال أو حضورية، وبطريقة أخرى تيكون الأستاذ أولا ليباج اللي ف ميكروسوفت أوفيس بحال شي سقالة.

CANDIDATE A:
Skalalar teknolojisi fiziksel veya mevcut olabilir ve başka bir şekilde bir profesör, Microsoft Office'de bir skala haline gelir.

CANDIDATE B:
Ölçekleme teknolojisi sanal veya mevcut olabilir ve diğer yollarla profesör Microsoft Office'de ölçek sahibi olan ilk kişi olacaktır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0888 =====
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
Rip akıntıları sıklıkla bir resife veya benzer şekilde sahile kırılan dalgalardan geri dönen akışıdır.

SOURCE:
التيارات هي التدفق اللي تيرجع من الموجات وتيدخل لبلاية (الشاطئ)، غالبا فالشعاب المرجانية أو بحال هكاك.

CANDIDATE A:
Akıntılar, dalgalardan kaynaklanan akımdır ve genellikle mercanlarda veya benzer şekilde bir plaja (sahili) girer.

CANDIDATE B:
Akıntılar, genellikle mercan resiflerinde veya benzerlerinde okyanusa (sahil) giren dalgalardan gelen akımdır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0119 =====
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
Eserleri öylesine saygın kalite ve detaya sahiptir ki, filatelistler arasında çok az sayıdaki "ünlü" kişiden biridir. Bazı kişilerin tek uzmanlık alanı onun eserlerini toplamaktır.

SOURCE:
كتتميز أعماله بجودة وتفاصيل مميزة لدرجة خلاته أحد "الأسماء المعروفة" القليلة للغاية من بين هواة جمع الطوابع. بعض الناس تخصصوا في جمع أعماله فقط.

CANDIDATE A:
Onun eserleri kaliteli ve ayrıntılı bir şekilde çok az sayıda markalı koleksiyoncu arasında "bilinen isimlerden" biri haline gelmiştir. Bazı insanlar sadece onun eserlerini toplamakta uzmanlaşmışlardır.

CANDIDATE B:
Çalışmaları o kadar kaliteli ve ayrıntılı ki, temmuz koleksiyoncuları arasında çok az sayıda "tanınmış isimden" biridir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0435 =====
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
Gereğinden fazla kullanılan ve çoğunlukla tiye alınan üçler kuralı, bir fotoğrafta ölçüyü korurken dinamizm yaratan basit bir kuraldır.

SOURCE:
قاعدة الثلث اللي كتستخدم بشكل غالط بزاف وكيستهزءو بها ديما هي واحد لمبدأتوجيهي تيخلق ديناميكية وتيحافظ على النظام فالتصويرة.

CANDIDATE A:
Çok yanlış kullanılan ve sürekli alay edilen üçte bir kural, bir fotoğrafın dinamik ve düzenli olmasını sağlayan bir yönlendirme prensibidir.

CANDIDATE B:
Genellikle kötüye kullanılan ve sıklıkla alay edilen üçüncü kural, fotoğrafçılıktaki dinamikleri oluşturan ve düzeni koruyan yönlendirici ilkelerden biridir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0518 =====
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
İnternetin belirgin özellikleri, kullanım ve memnuniyet yaklaşımı açısından ek boyutlar kazandırır.

SOURCE:
الخصائص المميزة دلانترنت جابت أبعاد زايدة بخصوص النهج دالاستخدامات والإشباع.

CANDIDATE A:
İnternet'in ayırt edici özellikleri, kullanım ve memnuniyet yaklaşımına daha fazla boyut verdi.

CANDIDATE B:
İnternetin özelliği , kullanım ve tatmin yaklaşımları açısından daha fazla boyut kazandırdı .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0821 =====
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
Bazı bölgelerde suyu bir dakika kaynatmak yeterlidir, diğer bölgelerde ise suyun kaynaması için birkaç dakika daha gerekir.

SOURCE:
فشي بلايص كتكفي غير دقيقة باش يغلي لما، وشي بلايص أخرين خاصها بزاف نتاع دقايق.

CANDIDATE A:
Bazı yerlerde yemek pişirmek bir dakikadan daha kısa sürer, bazıları ise bir dakikadan daha uzun sürer.

CANDIDATE B:
Bazı yerlerde yemek pişirmek için sadece birkaç dakika yeterli , diğer yerlerde ise çok fazla dakika gerekir .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0768 =====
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
Apia, Samoa'nın başkentidir. Şehir Upolu adasındadır ve 40.000'in biraz altında bir nüfusa sahiptir.

SOURCE:
أبيا هي عاصمة ساموا. وهاذ المدينة كاينة في جزيرة أوبولو وعدد السكان ديال أقل بشوية من 40 ألف نسمة.

CANDIDATE A:
Apia, Samoa'nın başkentidir. Bu şehir Upolu adasında yer almaktadır ve yaklaşık 40.000 nüfusa sahiptir.

CANDIDATE B:
Apia , Samoa ' nın başkentidir. Bu şehir Opolo adasında yer almaktadır ve nüfusu 40.000'den biraz daha azdır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0887 =====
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
Ameliyat öncesi trans bireyler, mahremiyetleri ve itibarları bozulmadan tarayıcılardan geçmeyi ümit etmemelidir.

SOURCE:
خاس المتحولين جنسيا ميتوقعوش أن السكانير اللي كيتدار قبل العملية ميقيسش الخصوصية والكرامة ديالهم.

CANDIDATE A:
Transseksüel kişiler, ameliyattan önce yapılan skenerin gizlilik ve onur ölçülmesini beklemezler .

CANDIDATE B:
Transseksüel insanlar gizliliğini ve onurunu ölçmek için bir işlem öncesi tarayıcıdan beklemiyorlar.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0614 =====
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
Maalesef, trafik akışı üzerinde çalışmak zordur çünkü sürücü davranışı yüzde yüz doğrulukla tahmin edilemeyebilir.

SOURCE:
للأسف، باش تدرس الإنسيابيه ديال الطريق، راه صعيبا حيتاش التصرفات ديال الشوافريا ميمكنش نتنبؤو بيهم ميا فالما.

CANDIDATE A:
Ne yazık ki, trafik düzenini incelemek zordur , çünkü şoförlerin davranışlarını önceden tahmin etmek mümkün değildir .

CANDIDATE B:
Ne yazık ki, yol davranışını incelemek zordur, çünkü sürücülerin davranışlarını önceden tahmin edemezsiniz.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0896 =====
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
İlk başta yurtdışına gittiğinizde, insanlar muhtemelen sabırlı ve anlayışlı olurlar, yeni bir ülkedeki yolcuların uyum sağlaması gerektiğini bilirler.

SOURCE:
فاش سافرت للخارج فاللول، كانو الناس كيصبرو معايا و كيتفهّموني، عارفين بلي المسافر لي جاي من بلاد اخرى خاصو يتأقلم.

CANDIDATE A:
İlk kez yurtdışına gittiğimde insanlar beni beklediler ve beni anladılar . Yolcuların başka bir ülkeden geldiğini biliyordu .

CANDIDATE B:
Yurtdışına ilk gittiğimde insanlar bana sabırla baktılar ve beni anladılar .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0970 =====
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
Mallorca mutfağı, Akdeniz'deki benzer bölgelerde olduğu gibi ekmek, sebze ve ete (özellikle domuz etine) dayalıdır ve bütün yemeklerde zeytinyağı kullanır.

SOURCE:
المطبخ المايوركي، بحال دوك اللي فمنطقة البحر الأبيض المتوسط، كيركز على الخبز، والخضر واللحم (خصوصا لحلوف)، وكيستعمل زيت الزيتون.

CANDIDATE A:
Akdeniz'deki Duke gibi Mayork mutfağı, ekmek, yeşillik ve et (özellikle yemek) üzerine odaklanır ve zeytinyağı kullanır.

CANDIDATE B:
New York mutfağı, Akdeniz'deki Duke's gibi, ekmek, sebze ve et (özellikle domuz eti) üzerine odaklanır ve zeytinyağı kullanır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0407 =====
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
Vichy Fransızları tarafından yönetiliyordu. Bunlar, 1940'ta Almanlarla barışan ve onlarla savaşmak yerine işgalcilerle çalışan Fransızlardı.

SOURCE:
كانت كتحكمها "فيشي" الفرنسية. هادو فرنسيين اللي دارو السلام مع ألمانيا ف 1940 و خدمو مع المستعمرين عوض ما يضاربو معاهم.

CANDIDATE A:
Fransız "Fishi" tarafından yönetiliyordu . 1940 yılında Almanya ile barış yapan ve onlarla savaşmak yerine sömürgecilerle birlikte hizmet eden Fransızlar .

CANDIDATE B:
1940'da Almanya'yla barış yapan ve onlarla savaşmak yerine sömürgecilerle birlikte hizmet eden Fransız "Viches"ler tarafından yönetildi.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0537 =====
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
Bir kişinin sahip olduğu iç huzur, bedenindeki ve ruhundaki gerginliğin miktarıyla ters bir şekilde ilişkilidir.

SOURCE:
مقدار السلام ديال داخل الانسان كيرتبط بشكل عكسي بكمية التوتر في الجسد والروح ديالو.

CANDIDATE A:
Bir insanın iç huzur miktarı , beden ve ruh üzerindeki stres miktarı ile ters bir şekilde ilişkilidir.

CANDIDATE B:
Bir kişinin iç huzurunun miktarı beden ve ruhundaki stres miktarıyla ters olarak ilişkilidir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0264 =====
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
Kaliforniya Valisi Arnold Schwarzenegger şiddet içeren video oyunlarının küçük yaştakilere satılmasını veya kiralanmasını yasaklayan bir yasa tasarısını imzaladı.

SOURCE:
وقع حاكم ولاية كاليفورنيا أرنولد شوارزنيجر على مشروع قانون يحظر بيع أو تأجير ألعاب الفيديو العنيفة للقصر.

CANDIDATE A:
Kaliforniya valisi Arnold Schwarzenegger şiddetli video oyunlarının sarayda satılmasını veya kiralamasını yasaklayan bir yasaya imza attı.

CANDIDATE B:
Kaliforniya valisi Arnold Schwarzenegger, kraliyet sarayına şiddet içeren video oyunlarının satılmasını veya kiralamasını yasaklayan bir yasa tasarısı imzaladı.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0864 =====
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
Ren geyiği yetiştiriciliği Sami halkı için önemli bir geçim kaynağıdır ve ticareti çevreleyen kültür diğer mesleklerdeki birçok kişi için de önemlidir.

SOURCE:
تربية الغزلان ضرورية للعيش عند الشعب السامي، والثقافة نتاع البيع والشرا ديالهم مهمة لبزاف دالحرفات أخرين.

CANDIDATE A:
Yerli halkın hayatta kalması için geyik yetiştirmek gereklidir ve satış ve satın alma kültürü diğer birçok meslek için önemlidir.

CANDIDATE B:
Hayvan yetiştirme, Sami halkının yaşaması için gereklidir ve satma ve satın alma kültürü diğer birçok sanat için de önemlidir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0996 =====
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
Ayrıca popüler doğa yürüyüşü ve bisiklet parkurları için de rotaları belirliyorlar.

SOURCE:
كاتحدد حتى مسارات المشي لمسافات طويلة وركوب الدراجات المشهور.

CANDIDATE A:
Hatta popüler yürüyüş ve bisiklet yollarını belirler.

CANDIDATE B:
Hatta popüler yürüyüş ve bisiklet yollarını belirler .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

===== ITEM devtest-0577 =====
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
Günümüzde kullanımda olan neredeyse tüm bilgisayarlar, ikili değer şeklinde kodlanmış bilgilerin suistimaline dayanır.

SOURCE:
تقريباً كاع البِّيسيّات المستعملة ليوم كتعتامد غِير على اللعْب بالمعلومات لّي مكتوبة بالنظام ديال جوج أرقام.

CANDIDATE A:
Günümüzde yaklaşık olarak iki sayı sisteminde yazılmış bilgi oyunundan başka bir şey için kullanılmayan metinler bulunmaktadır.

CANDIDATE B:
Günümüzde neredeyse tüm temel bilgiler iki rakamlı bir sistemle yazılmış bilgi oyunlarına dayanır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "reference_conflict": "none or a short description",
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

