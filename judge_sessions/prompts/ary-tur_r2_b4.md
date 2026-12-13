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

SOURCE:
فاش واحد المجموعة صغيره ديال الكائنات الحية كتنفصَل على النوع الأصلي ديالها منين جات (مثلا ايلا انتقلو عبر الجبال أولا شي واد اولا مشاو لشي جزيرة فين ميمكنش يرجعو)، فغالباً غادي يلقاو راسهوم فواحد البيئة مَختالفا على لّي كانو فيها من قبل.

CANDIDATE A:
Bir küçük organizma türünün geldiği yerden ayrıldığında (örneğin dağlardan geçtiklerinde ya da daha önce geri dönemeyen bir adaya doğru ilerlediklerinde), daha önce yaşadıkları yerden farklı bir ortamda başlarını bulurlar.

CANDIDATE B:
Küçük bir organizma grubu kendi yerli türlerinden ayrıldığında (örneğin dağlar veya vadilerden önce geri dönemedikleri bir adaya taşınarak), genellikle kendileri bir zamanlar olduklarından farklı bir ortamda bulurlar.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
سافروا وهوما راجعين لباريس في عربة داير بهم حشد كبير من الناس اللين كيغوتو ويهتفو ضد الملك والملكة.

CANDIDATE A:
Paris'e geri dönerken bir otobüsle büyük bir Kiboto kalabalığı ve kral ve kraliçeye karşı çığlık atıyorlardı.

CANDIDATE B:
Büyük bir Kyōgō kalabalığı kral ve kraliçeye karşı bağırarak Paris'e geri döndüler.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
مقاس 35 ملم هو في الحقيقة 36 مم عرض و 24 ملم ارتفاع.

CANDIDATE A:
35 mm büyüklüğü aslında 36 mm genişliği ve 24 mm yüksekliğidir .

CANDIDATE B:
35 mm büyüklüğü aslında 36 mm genişliği ve 24 mm yüksekliğidir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
هاذ النظرية كتقول أن اغلبية المادة المظلمة كتكون على شكل هالة كدُّور على المجرة .وكتْكَوَّن من بزاف ديال الجسيمات الصغيرة.

CANDIDATE A:
Bu teori, karanlık maddenin büyük çoğunluğunun galakside yuvarlak bir halo şeklinde oluştuğunu ve çok küçük parçacıklardan oluştuğunu belirtir.

CANDIDATE B:
Bu teori, karanlık maddenin çoğunluğunun bir gökada küresi şeklinde olduğunu ve birçok küçük parçacıktan oluştuğunu belirtir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
ف 15 غشت 1940، دخلو الحلفاء لجنوب فرنسا، الغزو تسمى "عملية دراغون".

CANDIDATE A:
15 Ağustos 1940'da Müttefikler Güney Fransa'ya girdi.

CANDIDATE B:
15 Ağustos 1940 tarihinde müttefikler, "Operasyon Dragon" olarak adlandırılan bir istila ile Güney Fransa'ya girdi.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
الأسماء كلها، بالإضافة لكلمة Sie بالنسبة لك، كتبدأ دايماً بحرف كبير، حتى في النص ديال الجملة.

CANDIDATE A:
Tüm isimler ve sizin için Sie kelimesi her zaman büyük harflerle başlar, cümle metninde bile.

CANDIDATE B:
Tüm isimler , sizin için Sie kelimesine ek olarak , her zaman büyük bir harfle başlar , hatta cümle metniyle bile .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
التجربة نتاع هيرشي وشيز كانت من بين لقتراحات أن لادي إن مادة جينية.

CANDIDATE A:
Hershey ve Cheese ' in deneyi, Lady 'in genetik bir madde olduğu önerilerinden biriydi.

CANDIDATE B:
Herchi ve Peynir'in deneyi, Leydi'nin genetik bir malzemesi olduğuna dair önerilerden biriydi.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
واضح بشكل كاف أن العالم تبدل بزاف بسبب التقدم العلمي والتقنية للبشرية، وولات المشاكل أكبر بسبب زيادة السكان ونمط الحياة المترف للإنسان.

CANDIDATE A:
İnsanlığın bilimsel ve teknolojik ilerlemesiyle dünya büyük ölçüde değiştiği, nüfus artışı ve insanlık için rahat bir yaşam tarzı ile sorunların daha büyük olduğu açıktır.

CANDIDATE B:
İnsanlığın bilimsel ve teknolojik ilerlemesi nedeniyle dünyanın çarpıcı bir şekilde değiştiği yeterince açık, sorunlar ise nüfus artışı ve insani bir yaşam tarzı ile daha da kötüleşmektedir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
تقنية السقالات تقدر تكون فيغتيوال أو حضورية، وبطريقة أخرى تيكون الأستاذ أولا ليباج اللي ف ميكروسوفت أوفيس بحال شي سقالة.

