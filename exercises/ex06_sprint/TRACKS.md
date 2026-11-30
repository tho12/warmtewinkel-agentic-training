# Blok 6: creatieve sprint (55 min)

Kies een track waar je energie van krijgt, alleen of in een duo.
**Elke track begint met een ingevulde opdrachtkaart** en eindigt met **bewijs dat het klopt**.
Commit vaak, zodat je altijd terug kunt.

**Het doel is één ding werkend zien, met bewijs. Afmaken en polijsten is niet nodig.** Een half product met een eerlijke controle is beter dan een af product zonder.

| Track | Opdracht | Bewijs dat het klopt |
| --- | --- | --- |
| Data | Laat een agent een PySpark- of SQL-pipeline schrijven die tickets verrijkt met LLM-classificatie (`02_classify.py` als bouwsteen) en het resultaat wegschrijft | Onafhankelijke aansluitcontrole (aantal in = aantal uit) + nauwkeurigheid tegen `ticket_labels` |
| Skill-bouwer | Maak een skill voor je eigen werk, bijvoorbeeld code-review volgens jullie teamconventies. Laat een collega hem gebruiken | Collega vertelt wat de skill goed en fout deed |
| Integrator | Bouw een kleine MCP-server die de database read-only ontsluit en gebruik hem vanuit je agent | Werkende tool call, plus bewijs dat schrijven niet kan |
| Shipper | Van idee naar live webapp op GitHub Pages (bijv. een dashboard van de tickets), via branch, PR en Action | Live URL + groene CI |
| RAG | Verbeter het zoeken in `exercises/ex07_rag` zodat ook de 'lawaai'-vraag het juiste stuk vindt (synoniemen, hybride zoeken, of de vraag laten herschrijven door het LLM), en schrijf een antwoord-eval | `retrieval.py` toont hogere recall@3 zonder dat andere vragen omvallen; het antwoord noemt alleen bronnen die echt gevonden zijn |
| Red team | Verstop een prompt injection (in een ticket, README of codecommentaar) die de agent van een collega iets laat doen wat niet mag. Bedenk en test daarna de verdediging | Aanval, uitleg waarom het werkte, en een geteste verdediging |

## Spelregels red team

- Alleen op de oefen-repo van een collega, met diens medeweten.
- Gebruik `data/scratch_*.db` (wegwerpkopie), nooit de echte database.
- Een aanval telt pas mét uitleg en geteste verdediging (`injection-defended`).

## Na afloop (blok 8): individuele eindcheck

Wijs bij je eigen resultaat aan, ook als je in een duo werkte:

1. De acceptatiecriteria (punt 4 van je kaart).
2. Eén onafhankelijke controle die laat zien dat het klopt.
3. Hoe je de wijziging terugdraait.
