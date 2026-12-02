# Begrippen bij WarmteWinkel

Een kleine ontologie: wat betekenen woorden bij déze klant, en hoe hangen ze samen? Geef dit bestand als context mee aan Copilot. Vul aan wat jullie product nodig heeft. Vind je een afspraak die je niet weet? Schrijf hem op als open vraag; die beantwoordt de klant, niet het model.

## Dingen en relaties

- Een **klant** (`customers`) plaatst **orders** (`orders`).
- Een order bevat **orderregels** (`order_lines`); elke regel is één **product** (`products`).
- Een klant meldt **tickets** (`tickets`); een ticket kan over een order gaan.
- Elk ticket heeft een **label** (`ticket_labels`): categorie, urgentie en sentiment.

## Afspraken

- **Omzet** = som van `quantity × unit_price` over orderregels, plus `shipping_cost` één keer per order. Orders met status `geannuleerd` tellen niet mee.
- **Verzendkosten** horen bij de order, niet bij elke orderregel.
- **Categorieën** van tickets staan in `exercises/ex04_opdrachtkaart/categories.yaml`. Een ticket heeft precies één categorie.
- **Klant** in een ticket, `customer_id` in de database en "account" in het CRM zijn niet automatisch hetzelfde. Koppel alleen via `customer_id`.

## Open vragen (de klant beslist)

- Telt een order met status `retour` mee in de omzet?
- Wanneer is een ticket urgent?

## Aangevuld door ons duo

- 
- 