CANDIDATE A:
Ölçekleme teknolojisi sanal veya mevcut olabilir ve diğer yollarla profesör Microsoft Office'de ölçek sahibi olan ilk kişi olacaktır.

CANDIDATE B:
Skalalar teknolojisi fiziksel veya mevcut olabilir ve başka bir şekilde bir profesör, Microsoft Office'de bir skala haline gelir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
التيارات هي التدفق اللي تيرجع من الموجات وتيدخل لبلاية (الشاطئ)، غالبا فالشعاب المرجانية أو بحال هكاك.

CANDIDATE A:
Akıntılar, genellikle mercan resiflerinde veya benzerlerinde okyanusa (sahil) giren dalgalardan gelen akımdır.

CANDIDATE B:
Akıntılar, dalgalardan kaynaklanan akımdır ve genellikle mercanlarda veya benzer şekilde bir plaja (sahili) girer.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
كتتميز أعماله بجودة وتفاصيل مميزة لدرجة خلاته أحد "الأسماء المعروفة" القليلة للغاية من بين هواة جمع الطوابع. بعض الناس تخصصوا في جمع أعماله فقط.

CANDIDATE A:
Çalışmaları o kadar kaliteli ve ayrıntılı ki, temmuz koleksiyoncuları arasında çok az sayıda "tanınmış isimden" biridir.

CANDIDATE B:
Onun eserleri kaliteli ve ayrıntılı bir şekilde çok az sayıda markalı koleksiyoncu arasında "bilinen isimlerden" biri haline gelmiştir. Bazı insanlar sadece onun eserlerini toplamakta uzmanlaşmışlardır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
قاعدة الثلث اللي كتستخدم بشكل غالط بزاف وكيستهزءو بها ديما هي واحد لمبدأتوجيهي تيخلق ديناميكية وتيحافظ على النظام فالتصويرة.

CANDIDATE A:
Genellikle kötüye kullanılan ve sıklıkla alay edilen üçüncü kural, fotoğrafçılıktaki dinamikleri oluşturan ve düzeni koruyan yönlendirici ilkelerden biridir.

CANDIDATE B:
Çok yanlış kullanılan ve sürekli alay edilen üçte bir kural, bir fotoğrafın dinamik ve düzenli olmasını sağlayan bir yönlendirme prensibidir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
الخصائص المميزة دلانترنت جابت أبعاد زايدة بخصوص النهج دالاستخدامات والإشباع.

CANDIDATE A:
İnternetin özelliği , kullanım ve tatmin yaklaşımları açısından daha fazla boyut kazandırdı .

CANDIDATE B:
İnternet'in ayırt edici özellikleri, kullanım ve memnuniyet yaklaşımına daha fazla boyut verdi.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
فشي بلايص كتكفي غير دقيقة باش يغلي لما، وشي بلايص أخرين خاصها بزاف نتاع دقايق.

CANDIDATE A:
Bazı yerlerde yemek pişirmek için sadece birkaç dakika yeterli , diğer yerlerde ise çok fazla dakika gerekir .

CANDIDATE B:
Bazı yerlerde yemek pişirmek bir dakikadan daha kısa sürer, bazıları ise bir dakikadan daha uzun sürer.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
أبيا هي عاصمة ساموا. وهاذ المدينة كاينة في جزيرة أوبولو وعدد السكان ديال أقل بشوية من 40 ألف نسمة.

CANDIDATE A:
Apia , Samoa ' nın başkentidir. Bu şehir Opolo adasında yer almaktadır ve nüfusu 40.000'den biraz daha azdır.

CANDIDATE B:
Apia, Samoa'nın başkentidir. Bu şehir Upolu adasında yer almaktadır ve yaklaşık 40.000 nüfusa sahiptir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
خاس المتحولين جنسيا ميتوقعوش أن السكانير اللي كيتدار قبل العملية ميقيسش الخصوصية والكرامة ديالهم.

CANDIDATE A:
Transseksüel insanlar gizliliğini ve onurunu ölçmek için bir işlem öncesi tarayıcıdan beklemiyorlar.

CANDIDATE B:
Transseksüel kişiler, ameliyattan önce yapılan skenerin gizlilik ve onur ölçülmesini beklemezler .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
للأسف، باش تدرس الإنسيابيه ديال الطريق، راه صعيبا حيتاش التصرفات ديال الشوافريا ميمكنش نتنبؤو بيهم ميا فالما.

CANDIDATE A:
Ne yazık ki, yol davranışını incelemek zordur, çünkü sürücülerin davranışlarını önceden tahmin edemezsiniz.

