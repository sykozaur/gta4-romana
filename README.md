# GTA IV Complete Edition — traducere în limba română

Traducere completă în română pentru **Grand Theft Auto IV: The Complete Edition** (Steam, ultima versiune):

- toate subtitrările din dialoguri: misiuni, convorbiri la telefon, scene animate (peste 22.000 de replici);
- meniuri, setări, comenzi, ajutor, obiectivele misiunilor;
- emailuri, site-urile din joc, știri, TV, reclame, generic.

Traducerea e făcută din engleză, cu contextul fiecărei conversații. Numele personajelor, locurile, mărcile și
titlurile rămân ca în original, iar numele tastelor (MOUSE, SPACE, ENTER, W A S D…) nu sunt traduse.

## Instalare rapidă

1. Descarcă arhiva din [Releases](../../releases).
2. Fă o copie de siguranță a fișierului original:
   `…\Grand Theft Auto IV\GTAIV\common\text\american.gxt`
3. Pune `american.gxt` din arhivă în locul lui.
4. Pornește jocul cu limba **English**.

Dacă în joc apar pătrățele sau litere lipsă în loc de ă / ș / ț, folosește `american-fara-diacritice.gxt` (redenumește-l
în `american.gxt`).

## Construire din fișierul tău original

Repository-ul conține doar textele românești (`translation/ro.tsv`: tabel, cheie, text), nu și textele originale ale
jocului. Le poți aplica peste `american.gxt` din jocul tău (Python 3):

```
python tools/apply.py "C:\…\GTAIV\common\text\american.gxt" american.gxt
python tools/apply.py "C:\…\GTAIV\common\text\american.gxt" american.gxt --fara-diacritice
```

`tools/gxt.py` citește și scrie formatul GXT din GTA IV (versiunea 4, text UTF-16).

## Corecturi

Ai găsit o replică tradusă greșit? Deschide un issue cu textul din joc (o captură ajută) sau trimite un pull request cu
linia corectată din `translation/ro.tsv`.

## Notă

Traducere neoficială, făcută de fani. Grand Theft Auto IV și toate mărcile asociate aparțin Rockstar Games /
Take-Two Interactive. Folosește traducerea doar cu o copie legală a jocului.
