---
layout: page
title: Are smart devices spying on us?
permalink: /privacy/smart-devices/
---

*As of 2026-10-30. Part of the [Privacy]({{ "/privacy/" | relative_url }}) section; verdicts are explained there.*

In October 2026 a video by the security channel Low Level,
["Reverse Engineering Proves What We Suspected All Along.."](https://www.youtube.com/watch?v=7h7FYGF7tuQ)
(2026-10-29), went around: researchers using AI reverse-engineering
tools say they found smart TVs listening for dogs and babies, and a
robot vacuum bug that exposed thousands of homes. This page checks
those claims, and the wider question behind them, against the evidence.

## Contents

- [The short answer](#the-short-answer)
- [The video's claims, checked](#the-videos-claims-checked)
- [How a smart TV tracks you: ACR](#how-a-smart-tv-tracks-you-acr)
- [Does opting out work? Brand by brand](#does-opting-out-work-brand-by-brand)
- [Microphones: TVs and smart speakers](#microphones-tvs-and-smart-speakers)
- [Cameras: robot vacuums and doorbells](#cameras-robot-vacuums-and-doorbells)
- [The record so far: a timeline](#the-record-so-far-a-timeline)
- [What you can do](#what-you-can-do)
- [Open questions](#open-questions)
- [Sources](#sources)

## The short answer

| Question | Verdict |
| --- | --- |
| Do smart TVs track **what you watch**? | **Proven.** Most smart TVs use *automatic content recognition* (ACR) to identify what's on screen, including from HDMI devices, and use it for advertising. The US FTC fined Vizio for it in 2017; Texas sued five makers in 2025. |
| Does switching tracking off always stop it? | **Not always.** A 2026 Northeastern University study saw tracking-like traffic continue after opting out on some Samsung, Vizio and Roku models. LG, Fire TV, Sony and VIDAA stopped. |
| Do TVs **record your conversations** all the time? | **Alleged, not proven.** Researchers claim LG and Samsung TVs listen or log sounds beyond wake words. LG denies it; Samsung hasn't responded. No one has shown raw room audio being sent to a company. |
| Do smart speakers record by accident? | **Proven.** A 2020 study played 268 hours of TV shows to smart speakers: they woke by mistake about once an hour (0.95 per hour), and for some devices 10% of those recordings lasted 10 seconds or more. |
| Can cameras in home devices be seen by strangers? | **Proven** for specific cases: DJI Romo vacuums (2026), Ring cameras (FTC, 2023), iRobot development Roombas (2022). |

So "is it spying?" depends on the word. **Tracking what you watch, for
ads, is routine and documented.** **Secretly recording what you say** is
claimed but, so far, not shown.

## The video's claims, checked

| Claim in the video | Verdict | What the evidence says |
| --- | --- | --- |
| A researcher ("log4j") rooted a 2025 Samsung TV with AI help and found telemetry counting dog-bark and baby-cry events from the microphone | **Alleged** | The posts (from 2026-10-21) show code screenshots naming an always-on voice component. Not reproduced on an unmodified TV. One independent tester saw the mic open for five seconds and called the result inconclusive. Samsung had not responded as of 2026-10-27. |
| The TV can use a soundbar's or Bluetooth device's microphone when it has none | **Alleged** | From the same posts; no independent confirmation. |
| Samsung advertises "Pet Care" and "Family Care" | **Partly proven** | Samsung documents a SmartThings feature where the TV's sound sensor detects barking and sends an alert (users say it works when the TV is off). Baby-cry detection appears in coverage of Family Care, but we found no Samsung page confirming it. A feature the owner turns on is different from hidden telemetry; which one the researcher found is the open question. |
| The TV watches what you play and which ads you skip, using an on-device neural network | **Proven in principle, alleged in detail** | ACR identifying on-screen content is documented (FTC, Texas, academic studies). The neural-network and ad-skip details come from the researcher's posts. |
| "LG strongly denies TV spying claims"; "216 million TVs spy and record audio" | **Proven that LG denied; the number is misleading** | Gamers Nexus, with Level1Techs and others, published a 135-minute investigation in September 2026. LG said its TVs "do not collect or record ambient conversations" beyond the wake word or voice button, and confirmed they scan the local network. **216 million is LG's own count of its smart TVs worldwide**, not a count of TVs found doing anything wrong. |
| A TV industry CEO said "we own the glass" | **Not found** | We found no source for that quote. "Glass-level data" and "direct-to-glass" are TV-advertising industry terms (Vizio's data arm Inscape, LG Ad Solutions), but not this quote. |
| Reverse-engineering a DJI Romo vacuum gave access to robots around the world | **Proven** | In February 2026 a software engineer trying to drive his own Romo with a game controller, used Claude Code to work out its cloud protocol. DJI's servers then treated him as the owner of about 6,700–7,000 devices in 24 countries: camera feeds, microphone audio, floor plans. DJI fixed it with updates on 2026-02-10 and paid a $30,000 bug bounty. |
| OpenAI blocks people using the REA reverse-engineering tool | **Reported, unconfirmed** | User reports, including the Samsung researcher's own account being closed for "Cyber Abuse"; OpenAI hasn't explained it. More in [AI and reverse engineering in 2026](https://github.com/jericho3110/cybersecurity-research/blob/main/reverse-engineering/AI_AND_RE_2026.md). |

## How a smart TV tracks you: ACR

**Automatic content recognition** works like Shazam for your screen:

```text
 what's on screen ──► TV takes a "fingerprint"   ──► sent to the     ──► matched against a database
 (any source:         (a small sample of the         maker's ACR         of shows and ads
  antenna, HDMI,       picture or sound, taken        servers                    │
  streaming apps)      again and again)                                          ▼
                                                     ad profile ◄── joined with your IP address,
                                                                    ad ID and other devices
```

- **It sees everything on the screen**, not just the TV's own apps: a
  2024 peer-reviewed study (Anselmi et al., ACM IMC) found ACR works even
  when the TV is used as a plain monitor over HDMI. Texas says it can
  capture laptops on HDMI, doorbell camera streams, AirPlay and Google Cast.
- **It's built for advertising.** The FTC found in 2017 that Vizio TVs
  captured "second-by-second information about video displayed",
  added sex, age, income and household size, and sold it for
  "targeting advertising to consumers across devices."
- **Usually you agreed to it** in a setup screen, which is why the legal
  fights are about *informed* consent. Texas calls the prompts
  "hidden, vague, and misleading."

## Does opting out work? Brand by brand

From the Northeastern University study (reported 2026-10-22/23): 12 TVs,
10 brands, 8 operating systems (about 95% of the US market), 5,943
controlled experiments, comparing traffic to ACR servers before and
after opting out.

| Platform | Did opting out stop ACR-like traffic? |
| --- | --- |
| LG (webOS) | yes |
| Amazon Fire TV | yes |
| Sony (Google TV) | yes |
| VIDAA (Hisense and others) | yes |
| Samsung (Tizen) | partly: traffic continued in 41 of 60 antenna tests, 18 of 30 HDMI tests and all 30 tests in the built-in streaming app |
| Vizio | no observable effect in the tests reported |
| Roku OS | the opt-out didn't cover The Roku Channel |

The traffic was encrypted, so the researchers say they can't prove ACR
was running, only that the data flow after opting out was
"suspicious". Results are for the tested models and firmware.

## Microphones: TVs and smart speakers

**How voice is meant to work:** the device listens locally for a wake word
("Hi LG", "Alexa"). Only after it hears one does it record and send
audio. The risks are mistakes (waking by accident), retention (keeping
recordings) and features beyond voice commands (sound detection).

| Case | Verdict | Detail |
| --- | --- | --- |
| Smart speakers waking by mistake (Northeastern + Imperial College, 2020) | **Proven** | Two rounds of 134 hours of TV shows played to speakers in the US and UK: 0.95 misactivations per hour, 1.43 per 10,000 words; for some devices 10% lasted at least 10 seconds. |
| Amazon Alexa and children's recordings (FTC, 2023) | **Proven** | $25 million: Amazon kept children's voice recordings indefinitely unless parents asked, and often kept transcripts after deleting the audio. Amazon denied breaking the law. |
| LG TVs recording in standby, storing transcripts as plain text (Gamers Nexus, 2026) | **Alleged** | LG denies recording beyond the wake word and says unrecognised audio is deleted; it didn't address the plain-text and standby claims. |
| Samsung TVs counting household sounds (log4j, 2026) | **Alleged** | See the table above. |

## Cameras: robot vacuums and doorbells

| Case | Verdict | Detail |
| --- | --- | --- |
| iRobot development Roombas (MIT Technology Review, 2022) | **Proven** | Photos from test robots, including a woman on a toilet, were sent to a data-labelling contractor; gig workers posted them in Facebook and Discord groups. iRobot said the robots were never sold and their testers had consented. |
| Ring cameras (FTC, 2023) | **Proven** | $5.8 million: any employee or contractor could access customers' private videos; one watched thousands of recordings of women's bedrooms and bathrooms. Amazon denied breaking the law. |
| DJI Romo vacuums (2026) | **Proven** | One server bug exposed cameras, microphones and floor plans in thousands of homes (above). |

The pattern: the device itself is rarely the weak point. **The cloud
behind it, and the people with access to that cloud, are.**

## The record so far: a timeline

| Date | Event | Verdict |
| --- | --- | --- |
| 2017-02-06 | FTC and New Jersey: Vizio pays $2.2 million for tracking 11 million TVs without consent | Proven |
| 2020 | "When Speakers Are All Ears": smart speaker misactivations measured | Proven |
| 2022-12-19 | MIT Technology Review: leaked Roomba development photos | Proven |
| 2023-05-31 | FTC: Amazon pays $25 million (Alexa) and $5.8 million (Ring) | Proven |
| 2024 | "Watching TV with the Second-Party" (ACM IMC): ACR measured on LG and Samsung in the UK and US; works over HDMI | Proven |
| 2025-12-15 | Texas sues Sony, Samsung, LG, Hisense and TCL over ACR | Proven (lawsuit filed; allegations not yet decided) |
| 2026-02 | DJI Romo cloud flaw; fixed 2026-02-10, $30,000 bounty | Proven |
| 2026-02-26 | Samsung agrees to stop ACR collection from Texans without express consent | Reported |
| 2026-09 | Gamers Nexus investigation of LG TVs; LG denies | Alleged / denial proven |
| 2026-10-21 | log4j's Samsung TV posts | Alleged |
| 2026-10-22 | Northeastern opt-out study | Reported (paper not yet seen) |

## What you can do

1. **Turn off ACR.** Names differ by brand; from Malwarebytes' guide (2026-03-02):

   | Brand | Where | Turn off |
   | --- | --- | --- |
   | Samsung | Settings → Support → Terms & Privacy → Privacy Choices (or All Settings → General & Privacy) | Viewing Information Services; also Interest-Based Advertising, Voice Recognition Services |
   | LG (webOS) | All Settings → General → System → Additional Settings | Live Plus; turn on Limit Ad Tracking |
   | Vizio | Menu → System → Reset & Admin | Viewing Data |
   | Sony (Google TV) | Settings → All Settings → Privacy | Samba Interactive TV |
   | Roku OS (incl. some TCL, Hisense) | Settings → Privacy | Personalize ads; "Use info from TV inputs" |

   Menus change by model and year. On Samsung, Vizio and Roku, the study
   above suggests this may not be the whole story.
2. **Don't connect the TV at all.** Use it as a screen and stream from a
   separate box or stick whose settings you control. A TV with no
   network can still record ACR data and send it once connected (Texas
   complaint), so keep it off Wi-Fi and Ethernet entirely.
3. **Separate the network.** Put TVs, speakers, cameras and vacuums on a
   guest or IoT network, so a hacked or nosy device can't see your
   laptop and phone. (LG confirmed its TVs scan the local network.)
4. **Microphones:** turn off far-field voice / wake words, use the
   physical mic switch if there is one, and delete stored voice history
   in the assistant's app.
5. **Cameras:** check who can view feeds (shared users, PINs), keep
   firmware updated, and point indoor cameras away from bedrooms and bathrooms.
6. **In the Philippines:** the Data Privacy Act (RA 10173) gives you the
   right to be informed, to object and to have your data erased;
   complaints go to the [National Privacy Commission](https://privacy.gov.ph/).

## Open questions

- Are the dog-bark and baby-cry markers part of Samsung's opt-in Pet Care
  and Family Care features, or something the owner never turned on?
  Only Samsung, or a reproduction on an unmodified TV, can settle it.
- What exactly is in the encrypted traffic that continues after opt-out?
- Will LG answer the standby, plain-text transcript and remote-mic claims?
- How the Texas cases against Sony, Hisense and TCL end.

This page will be updated as answers come in. The
[RE watch](https://github.com/jericho3110/cybersecurity-research/tree/main/re-watch)
and the daily briefing follow new reverse-engineering findings.

## Sources

### Official and primary

- FTC: [VIZIO to pay $2.2 million… viewing histories on 11 million smart televisions](https://www.ftc.gov/news-events/news/press-releases/2017/02/vizio-pay-22-million-ftc-state-new-jersey-settle-charges-it-collected-viewing-histories-11-million) ✔ (2017-02-06; the quotes above. ftc.gov answers automated link checks with 404, so this link was checked by hand on 2026-10-30)
- Texas Attorney General: [Paxton sues five major TV companies](https://texasattorneygeneral.gov/news/releases/attorney-general-paxton-sues-five-major-tv-companies-including-some-ties-ccp-spying-texans) (2025-12-15; the site blocks automated checks, details via The Record)
- Anselmi et al.: [Watching TV with the Second-Party: A First Look at Automatic Content Recognition Tracking in Smart TVs](https://arxiv.org/abs/2409.06203) ✔ (ACM IMC 2024)
- Dubois et al.: [When Speakers Are All Ears: Characterizing Misactivations of IoT Smart Speakers](https://petsymposium.org/popets/2020/popets-2020-0072.php) (PETS 2020) and the [Northeastern Mon(IoT)r Lab summary](https://moniotrlab.khoury.northeastern.edu/publications/smart-speakers-study-pets20/)
- Samsung: [SmartThings update for users and their families](https://news.samsung.com/global/samsung-elevates-experiences-to-care-for-users-and-their-families-with-smartthings-update) (Pet Care, Family Care)
- Low Level: [Reverse Engineering Proves What We Suspected All Along..](https://www.youtube.com/watch?v=7h7FYGF7tuQ) (2026-10-29; claims taken from its transcript)

### Reporting

- The Record: [Texas sues 5 smart TV makers over ACR tech](https://therecord.media/texas-sues-5-smart-tv-makers-over-acr-tech) ✔
- Al Jazeera: [LG defends smart-TV features amid audio surveillance allegations](https://www.aljazeera.com/news/2026/9/10/lg-defends-smart-tv-features-amid-audio-surveillance-allegations) ✔ (LG's statement)
- Tom's Hardware: [LG strongly denies TV spying claims](https://www.tomshardware.com/tech-industry/big-tech/lg-strongly-denies-tv-security-claims-says-tracking-and-snooping-concerns-not-true-online-investigation-claims-216-000-000-spy-tvs-record-audio)
- Neowin: [LG denies allegations that it is operating "216,000,000 spy TVs"](https://www.neowin.net/news/lg-denies-allegations-that-it-is-operating-216000000-spy-tvs/) (blocks automated link checks; checked by hand)
- Cyber Security News: [Researcher gains root access to Samsung smart TV](https://cybersecuritynews.com/researcher-root-samsung-smart-tv/) ✔ (2026-10-27)
- TechRadar: [A hacker claims Samsung's smart TV software is doing secret reporting… but this doesn't look like a privacy scandal on the face of it](https://www.techradar.com/televisions/a-hacker-claims-samsungs-smart-tv-software-is-doing-secret-reporting-and-looks-for-mics-on-connected-devices-but-this-doesnt-look-like-a-privacy-scandal-on-the-face-of-it) (the sceptical view)
- Mediasat: [Opting out of smart TV tracking doesn't always work, study finds](https://mediasat.info/en/2026/10/26/opting-out-of-smart-tv-tracking-doesnt-always-work-study-finds) ✔ (the Northeastern numbers); also [eSecurity Planet](https://www.esecurityplanet.com/trends/news-smart-tv-privacy-settings-tracking-opt-out-study/)
- PetaPixel: [Someone remotely accessed the cameras in 7,000 DJI robot vacuums](https://petapixel.com/2026/02/24/someone-remotely-accessed-the-cameras-in-7000-dji-robot-vacuums) and DroneDJ: [DJI fixes ROMO security bug](https://dronedj.com/2026/03/10/dji-romo-security-bug-bounty/)
- MIT Technology Review: [A Roomba recorded a woman on the toilet. How did screenshots end up on Facebook?](https://www.technologyreview.com/2022/12/19/1065306/roomba-irobot-robot-vacuums-artificial-intelligence-training-data-privacy/) ✔
- Engadget: [Amazon will pay $25 million to settle FTC lawsuit over Alexa privacy for kids](https://www.engadget.com/amazon-will-pay-25-million-to-settle-ftc-lawsuit-over-alexa-privacy-for-kids-193330840.html); ITPro: [Ring agrees to $5.8m settlement](https://www.itpro.com/security/privacy/amazons-ring-agrees-to-dollar58m-settlement-over-alleged-use-of-its-cameras-to-spy-on-female-customers)
- Malwarebytes: [Samsung TVs stop spying on viewers in Texas. Here's how to disable ACR anywhere](https://www.malwarebytes.com/blog/news/2026/03/samsung-tvs-stop-spying-on-viewers-in-texas-heres-how-to-disable-acr-anywhere) ✔ (the settings table)

✔ = we read this source and checked the claim against it.