CANDIDATE B:
Ne yazık ki, trafik düzenini incelemek zordur , çünkü şoförlerin davranışlarını önceden tahmin etmek mümkün değildir .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
فاش سافرت للخارج فاللول، كانو الناس كيصبرو معايا و كيتفهّموني، عارفين بلي المسافر لي جاي من بلاد اخرى خاصو يتأقلم.

CANDIDATE A:
Yurtdışına ilk gittiğimde insanlar bana sabırla baktılar ve beni anladılar .

CANDIDATE B:
İlk kez yurtdışına gittiğimde insanlar beni beklediler ve beni anladılar . Yolcuların başka bir ülkeden geldiğini biliyordu .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
المطبخ المايوركي، بحال دوك اللي فمنطقة البحر الأبيض المتوسط، كيركز على الخبز، والخضر واللحم (خصوصا لحلوف)، وكيستعمل زيت الزيتون.

CANDIDATE A:
New York mutfağı, Akdeniz'deki Duke's gibi, ekmek, sebze ve et (özellikle domuz eti) üzerine odaklanır ve zeytinyağı kullanır.

CANDIDATE B:
Akdeniz'deki Duke gibi Mayork mutfağı, ekmek, yeşillik ve et (özellikle yemek) üzerine odaklanır ve zeytinyağı kullanır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
كانت كتحكمها "فيشي" الفرنسية. هادو فرنسيين اللي دارو السلام مع ألمانيا ف 1940 و خدمو مع المستعمرين عوض ما يضاربو معاهم.

CANDIDATE A:
1940'da Almanya'yla barış yapan ve onlarla savaşmak yerine sömürgecilerle birlikte hizmet eden Fransız "Viches"ler tarafından yönetildi.

CANDIDATE B:
Fransız "Fishi" tarafından yönetiliyordu . 1940 yılında Almanya ile barış yapan ve onlarla savaşmak yerine sömürgecilerle birlikte hizmet eden Fransızlar .

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
مقدار السلام ديال داخل الانسان كيرتبط بشكل عكسي بكمية التوتر في الجسد والروح ديالو.

CANDIDATE A:
Bir kişinin iç huzurunun miktarı beden ve ruhundaki stres miktarıyla ters olarak ilişkilidir.

CANDIDATE B:
Bir insanın iç huzur miktarı , beden ve ruh üzerindeki stres miktarı ile ters bir şekilde ilişkilidir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
وقع حاكم ولاية كاليفورنيا أرنولد شوارزنيجر على مشروع قانون يحظر بيع أو تأجير ألعاب الفيديو العنيفة للقصر.

CANDIDATE A:
Kaliforniya valisi Arnold Schwarzenegger, kraliyet sarayına şiddet içeren video oyunlarının satılmasını veya kiralamasını yasaklayan bir yasa tasarısı imzaladı.

CANDIDATE B:
Kaliforniya valisi Arnold Schwarzenegger şiddetli video oyunlarının sarayda satılmasını veya kiralamasını yasaklayan bir yasaya imza attı.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
تربية الغزلان ضرورية للعيش عند الشعب السامي، والثقافة نتاع البيع والشرا ديالهم مهمة لبزاف دالحرفات أخرين.

CANDIDATE A:
Hayvan yetiştirme, Sami halkının yaşaması için gereklidir ve satma ve satın alma kültürü diğer birçok sanat için de önemlidir.

CANDIDATE B:
Yerli halkın hayatta kalması için geyik yetiştirmek gereklidir ve satış ve satın alma kültürü diğer birçok meslek için önemlidir.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
كاتحدد حتى مسارات المشي لمسافات طويلة وركوب الدراجات المشهور.

CANDIDATE A:
Hatta popüler yürüyüş ve bisiklet yollarını belirler .

CANDIDATE B:
Hatta popüler yürüyüş ve bisiklet yollarını belirler.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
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

SOURCE:
تقريباً كاع البِّيسيّات المستعملة ليوم كتعتامد غِير على اللعْب بالمعلومات لّي مكتوبة بالنظام ديال جوج أرقام.

CANDIDATE A:
Günümüzde neredeyse tüm temel bilgiler iki rakamlı bir sistemle yazılmış bilgi oyunlarına dayanır.

CANDIDATE B:
Günümüzde yaklaşık olarak iki sayı sisteminde yazılmış bilgi oyunundan başka bir şey için kullanılmayan metinler bulunmaktadır.

Answer with one JSON object only, no other text:
{"source_facts": [{"fact": "...", "source_span": "..."}],
  "errors_A": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "errors_B": [{"span": "...", "type": "...", "severity": "critical|minor"}],
  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}

