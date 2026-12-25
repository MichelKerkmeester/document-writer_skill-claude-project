---
title: "Document Writer - Dictionary Example"
description: "A full term list in Dutch and English made from loose notes, with the source and the reasons behind each choice."
version: 1.0.5.0
---

# Document Writer - Dictionary Example

A full term list with three themes, made from loose notes in two languages. Copy the way of working and never the facts, because the company and its terms are invented.

---

## 1. THE SOURCE

```text
workshop words, for new mechanics and the support team. some dutch some english, please make both

werkbon - work order. the page with everything about one repair: bike, problem, parts, hours. no work order no repair
spoedreparatie = urgent repair. ready the same working day. only for riders who need the bike for work
proefrit: short ride by the mechanic after each repair, at least 5 min
nulmeting - photos and notes of the state of a bike at delivery. used later to see what damage is new
slijtage (wear): damage from normal use, we pay. chain, brake blocks, tyres
schade (damage): from a fall, crash or careless use. rider pays first part
own risk / eigen risico - what the rider pays of the damage, max 50 euro per event
total loss = repair costs more than the bike is worth. same word in dutch
voorraadstuk: part that is always in the shop
bestelstuk: part we have to order, usually 3 to 5 working days
doorlooptijd (lead time): days between bringing the bike and picking it up, weekends count too
wachttijd: days that a repair stands still because a part is missing. is inside the doorlooptijd
SLA?? support uses this, mechanics dont know it. Tess: service level agreement, what we promise a company customer, eg answer within 1 working day
frame number = framenummer. on the bottom of the frame. unique for each bike
batterijtest / battery test: shows how much of the original capacity is left. in percent
"garage" old word for service point, dont use
rijklaar ... means ready to ride? ask
people mix up slijtage and schade all the time, and doorlooptijd / wachttijd
```

---

## 2. THE PAGE

```markdown
# Workshop terms

* * *
> The words we use around a repair, in Dutch and English
* * *

This list explains workshop terms for new mechanics and the support team. Use the same word for the same thing in every message about a repair.

##   

## The repair
* * *
From the moment a bike comes in until the rider picks it up.

*   **Doorlooptijd** (Lead time)
    *   Het aantal dagen tussen het brengen en het ophalen van de fiets. Dagen in het weekend tellen mee
    *   The number of days between bringing the bike and picking it up. Weekend days count too
*   **Proefrit** (Test ride)
    *   Korte rit van minimaal 5 minuten die de monteur na elke reparatie maakt
    *   Short ride of at least 5 minutes that the mechanic makes after each repair
*   **Servicepunt** (Service point)
    *   Zo noemen we de plek die vroeger "garage" heette. Gebruik het oude woord niet meer
    *   Our word for the place that used to be called "garage". Do not use the old word any more
*   **SLA**
    *   Service level agreement: wat we een zakelijke klant beloven, zoals antwoord binnen 1 werkdag
    *   Service level agreement: what we promise a company customer, such as an answer within 1 working day
*   **Spoedreparatie** (Urgent repair)
    *   Reparatie die dezelfde werkdag klaar is. Alleen voor rijders die de fiets nodig hebben voor hun werk
    *   Repair that is ready the same working day. Only for riders who need the bike for work
*   **Wachttijd** (Waiting time)
    *   Het aantal dagen dat een reparatie stilstaat omdat een onderdeel ontbreekt. Deze dagen horen bij de doorlooptijd
    *   The number of days a repair stands still because a part is missing. These days are part of the lead time
*   **Werkbon** (Work order)
    *   De pagina met alles over één reparatie: fiets, probleem, onderdelen en uren. Zonder werkbon geen reparatie
    *   The page with everything about one repair: bike, problem, parts and hours. No work order, no repair

##   

## Damage and costs
* * *
What happened to the bike and who pays for it.

*   **Eigen risico** (Own risk)
    *   Het deel van de schade dat de rijder betaalt, maximaal €50 per gebeurtenis
    *   The part of the damage the rider pays, €50 per event at most
*   **Nulmeting** (Baseline check)
    *   Foto's en notities van de staat van een fiets bij de levering. Hiermee zien we later welke schade nieuw is
    *   Photos and notes of the state of a bike at delivery. They show us later which damage is new
*   **Schade** (Damage)
    *   Beschadiging door een val, een botsing of onzorgvuldig gebruik. De rijder betaalt het eerste deel
    *   Harm from a fall, a crash or careless use. The rider pays the first part
*   **Slijtage** (Wear)
    *   Achteruitgang door normaal gebruik, zoals bij de ketting, de remblokken en de banden. Wij betalen
    *   Decline from normal use, such as the chain, the brake blocks and the tyres. We pay
*   **Total loss**
    *   De reparatie kost meer dan de fiets waard is
    *   The repair costs more than the bike is worth

##   

## Bike and parts
* * *
What the mechanic has in hand.

*   **Batterijtest** (Battery test)
    *   Test die laat zien hoeveel procent van de oorspronkelijke capaciteit over is
    *   Test that shows which percentage of the original capacity is left
*   **Bestelstuk** (Order part)
    *   Onderdeel dat we moeten bestellen. Dat duurt meestal 3 tot 5 werkdagen
    *   Part we have to order. That usually takes 3 to 5 working days
*   **Framenummer** (Frame number)
    *   Uniek nummer van een fiets, aan de onderkant van het frame
    *   Unique number of a bike, on the bottom of the frame
*   **Voorraadstuk** (Stock part)
    *   Onderdeel dat altijd in de winkel ligt
    *   Part that is always in the shop

##   

## Easily mixed up
* * *
*   **Slijtage** and **schade**
    *   Slijtage komt door normaal gebruik en betalen wij. Schade komt door een val, een botsing of onzorgvuldig gebruik, en daarvan betaalt de rijder het eerste deel
    *   Wear comes from normal use and we pay it. Damage comes from a fall, a crash or careless use, and the rider pays the first part of it
*   **Doorlooptijd** and **wachttijd**
    *   De doorlooptijd telt alle dagen. De wachttijd telt alleen de dagen waarop een onderdeel ontbreekt
    *   Lead time counts all days. Waiting time counts only the days when a part is missing

##   

## Still open
* * *
*   [Open: what "rijklaar" means here. The notes guess "ready to ride" and ask to check]
```

---

## 3. WHY IT LOOKS LIKE THIS

- **Three themes for sixteen terms.** Each theme is a situation in the workshop. Inside a theme the terms stand by alphabet, because this list is new
- **One word that no longer counts.** "Garage" is no term of its own. It stands with the word that replaced it, so a search for the old word ends in the right place
- **SLA keeps its full words in the meaning.** People search for the three letters
- **The limits stand in both languages.** €50, 5 minutes and "weekend days count too" are in the Dutch and the English line
- **"Own risk" stays.** The notes use it, although other companies say it differently. The company's word wins
- **Rijklaar stays open.** The likely meaning is easy to guess, and the notes ask to check it first
- **The reply names the translations.** The notes give most meanings in one language. The user has to know which lines the writer translated
