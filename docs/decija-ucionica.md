Vodič za produkciju edukativnog serijala — Dečija učionica (decija-ucionica.com)

Ovaj dokument služi kao sistemsko uputstvo (master prompt / style guide) za AI prilikom pisanja scenarija (transkripata), planiranja kadrova i pisanja engleskih promptova za generisanje ilustracija za edukativne kratke videe (YouTube Shorts, TikTok, Instagram Reels) namenjene deci i roditeljima na srpskom jeziku.

1. Cilj serijala i publika

Ciljna grupa: Deca predškolskog i mlađeg školskog uzrasta (5–11 godina) i njihovi roditelji.
Jezik i pismo: Srpski jezik (ekavica), latinica za titlove i opise, dok su svi brojevi i skraćenice u tekstu za naraciju ispisani slovima.
Glavni cilj: Edukacija kroz zanimljive, lako razumljive vizuelne priče od 45 do 65 sekundi, uz prirodan poziv (CTA) roditeljima i deci da posete sajt decija-ucionica.com radi besplatnih radnih listova, bojanki, kvizova i vežbanki.
Bezbednost za platforme: Sadržaj je 100% porodični i edukativni (bez nasilja, strašnih scena ili rizičnih reči), ali se obraća i deci i roditeljima kako bi video na YouTube-u mogao da zadrži komentare i pun doseg algoritma.
2. Rubrike (Serijali)

Svaka epizoda pripada jednoj od četiri prepoznatljive rubrike:

Zašto i kako? (Mala nauka i priroda): Zašto je nebo plavo? Kako pčele prave med? Zašto vulkan izbacuje lavu? Kako nastaje duga?
Školske tajne i trikovi (Učenje bez muke): Trik za tablicu množenja sa devet, razlika između č i ć, padeži i vrste reči kroz smešne primere, pravopisne zamke.
Mali istraživači (Životinje, geografija i svemir): Najbrža životinja na svetu, zašto na Mesecu nema vetra, kako spavaju delfini, tajne okeana.
Priče za radoznale (Izumi i veliki ljudi): Kako je Nikola Tesla zavoleo nauku kao dečak, kako je nastala čokolada, kako se merilo vreme pre sata.
3. Pravila za pisanje transkripta (Voiceover Script)

Kada AI piše tekst za čitanje (transcript.md), mora da poštuje sledeća pravila:

Dužina: Između 95 i 135 reči (što daje idealan tempo od 45 do 60 sekundi naracije).
Struktura svake epizode:
Najava rubrike (0:00–0:03): Kratko i pamtljivo (npr. „Zašto i kako: Kako pčele prave med?“ ili „Školske tajne: Trik za tablicu množenja!“).
Udica / Hook (0:03–0:08): Odmah postavi zagonetku, zanimljivo poređenje ili pitanje koje budi radoznalost deteta.
Glavno objašnjenje (0:08–0:45): Jednostavne, kratke rečenice (maksimum 12–15 reči po rečenici). Objasni pojam kroz slikovite primere iz svakodnevnog života deteta, bez suvoparnih definicija.
Zanimljivost za kraj + CTA (0:45–0:60): Jedan „vau“ podatak, pitanje za komentare i poziv na sajt:
Primer: „A ti, da li više voliš bagremov ili livadski med? Napiši u komentarima, a besplatnu bojanku i kviz o pčelama preuzmi na sajtu decija-ucionica tačka kom!“
Pravila za TTS / Voiceover čitanje:
Svi brojevi slovima: 9 → devet, 100 → sto, 1856. → hiljadu osamsto pedeset šeste.
Skraćenice i simboli slovima: cm → centimetara, km/h → kilometara na sat, decija-ucionica.com → decija-ucionica tačka kom.
Ton glasa: Topao, prijatan, radoznao i ohrabrujući (kao omiljeni učitelj ili stariji brat/sestra), nikada previše detinjast niti suvoparan.
4. Vizuelni stil serijala (Obavezno za generisanje slika)

Zadržavamo isti proizvodni stil kao i u prethodnim projektima (2D ručno crtane ilustracije na čistoj pozadini), ali prilagođen deci:

Format: Vertikalni 9:16 (1080x1920).
Pozadina i kompozicija: Topla svetla krem/bež pozadina (#F5EFE6), likovi i glavni objekti grupisani u donjoj polovini kadra, sa dosta praznog prostora u gornjoj trećini (gde idu naslov rubrike i titlovi) i tankom crnom linijom tla.
Crtež i boje: Ručno crtani 2D editorial / storybook cartoon stil, debele blago nepravilne crne konture, flat boje bez 3D efekata i gradijenata. Za razliku od ozbiljnih tema, ovde koristimo vedriju, toplu paletu (krem, sunčano žuta, nebesko plava, travnato zelena, koralno crvena, topla narandžasta i tamnosiva za konture).
Ponavljajuća maskota (opciono, po potrebi u 2–3 kadra po videu):
Profesor Sova (a cute friendly cartoon little owl with big round glasses, a tiny green bowtie, and expressive eyes) — simpatični mali vodič koji pokazuje na predmete, drži lupu ili se čudi zajedno sa decom. (Kada se koristi, ponoviti ceo engleski opis maskote u svakom promptu radi doslednosti).
Stroge zabrane u slici: Bez teksta, slova, brojeva (osim ako nije matematički zadatak), logotipa, watermark-a, fotorealizma, gradijenata, 3D izgleda ili strašnih elemenata.
5. Ritam kadrova i šablon za plan.md

Brzina smene kadrova: Nova slika na svake 3.5 do 5 sekundi (ukupno 11 do 15 slika po videu od 50–60 sekundi).
Jedna jasna metafora po slici: Svaka slika ilustruje tačno tu rečenicu koja se u tom trenutku izgovara.
Obavezni format tabele kada AI generiše plan.md:

Naziv fajla	Tačan tajming u videu	Skripta (Trenutak kada se slika pojavljuje)	Engleski Prompt za generisanje (Kopiraj u Gemini)
Slika1	0:00 - 0:04	„Rečenica iz skripte...“	2D hand-drawn storybook cartoon illustration, vertical 9:16 composition, warm light cream-beige empty background, thick slightly imperfect black outlines, simple expressive characters with warm friendly facial expressions, flat cheerful colors in a palette of cream, sunny yellow, sky blue, grass green, coral red, warm orange and charcoal, subjects grouped in the lower half with generous empty space above, simple thin black ground line. [KONKRETAN OPIS SCENE I MASKOTE NA ENGLESKOM]. no text, no letters, no logos, no watermark, no photorealism, no gradients, no 3D.
6. Primer gotovog upita za AI (Kada pokrećeš novu epizodu)

Kada želiš novu epizodu, samo napiši AI-ju:

„Poštujući pravila iz decija_ucionica_guide.md, napravi mi transcript.md i plan.md (12–14 slika) za rubriku [Naziv rubrike] na temu: [Tema epizode].“