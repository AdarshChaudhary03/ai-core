# Hinglish Teleprompter Script: Building Golden Sets & Synthetic Data Generation

**Module 06**: Evaluation & Testing for Client-Facing AI  
**Topic 6.1**: Building Golden Sets & Synthetic Generation (Evol-Instruct & Cohen's Kappa)  
**Format**: Teleprompter Ready (Spoken Hinglish)  

---

## [CAMERA ON - WELCOME & THE COLD-START PROBLEM]
"Hey everyone! Welcome back! Aaj hum start kar rahe hain **Module 06: Evaluation & Testing for Client-Facing AI**, aur hamara pehla topic hai: **Topic 6.1: Building Golden Sets & Synthetic Data Generation**!

Dosto, imagine kijiye aap kisi enterprise client ke office me Day 1 par jaate hain aur puchte hain: *'Aapka golden evaluation dataset kahan hai jisse hum model ki accuracy measure karein?'*
Aur client bolta hai: *'Humare paas to koi dataset nahi hai, bas ye 10-12 questions hain spreadsheet me!'*
This is the **Enterprise Cold-Start Problem**!
12 questions par aap na model tune kar sakte hain, na prompt evaluate kar sakte hain, aur na regressions catch kar sakte hain!
Aur manually 500 domain-expert questions label karwane me 4 hafte aur lakho rupaye lag jaate hain.

Toh ek Forward Deployed Engineer kya karta hai?
Hum Day 1 par **Evol-Instruct Synthetic Data Generation** use karke raw enterprise documents se 500 high-quality, diverse test cases bootstrap karte hain!"

---

## [METHODOLOGY - EVOL-INSTRUCT]
"Ye Evol-Instruct methodology kaise kaam karti hai?
Ye do dimensions me kaam karti hai:
Pehla hai **In-Breadth Evolution**:
Matlab ek hi factual policy ko alag-alag personas me mutate karna — jaise ek angry customer ka sawal, ek compliance auditor ka legal verification, aur ek junior intern ka simple doubt.
Isse dataset ki linguistic diversity increase hoti hai.

Aur doosra dimension hai **In-Depth Evolution**:
Matlab sawal me complexity aur constraints add karna!
Jaise: *'Agar mai international layover par hu, aur mera YubiKey kho jaye, toh kya mai personal laptop use kar sakta hu?'*
Plus, **Negative Edge-Cases**: Aise sawal jo policy ke bahar hain aur model ko politely refuse karna chahiye!"

---

## [DEDUPLICATION & COHEN'S KAPPA]
"Lekin synthetic generation me ek problem aati hai: Model similar sawal baar-baar generate kar sakta hai.
Iske liye hum use karte hain **Semantic Embedding Deduplication** — cosine similarity se duplicates ko filter out karte hain.

Aur jab human annotators ya client experts dataset ko review karte hain, toh hum calculate karte hain **Cohen's Kappa (κ)**:
Ye measure karta hai ki do evaluators ka agreement random chance se kitna zyada hai.
Production acceptance ke liye standard rule hai: **Cohen's Kappa score 0.70 se zyada hona chahiye**!"

---

## [NOTEBOOK DEMO & OUTRO]
"Chaliye screen par dekhte hain hamara hands-on notebook: `day1_golden_sets_synthetic_generation.ipynb`.
Yahan humne:
1. Ek enterprise security policy text liya.
2. Evol-Instruct engine se In-Breadth aur In-Depth test cases synthesize kiye.
3. Cosine similarity se dataset ko deduplicate kiya.
4. Aur do raters ke beech exact Cohen's Kappa score calculate karke evaluate kiya!

Iske saath hamara **Topic 6.1** ready hai.
Agli video me hum dekhenge **Topic 6.2: Evaluation Methods & Automated Red-Teaming (Promptfoo)**!
See you there!"
