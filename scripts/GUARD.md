# الحارس الموثوق

## التثبيت (مرة واحدة، من جهازك)
1. ضع مفتاحك العام في `EVALS/governance-allowed-signers` بالصيغة:
   `governance@raecs.local ssh-ed25519 AAAA...`
2. ادفع هذا الإصلاح إلى `main` قبل تفعيل الحماية.
3. شغّل `bash scripts/protect-main.sh`.

## عند طلب دمج يغيّر ملفات محمية
1. راجع الفرق بنفسك.
2. `bash scripts/trusted-guard.sh origin/main HEAD --print`
3. ضع السطرين الناتجين في `EVALS/GOVERNANCE-APPROVAL.md` بدل أي سطرين سابقين.
4. `rm -f EVALS/GOVERNANCE-APPROVAL.md.sig`
5. `ssh-keygen -Y sign -f ~/.ssh/raecs-governance -n raecs-governance EVALS/GOVERNANCE-APPROVAL.md`
6. ثبّت الملفين وادفعهما إلى فرع الطلب.

## حدود الحارس
- لا يعمل إلا على طلبات الدمج، وبعد وجود ملف سير العمل على `main`.
- من يملك صلاحية إدارة المستودع يستطيع إلغاء الحماية: لا تمنح الوكيل توكنًا بها.
- المفتاح الخاص يجب ألا يصل إليه الوكيل.
