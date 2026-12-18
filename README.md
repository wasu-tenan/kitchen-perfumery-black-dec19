# Kitchen Perfumery — Black Opium-Inspired DIY Perfume

[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/wasu-tenan/kitchen-perfumery-black-dec19/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/wasu-tenan/kitchen-perfumery-black-dec19/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

A beginner-friendly DIY perfume recipe inspired by the public Black
Opium notes — black coffee, vanilla, jasmine, orange blossom, pear,
pink pepper, patchouli and cedar — written as one dense text of at
most 1000 characters. The formula is a 100g batch at 15% concentrate
(15.0g of weighed absolutes, extracts, essential oils and accord in
85.0g perfumer's alcohol), with base-first mixing, a four-week
maceration, and patch-test safety guidance.

## Entry text (920 characters)

> Black Opium-inspired EDP, 100g batch (15% concentrate): top pear/pink pepper, heart jasmine/orange blossom/coffee, base vanilla/patchouli/cedar. Weigh (0.01g scale, gloves) into amber glass: vanilla absolute 4.0g, coffee CO2 extract 3.0g, jasmine absolute 2.0g, orange blossom absolute 1.5g, patchouli essential oil 1.5g, cedarwood essential oil 1.5g, pear accord 1.0g, pink pepper essential oil 0.5g (=15.0g concentrate). Add 85.0g perfumer's alcohol (190-proof ethanol). Mix base-first: stir vanilla, patchouli, cedar, coffee until dissolved, then jasmine/orange blossom, finally pear/pink pepper; add alcohol, cap, shake 1 min, label/date. Macerate 4 weeks dark/cool, shake daily week 1 then weekly; rest 48h, filter if cloudy, bottle/spray. Safety: patch-test inner elbow, wait 24-48h, stop if red/itchy; obey supplier/IFRA maxima (dilute more if any exceeds); flammable—keep from flame, eyes, children, broken skin.

Character count: 920 (limit 1000). Concentrate check:
4.0 + 3.0 + 2.0 + 1.5 + 1.5 + 1.5 + 1.0 + 0.5 = 15.0g;
15.0g + 85.0g alcohol = 100.0g total (15% EDP).

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/kp-out python3 main.py
cat /tmp/kp-out/entry.txt
```

`main.py` writes the entry text to `entry.txt` in the directory named
by `MAKEFUN_OUTPUT_DIR`, or `/output` when the variable is unset,
creating the directory if needed.
