---
title: "Document Writer - Playbook Example"
description: "A full playbook made from a meeting transcript in which decisions change, with the source and the reasons behind each choice."
version: 1.0.5.0
---

# Document Writer - Playbook Example

A full process page, made from a meeting in which people change their mind. Copy the way of working and never the facts, because the company and its rules are invented.

---

## 1. THE SOURCE

```text
Meeting stolen bikes, 14 October 2026. Ines (support), Ruud (finance), Sofie (planning)

Ines: every stolen bike goes differently now. let's fix that. starts 1 november
Ruud: can we say 15 november, i need the form changed first
Ines: fine, 15 november then
Ines: rider reports it in the app. must be within 24 hours
Sofie: and if its later?
Ines: then the insurance doesn't pay, rider pays the rest value. we still take the report
Ines: support checks: is the lock key there. two keys. we ask for a photo of both keys
Ruud: without two keys no insurance. always
Ines: then rider goes to police, gets a report number. needs to send us that within 3 days
Sofie: 3 days is short, police is slow online. make it 5?
Ines: ok 5 days
Ines: support blocks the bike in the system so nobody can resell it. same day as the report comes in
Ines: replacement bike, does the rider get one?
Sofie: yes after the police number is in. not before. i book it, within 2 working days
Ruud: finance sends the claim to the insurer. every friday, all claims of that week together
Ruud: own risk is 150 euro, comes on the next invoice of the rider
Ines: what about e-bikes with a tracker
Sofie: tracker, then we first look where it is. i do that. if it has a location we give it to the police. NEVER go there yourself, also not the rider!!
Ines: good. and if the bike comes back?
Ruud: if the claim is already paid the bike is from the insurer. if not we stop the claim. rider gets own bike back
Sofie: who checks if it is damaged then?
Ines: euh. good question. service point i think? we have to ask them
Ruud: someone thought of a discount for riders with two thefts... no. we don't do that
Ines: maybe a reminder in the app about locks. nice idea, for later
Ruud: my form is ready on 10 november
```

---

## 2. THE PAGE

```markdown
# How to handle a stolen bike

* * *
> From the report in the app to the claim at the insurer
* * *

This playbook shows support, planning and finance what to do when a rider reports a stolen bike. It starts on 15 November 2026.

##   

## The steps in short
* * *
1. Take the report and block the bike: support
2. Look for the tracker: planning
3. Check the keys: support
4. Get the police report number: support
5. Book a replacement bike: planning
6. Send the claim: finance

##   

## Steps
* * *
### 1. Take the report and block the bike
* * *
The rider reports the theft in the app within 24 hours. Block the bike in the system, so nobody can resell it.

*   **Reported within 24 hours:** go on with step 2
*   **Reported later:** still take the report. The insurance does not pay, so the rider pays the rest value

**Who:** support
**Deadline:** the day the report comes in

###   

### 2. Look for the tracker
* * *
Do this only for an e-bike with a tracker. Look where the bike is and give the location to the police.

**Never go to the location yourself. The rider does not go there either.**

**Who:** planning

###   

### 3. Check the keys
* * *
Ask the rider for a photo of both keys. Without two keys the insurance never pays.

**Who:** support

###   

### 4. Get the police report number
* * *
The rider reports the theft to the police and sends us the report number.

**Who:** support
**Deadline:** within 5 days

###   

### 5. Book a replacement bike
* * *
Book it after the police report number is in, and not before.

**Who:** planning
**Deadline:** within 2 working days

###   

### 6. Send the claim
* * *
Send all claims of the week to the insurer together. The own risk of €150 comes on the next invoice of the rider.

**Who:** finance
**Deadline:** every Friday

##   

## When the bike comes back
* * *
*   **The claim is already paid:** the bike belongs to the insurer
*   **The claim is not paid yet:** finance stops the claim and the rider gets the bike back

[Open: who checks the bike for damage. Ines thinks the service point and still has to ask]

##   

## Before the start
* * *
Ruud changes the form for finance. It is ready on 10 November 2026.

##   

## Still open
* * *
*   [Open: who checks a bike that comes back for damage]
*   [Open: whether the rider gets a replacement bike when the report came in after 24 hours or a key is missing]
```

---

## 3. WHY IT LOOKS LIKE THIS

- **The last decision counts.** The meeting starts with 1 November and 3 days. It ends with 15 November and 5 days, and only those stand on the page
- **The overview names one owner per step.** Three teams read this page, and each one sees where its own work starts
- **The tracker comes early.** In the meeting it came up near the end. A location is of use only at the start, so the order of the page follows the work. The reply names this choice, because nobody said it in the meeting
- **The safety rule is a line of its own.** It is short, in bold and close to the moment it is needed
- **One new open point.** The meeting never says what happens with a replacement bike when the insurance does not pay. The writer saw the gap and did not fill it
- **The rejected discount is gone.** The reminder in the app is an idea for later, so the reply names it and the page does not
