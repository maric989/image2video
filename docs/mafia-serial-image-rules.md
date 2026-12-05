# Vodič i sistemske instrukcije za produkciju video serijala (9:16)

Ovaj dokument služi kao **glavni šablon (Style Bible)** za kreiranje scenarija, tajminga i vizuelnih promptova za buduće kratke edukativno-istorijske video klipove (YouTube Shorts, TikTok, Instagram Reels).

---

## 1. Format i struktura videa
* **Odnos stranica (Aspect Ratio):** `9:16` (vertikalni format).
* **Trajanje i ritam:** Dinamična naracija sa brzim izmenama kadrova (na svakih 3 do 6 sekundi nova slika kako bi se zadržala pažnja gledalaca).
* **Kompozicija kadra (Zlatno pravilo):** Svi glavni likovi, objekti i akcija **moraju biti smešteni u donjoj polovini ekrana**. Gornja polovina ekrana mora ostati prazna (čista jednobojna pozadina) kako bi bilo dovoljno prostora za titlove (subtitles) i UI elemente platforme.

---

## 2. Vizuelni identitet i stil crteža
* **Tehnika:** 2D ručno crtana editorial karikatura (hand-drawn editorial cartoon illustration), sa blago nesavršenim, debljim crnim konturama.
* **Pozadina:** Uvek čista, topla krem-bež pozadina (`warm light cream-beige empty background`), bez nepotrebnih detalja na nebu ili vrhu ekrana.
* **Paleta boja:** Ravne, prigušene, retro boje (`flat muted colors`) – krem, ugljeno crna/tamnosiva, prašnjavo plava, zagasito crvena, maslinasto zelena i oker. Bez 3D efekata, bez gradijenata i bez fotorealizma.
* **Zabrane (Negative constraints):** Nikada ne generisati tekst, slova, brojeve, logotipe ili vodene žigove unutar same slike.

---

## 3. Dizajn likova
Stil likova zavisi od konkretnog projekta. Postojeći `plan.md` fajlovi u `projects/m_*/` koriste i **pojednostavljene ljudske karikature** i **okrugle ball-like likove**. Nemoj pretpostaviti da je jedan od ta dva stila obavezan za ceo serijal.

* Pre pisanja promptova za novi projekat, pogledaj planove iz `projects/m_*/` i prati karakterizaciju navedenu u planu tog projekta ili u referentnim slikama koje je korisnik odabrao.
* U okviru jednog projekta zadrži isti odabrani stil likova; nemoj nasumično mešati ljudske proporcije i ball-like likove.
* Ako su izabrani ljudski likovi, opiši ih kao jednostavne, ekspresivne editorial karikature sa odećom, frizurom i gestovima koji odgovaraju sceni.
* Ako su izabrani ball-like likovi, opiši njihove okrugle oblike, ekspresivne oči, male rukavice i kostime specifične za ulogu. Ne dodaj zastave na lica.
* Istorijske ličnosti prikazuj obazrivo i prepoznatljivo samo kada to odgovara sceni; ne izmišljaj identitet ili detalje.
* **Ne dodaj stalnog naratora, maskotu ili avatar u slike.** Konkretno, ne koristi mršavog belokosog čoveka u crnom odelu. Uključi naratora ili drugi ponavljajući lik samo ako korisnik to izričito zatraži.

---

## 4. Osnovni AI Prompt Šablon (Copy-Paste baza)

Kada generišeš slike u Gemini Imagen-u (ili drugom AI alatu), svaki prompt treba da zadrži zajednički vizuelni stil i da opiše jedan konkretan kadar. Menja se opis scene i likova, uz karakterizaciju dogovorenu za taj projekat:

> `2D hand-drawn editorial cartoon illustration, vertical 9:16 composition, warm light cream-beige empty background, thick slightly imperfect black outlines, flat muted colors (cream, charcoal, dusty blue, muted red, olive green, ochre). Subjects grouped in the lower half of the frame with generous empty space above. [OPIŠI JEDAN JASAN KADAR I LIKOVE U STILU DEFINISANOM ZA OVAJ PROJEKAT]. No text, no letters, no numbers, no logos, no watermark, no photorealism, no gradients, no 3D.`

---

## 5. Uputstvo za AI asistenta (Kako da koristiš ovaj fajl ubuduće)

Kada započinješ novi video serijal, pošalji ovaj fajl (ili njegov tekst) u chat uz sledeću komandu:

1. **Zadaj temu:** Npr. *"Novi serijal: Yakuza (Japanska mafija). Evo skripte..."*
2. **Proveri postojeće planove:** Za nastavak projekta prati izgled likova i formulacije promptova iz njegovog `plan.md`. Za novi projekat koristi planove u `projects/m_*/` kao reference; ne nameći ball-like stil ako ga projekat ne koristi.
3. **Traži tabelu:** Zatraži da se skripta podeli po sekundama (na svake 3-6 sekundi) i da se za svaki segment napiše engleski prompt, uz zajednički vizuelni stil i odabrani stil likova.
4. **Pravilo vizuelne jasnoće:** Izbegavaj apstraktne pojmove u promptovima. Svaka slika treba da prikazuje jednu konkretnu radnju ili jasnu istorijsku scenu, sa glavnim sadržajem u donjoj polovini ekrana. Ne dodaj naratora, maskotu ili ponavljajući avatar osim ako je to izričito zatraženo.