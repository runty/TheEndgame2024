# Endgame — RP2040-Zero Choc V2, nice!nano Choc V2 and nice!nano + Cirque

A 36-key [Endgame](https://github.com/OldMan6955/TheEndgame2024) repository with three builds. All three PCBs take Kailh Choc V2 (and Choc V1) hot-swap switches. Use the files for one build together; the PCBs, cases and firmware are not interchangeable.

| Build | Hardware and battery | PCB and matching case | Firmware and build notes |
| --- | --- | --- | --- |
| **RP2040-Zero Choc V2** (wired) | Waveshare RP2040-Zero, USB-C wired, original Endgame PCB outline and mounting | [JLCPCB Gerber ZIP](001%20PCB/GERBER/CHOC%20V1%20V2/TheEndgame2024_Choc_V1_V2_JLCPCB.zip) · [KiCad project](001%20PCB/KICAD/SILKSCREEN%20KICAD/) · [original case STEP](002%20CASE/TheENDGAME2024_CASE001.step) · Choc V2 plates: [3-D print](001%20PCB/PLATE%20CHOC%20V2/3D%20PRINT/), [1.2 mm FR-4/metal](001%20PCB/PLATE%20CHOC%20V2/) | [ZMK firmware](003%20FIRMWARE/zmk-endgame-rp2040-zero/) (sample keymap) · upstream [Vial UF2](003%20FIRMWARE/vial/endgame_vial.uf2) / [QMK config](003%20FIRMWARE/qmk-config-endgame/) · [Choc V1/V2 notes](docs/choc-v1-v2.md) |
| **nice!nano Choc V2** (wireless) | nice!nano v2, directly soldered 401730 LiPo (target ≤200 mAh), two axial resistors, WS2812B-V6 status LED | [223 × 96.11 mm Gerbers](001%20PCB/GERBER/NICE%20NANO%20WIRELESS/TheEndgame2024_NiceNano_223mm_THT_JLCPCB.zip) · [KiCad project](001%20PCB/KICAD/NICE%20NANO%20WIRELESS/) · [case (standard or clear LED logo) and tray](002%20CASE/NICE%20NANO%20WIRELESS/) | [ZMK firmware](003%20FIRMWARE/zmk-endgame-nice-nano/) · [build notes](docs/nice-nano-wireless.md) · [case notes](docs/nice-nano-case.md) |
| **nice!nano Choc V2 + Cirque** (wireless, touchpad) | nice!nano v2 plus a 40 mm Cirque TM040040 touchpad (curved overlay) between the thumbs; 401730 LiPo under the pad; JLCPCB-assembled SMD parts and FFC connector | [239 × 96.11 mm Gerbers + BOM/CPL](001%20PCB/GERBER/NICE%20NANO%20CIRQUE/) · [KiCad project](001%20PCB/KICAD/NICE%20NANO%20CIRQUE/) · [case, tray and pad carrier](002%20CASE/NICE%20NANO%20CIRQUE/) | [ZMK firmware](003%20FIRMWARE/zmk-endgame-nice-nano-cirque/) · [build notes](docs/nice-nano-cirque.md) |

**Case fit warning for nice!nano:** this PCB is 4 mm wider than the original and requires the matching **231 mm-wide nice!nano case** linked above. It does **not** fit the original Endgame case. Use the nice!nano-specific case files and plates.

The nice!nano version is **4 mm wider than the original PCB**. Each key half moves outward 2 mm, giving the inner keys more clearance from the controller while preserving the original outer borders. The controller, battery opening, and LED remain on the board's centreline. Its matching case retains the original height and sloped profile. The case has a relieved USB opening, and its inner thumb and top inner alpha opening edges match the original case; see the [thumb repair comparison](002%20CASE/NICE%20NANO%20WIRELESS/thumb-roof-repair-preview.png).

**Prototype status:** the RP2040-Zero Choc V2 board has been built, and all 36 keys work; keycap clearance on assembled hardware is unchecked. The nice!nano build has documented digital design, manufacturing-file, and CAD checks and has reached user assembly testing, with LED operation reported; the latest case repair, clear LED logo case, and printed thumb caps still need physical validation. Full system qualification and JLCPCB upload-preview verification remain incomplete. See the [2026-10-15 update](docs/updates-2026-10-15.md).

**nice!nano + Cirque (digital design, untested):** each half moves a further 8 mm outward (239 mm PCB, 247 mm case, same height) to fit the touchpad with its curved overlay and a 4 mm margin to the keycaps. The status LED moves to the right thumb gap. See the [nice!nano + Cirque notes](docs/nice-nano-cirque.md).

**RP2040-Zero Choc V2 PCB, top**

![RP2040-Zero Choc V2 PCB, top](001%20PCB/GERBER/CHOC%20V1%20V2/top-preview.png)

**nice!nano Choc V2 PCB, front**

![nice!nano Choc V2 PCB, front](001%20PCB/GERBER/NICE%20NANO%20WIRELESS/front-preview.png)

**nice!nano Choc V2 + Cirque PCB, top**

![nice!nano Choc V2 + Cirque PCB, top](001%20PCB/GERBER/NICE%20NANO%20CIRQUE/top-preview.png)

## Snap-on travel bottom covers

These lightweight covers clip onto the case ends to keep exposed hot-swap sockets and solder joints from catching on bag fabric. Choose the STL for your case.

| Case | Printable STL | Estimated PETG |
| --- | --- | --- |
| Wired RP2040-Zero, original or Rev A aluminum | [RP2040-Zero cover](002%20CASE/TRAVEL%20BOTTOM%20COVERS/Endgame_Travel_Cover_RP2040_Zero.stl) | 29.2 g |
| Standard nice!nano | [nice!nano cover](002%20CASE/TRAVEL%20BOTTOM%20COVERS/Endgame_Travel_Cover_NiceNano.stl) | 29.6 g |
| nice!nano with Cirque touchpad | [Cirque cover](002%20CASE/TRAVEL%20BOTTOM%20COVERS/Endgame_Travel_Cover_NiceNano_Cirque.stl) | 31.6 g |

Print smooth side down, clips up, in PETG at 0.20 mm layers with supports off. All three passed CAD clearance checks and sliced successfully. Physical clip fit still needs a first print. [Preview, bed dimensions and fitting instructions](002%20CASE/TRAVEL%20BOTTOM%20COVERS/README.md)

## RP2040-Zero Choc V2 downloads

The original wired Endgame PCB with Choc V2 hot-swap support added (Choc V1 still fits). It keeps the original outline, mounting holes, controller position and 1.6 mm thickness, so it fits the original case.

| File | Download |
| --- | --- |
| JLCPCB manufacturing package | [Gerber ZIP](001%20PCB/GERBER/CHOC%20V1%20V2/TheEndgame2024_Choc_V1_V2_JLCPCB.zip) · [top](001%20PCB/GERBER/CHOC%20V1%20V2/top-preview.png) and [bottom](001%20PCB/GERBER/CHOC%20V1%20V2/bottom-preview.png) previews |
| Case | [Original case STEP](002%20CASE/TheENDGAME2024_CASE001.step) |
| Optional Choc V2 switch plates | [3-D print (recommended, test-fitted)](001%20PCB/PLATE%20CHOC%20V2/3D%20PRINT/) · [1.2 mm FR-4/metal](001%20PCB/PLATE%20CHOC%20V2/) · [notes](docs/choc-v1-v2.md#choc-v2-switch-plates) |
| Editable KiCad project | [SILKSCREEN KiCad project](001%20PCB/KICAD/SILKSCREEN%20KICAD/) (the released variant) |
| ZMK firmware (sample keymap) | [UF2](003%20FIRMWARE/zmk-endgame-rp2040-zero/firmware/endgame-rp2040-zero.uf2) · [settings reset UF2](003%20FIRMWARE/zmk-endgame-rp2040-zero/firmware/endgame-rp2040-zero-settings-reset.uf2) · [ZMK config and flashing notes](003%20FIRMWARE/zmk-endgame-rp2040-zero/) |
| Upstream QMK/Vial firmware | [Vial UF2](003%20FIRMWARE/vial/endgame_vial.uf2) · [QMK config](003%20FIRMWARE/qmk-config-endgame/); the key matrix is unchanged |
| Build details | [Compatibility, ordering, validation and prototype notes](docs/choc-v1-v2.md) |

Order **2 layers, 1.6 mm FR-4, 1 oz copper**, approximately **219 × 96.1 mm** (use the outline in the ZIP). Confirm the preview shows all 36 relief slots and 36 large centre holes. The older `SILKSCREEN GERBER` and `COPPER GERBER` folders are upstream Choc V1-only archives.

Prototype tips: the RP2040-Zero's 5V and GND pads are 0.84 mm apart, so check for a solder bridge before plugging in. If a whole column is dead, check continuity from its GP pin to the column socket tab; each column crosses to the front through a via beside its top-row switch.

## nice!nano downloads

Use the PCB, case, and firmware from this table together.

| File | Download |
| --- | --- |
| JLCPCB manufacturing package | [223 mm through-hole-resistor Gerber ZIP](001%20PCB/GERBER/NICE%20NANO%20WIRELESS/TheEndgame2024_NiceNano_223mm_THT_JLCPCB.zip) |
| Widened case (single filament) | [STL](002%20CASE/NICE%20NANO%20WIRELESS/TheENDGAME2024_NICE_NANO_CASE.stl) · [STEP](002%20CASE/NICE%20NANO%20WIRELESS/TheENDGAME2024_NICE_NANO_CASE.step) |
| Widened case with clear LED logo (two filaments) | [Bambu 3MF, two parts](002%20CASE/NICE%20NANO%20WIRELESS/LED%20LOGO/TheENDGAME2024_NICE_NANO_CASE_LED_LOGO.3mf) · body [STL](002%20CASE/NICE%20NANO%20WIRELESS/LED%20LOGO/TheENDGAME2024_NICE_NANO_CASE_LED_LOGO_BODY.stl)/[STEP](002%20CASE/NICE%20NANO%20WIRELESS/LED%20LOGO/TheENDGAME2024_NICE_NANO_CASE_LED_LOGO_BODY.step) · clear logo [STL](002%20CASE/NICE%20NANO%20WIRELESS/LED%20LOGO/TheENDGAME2024_NICE_NANO_CASE_LED_LOGO_CLEAR.stl)/[STEP](002%20CASE/NICE%20NANO%20WIRELESS/LED%20LOGO/TheENDGAME2024_NICE_NANO_CASE_LED_LOGO_CLEAR.step) · [preview](002%20CASE/NICE%20NANO%20WIRELESS/LED%20LOGO/led-logo-preview.png) · [notes](docs/nice-nano-case.md#optional-clear-led-logo-two-filament-print) |
| Removable battery tray with solder relief | [STL](002%20CASE/NICE%20NANO%20WIRELESS/TheENDGAME2024_NICE_NANO_BATTERY_TRAY.stl) · [STEP](002%20CASE/NICE%20NANO%20WIRELESS/TheENDGAME2024_NICE_NANO_BATTERY_TRAY.step) |
| Optional Choc V2 switch plates | [3-D print (recommended)](001%20PCB/PLATE%20CHOC%20V2/NICE%20NANO%20WIRELESS/3D%20PRINT/) · [1.2 mm FR-4/metal](001%20PCB/PLATE%20CHOC%20V2/NICE%20NANO%20WIRELESS/) · [notes](docs/nice-nano-case.md#choc-v2-switch-plates) |
| Editable KiCad project | [PCB](001%20PCB/KICAD/NICE%20NANO%20WIRELESS/TheEndgame2024_NiceNano.kicad_pcb) · [schematic](001%20PCB/KICAD/NICE%20NANO%20WIRELESS/TheEndgame2024_NiceNano.kicad_sch) · [project and local libraries](001%20PCB/KICAD/NICE%20NANO%20WIRELESS/) |
| nice!nano ZMK firmware (sample QWERTY keymap) | [UF2](003%20FIRMWARE/zmk-endgame-nice-nano/firmware/endgame-nice-nano-v2.uf2) · [ZMK source](003%20FIRMWARE/zmk-endgame-nice-nano/) |
| Build details | [Full BOM and assembly notes](docs/nice-nano-wireless.md) · [electrical](docs/nice-nano-electrical.md) · [case](docs/nice-nano-case.md) · [firmware](docs/nice-nano-firmware.md) |

## nice!nano JLCPCB order settings

| Setting | Value |
| --- | --- |
| Dimensions to enter | **223.00 × 96.11 mm** |
| Layers | **2** |
| Material | **FR-4** |
| Board thickness | **1.6 mm** |
| Copper weight | **1 oz** |

The measured Gerber outline is **223.000032 × 96.106067 mm**. Upload the ZIP intact: it contains the seven board layers, separate plated/non-plated drill files, and the Gerber job file. The **22 × 35 mm battery opening** is included as an internal routed contour. If dimensions need to be entered manually, use the rounded values above and check the board outline and battery opening in the preview.

## nice!nano fit and clearance

| Feature | Current design |
| --- | --- |
| Key field | 36 Choc V1/V2 hot-swap positions; each half moved outward 2 mm |
| Outer left/right 1U cap borders | **2.00 mm**, matching the original PCB with 17.5 × 16.5 mm caps |
| Keycap-to-controller clearance | **2.16 mm minimum** to the conservative 18 × 33 mm nice!nano envelope in CAD |
| Printed case width | **231 mm**, with the original overall height retained |
| USB opening | **15 mm wide**; lower side ledges removed; rear lip bevel adds 0.6 mm headroom while keeping at least 1.25 mm roof |
| Inner thumb and alpha edges | Original roof and opening edges restored beside the inner thumbs and top inner keys; existing switch plates retain 0.2 mm vertical clearance |
| Battery opening | **22 × 35 mm**, with 1 mm corner radii |
| Battery allowance checked | **18.5 × 33 × 5 mm** complete-pack envelope |

A centred **17 × 30 mm** battery leaves **2.5 mm on each side of the PCB opening**. The larger checked pack envelope leaves **1.75 mm per side and 1.0 mm at each end**, with **0.15 mm above the 5 mm-thick envelope** inside the case after the planned 0.2 mm support allowance. The actual wrapped battery and its lead exit still need measurement.

All 36 nominal **17.5 × 16.5 mm Chicago Steno 1U keycap envelopes** clear the case throughout a full-height CAD sweep, with a **0.70 mm minimum gap**, the same as the original case. Choc V2 requires **MX-stem** keycaps. The separate [thumb-cap package](006%20KEYCAPS/CHOC%20V2%20THUMBS/) includes larger-cap CAD checks; actual print tolerances and physical fit remain untested.

See the [measured layout and centreline](docs/validation/nice-nano-pcb/outer-key-symmetry.png), [keycap clearance comparison](docs/validation/nice-nano-case/cs-clearance.png), and [case preview](002%20CASE/NICE%20NANO%20WIRELESS/case-and-tray-preview.png).

The battery tray now includes an open center notch and corner relief for the underside resistor solder joints, following assembly feedback. Its screw mounts and the full planned battery support area are retained. See the [tray comparison](002%20CASE/NICE%20NANO%20WIRELESS/battery-tray-solder-clearance.png) and [case notes](docs/nice-nano-case.md).

## nice!nano electronics and assembly

- **nice!nano v2:** mount on short soldered posts, with USB facing the upper edge. Follow the [assembly-height limits](docs/nice-nano-case.md); standard sockets have not been qualified for this case.
- **Battery:** generic 401730 single-cell LiPo, target capacity ≤200 mAh. Solder its wires directly to **J1: pad 1 B+, pad 2 B−**. No JST connector is used. SW38 remains the physical battery disconnect.
- **Resistors:** R1 **330 Ω** and R2 **100 kΩ**, ordinary **¼ W axial through-hole** parts. Use nominal 6.3 × 2.5 mm bodies at **10.16 mm lead pitch**, mounted flat on the PCB's top side. The case accommodates bodies up to 6.5 × 2.5 mm; installation and lead-trimming limits are in the [BOM](docs/nice-nano-wireless.md#parts-and-assembly).
- **Status LED:** one **Worldsemi WS2812B-V6**, powered through nice!nano v2 switched VCC. With the standard case, a translucent case roof acts as the diffuser; the [clear LED logo case](docs/nice-nano-case.md#optional-clear-led-logo-two-filament-print) shows it through a transparent logo instead. The firmware adapts [zmk-rgbled-widget](https://github.com/caksoylar/zmk-rgbled-widget) for brief battery and Bluetooth/USB status flashes, then switches LED power off. See [LED meanings and limits](docs/nice-nano-firmware.md#status-indications).
- **Other parts:** C1 remains a **100 nF 0603 capacitor**, and the matrix retains **36 SOD-123 diodes and 36 Choc hot-swap sockets**. This is a hot-swap switch design; the original optional direct-solder switch pattern is not retained.

The [full parts list](docs/nice-nano-wireless.md#parts-and-assembly) includes controller posts, inserts, tray screws, feet, battery-fit assumptions, and charging requirements. Firmware is **ZMK for nice!nano v2**; the original wired QMK/Vial firmware does not apply to this revision.

## nice!nano verification

- **KiCad ERC, DRC, and schematic parity:** zero reported violations or unconnected items under the recorded rules. [ERC](docs/validation/nice-nano-schematic/erc.json) · [DRC](docs/validation/nice-nano-pcb/drc.json)
- **Independent Gerber parsing:** seven board layers, **226 plated and 148 non-plated holes/slots**, both contours closed, and drill registration checked against the PCB source. [Report](docs/validation/nice-nano-pcb/gerbers.json)
- **Mechanical checks:** mirrored key placement, preserved outer borders, centred electronics, valid single-solid STEP parts, watertight STL files, and component/keycap clearance checks. [Spacing](docs/validation/nice-nano-pcb/spacing.json) · [case](docs/validation/nice-nano-case/geometry.json)
- **Firmware:** pinned ZMK build and LED encoder host checks pass. The user reports working LED indications; hardware timing, charging, RF, and full keyboard operation remain unqualified. [Build and bring-up notes](docs/nice-nano-firmware.md)

The committed PCB is the authoritative manufacturing source. The scratch PCB generator is not a replacement for the finished routing. The [artifact manifest](docs/validation/nice-nano-artifacts.json) records source and output checksums.

## Choc V2 thumb keycaps

[Printable thumb caps and ordering notes](006%20KEYCAPS/CHOC%20V2%20THUMBS/) include **two separate connected 2 × 3 sets**: sculpted Chicago Steno thumbs and convex thumbs. Each contains **four long (1.5u) and two small (1u) caps**, with MX-style sockets for Choc V2 and removable connecting gates. These keycaps do not fit Choc V1 switches.

The cap envelopes clear the RP2040-Zero (original) and nice!nano cases in CAD. The meshes are verified locally; physical stem fit, print quality and JLC3DP acceptance remain untested. Upload the two files from the keycap folder's `upload` directory, quantity 1 each to try both profiles on one keyboard.

![Connected thumb-cap sets](006%20KEYCAPS/CHOC%20V2%20THUMBS/connected-sets-preview.png)

## Upstream documentation

This repository is based on the [original Endgame project](https://github.com/OldMan6955/TheEndgame2024). The original author's documentation is preserved below.

<details>
<summary>Original upstream README — wired Endgame, parts, credits, and photos</summary>

The following is the original project's documentation. Its controller, firmware, parts lists, manufacturing comments, and physical-test statements refer to the original Choc V1 wired design, not the RP2040-Zero Choc V2 or nice!nano Choc V2 builds above.

<img src="https://github.com/OldMan6955/TheEndgame2024/blob/main/004%20IMAGES/TheEndgameBillboard.jpg" alt="TheEndgameBillboard">





## Who the F... is Alice ##


Inspired by the legendary TGR Alice, the ENDGAME pays homage to a true classic. While it might not claim the top spot for ergonomics, it's design speaks for itself an iconic piece you’ll want to show off, even if it takes a bit of time for your fingers to adjust.

This low profile keyboard is built for high performance typing. Its slightly staggered layout works beautifully for both ergonomic beginners and experienced users. The unique bottomless top mount design makes it incredibly slim, lightweight, and perfect for those on the move.



## Everything You Need, All In One Place ##

Get the entire kit from KeebSupply, a trusted vendor with affordable international shipping. It’s your one stop shop for everything you need highly recommended! [Buy here](https://keeb.supply/products/endgame) 

For an excellent build guide, check out this fantastic resource from KeebSupply. I haven’t had the time to create my own guide (and honestly, I couldn’t top this one). Big thanks to @KeebSupply! [Build Guide and Supplies](https://docs.keeb.supply/endgame/) 



## PARTS LIST PCB ##

- 1x The Endgame PCB             [Gerber Files](https://github.com/OldMan6955/TheEndgame2024/tree/main/001%20PCB) 

There are now two versions of the PCB:
1.	COPPER Version:
In this version, all design elements are on the copper and mask layers. I used this version to create my prototypes. However, this version has longer loading times, and the Gerber files currently don’t work with JLCPCB. (I’d greatly appreciate any help with troubleshooting this issue.)
2.	SILKSCREEN Version:
This version is untested. All design elements have been moved to the silkscreen layer, making it much more performant on less powerful PCs. The Gerber files display correctly on JLCPCB but have not yet been tested.
Please always test the files yourself to rule out potential errors. Thank you!

- 36x Choc v1 Hotswap Sockets    [buy here](https://www.aliexpress.com/item/1005004916925259.html?) 
- 36x Diodes SOD123 / 1N4148W T4 [buy here](https://de.aliexpress.com/item/1005004309686841.html?) 
- 1x Waveshare RP2040 UGLY AF    [buy here](https://de.aliexpress.com/item/1005006354505058.html?) 

or get the better looking thingy, highly recommended

- | 01 | 0xCB Gemini             [buy here](https://keeb.supply/products/0xcb-gemini) |



## PARTS LIST FDM CASE ##

- 4x M3 6mm countersunk          [buy here](https://de.aliexpress.com/item/4001199728978.html) 
- 4x M3 5mm flathead             [buy here](https://de.aliexpress.com/item/1005005069968742.html) 

You can choose either countersunk or flathead screws both work well. Countersunk screws automatically align the PCB, while flathead screws allow you to manually align and adjust as needed.
The hole for the heat inserts is 4mm deep, and the PCB is 1.6mm thick, so 5mm screws are a perfect fit. Just double-check how the screw length is measured, as this can vary.

- 4x M3 D4.6mm L3mm Heatinsert   [buy here](https://de.aliexpress.com/item/4000232858343.html) 
- 12x M3 D6.6mm grommet black     [buy here](https://de.aliexpress.com/item/4000712868621.html) 

You’ll need 4 grommets if you’re aiming for a bit of flex or bounce, but you can use up to 12 depending on your preference. They work perfectly as feet and provide excellent grip on my desk. Alternatively, bumpons are a great option too.

## SWITCHES AND KEYCAPS ##

Switches

I highly recommend the Choc v1 Silent switches, such as [Nocturnal](https://keeb.supply/products/nocturnal-low-profile-switches) or [Twilights](https://keeb.supply/products/twilight-low-profile-switches). If you prefer heavier springs and a bit of tactile feedback but don’t need silence, [Sunset](https://keeb.supply/products/sunset-low-profile-switches) switches are an excellent choice. As for the rest of the Choc v1 lineup, I wouldn’t bother—they’re not worth considering.

Keycaps

My go-to choice is standard [MBK](https://keeb.supply/products/mbk-keycaps) keycaps, but personal preference always plays a role. For your setup, you’ll need:

- 30x 1U keycaps for the alpha keys (or 28x 1U and 2x 1U homing keycaps)
- 4x 1.5U and 2x 1U convex keycaps for the bottom row

Check with your local vendor, they’re in stock almost everywhere these days. A great way to test switches and keycaps is by attending meetups, there might be an active community near you.


## FIRMWARE - QMK AND VIAL ##

The firmware, expertly created by [dreipunkteinsvier](https://github.com/dreipunkteinsvier), is available for download: [Get it here](https://github.com/OldMan6955/TheEndgame2024/tree/main/003%20FIRMWARE) 
Huge thanks to him, I’d have been completely lost without his help!

## DISCLAIMER ##

This keyboard is an open-source project, and all files are provided free of charge for personal use. While these files have been tested and worked for me, they are provided without any guarantees or warranties of any kind.

By using these files, you agree to take full responsibility for verifying their suitability for your needs. Any orders, modifications, or reproductions made based on these files are done at your own risk. I am not liable for any issues, damages, or losses that may arise from the use of these files or the assembly of the keyboard.

Please ensure you carefully review all files and specifications before proceeding. Thank you for understanding!

## RANDOM PEOPLE I KNOW ##

After three years of development and collaboration with contributors from around the world, the ENDGAME is more than just a keyboard it’s the result of a shared journey, a community driven effort that reflects the passion and creativity of everyone involved.

- [Marco "Bob"](https://github.com/GroooveBob) - for answering all my dumb questions 24/7
- [dreipunkteinsvier](https://github.com/dreipunkteinsvier) - firmware and stupid github
- [bubbleology](https://github.com/bubbleology) - inspiration, CAD and emotional support
- [GEIST](https://github.com/GEIGEIGEIST) - can't remember what, but we talked about stuff back in the days RIP
- MY WIFE - for reasons
- and many more

To all who contributed thank you. Enjoy the journey, and have fun exploring what this keyboard can do!

## PICTURES ##

<img src="https://github.com/OldMan6955/TheEndgame2024/blob/main/004%20IMAGES/TheEndgameMood.jpg" alt="TheEndgameMood">
<img src="https://github.com/OldMan6955/TheEndgame2024/blob/main/004%20IMAGES/TheENDGAME%20front.png" alt="TheENDGAME front">
<img src="https://github.com/OldMan6955/TheEndgame2024/blob/main/004%20IMAGES/TheENDGAME%20back.png" alt="TheENDGAME back">


## ONLY FANS ##

While this project is free and open source, I truly appreciate your support. If you'd like to contribute, feel free to leave a tip via Ko-fi to help support future projects. Thank you!

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/T6T218HXN9) 

## SHARE YOUR BUILDS ##

Do you love your ENDGAME? I’d love to see your builds! Join the Discord community to share pictures of your keyboards and chat with fellow enthusiasts.
Just a heads-up: I can’t help with technical issues or soldering nightmares because I’m still learning myself. So, please don’t ask me for help with that!

[![Join My Discord](https://img.shields.io/badge/Join%20Me-On%20Discord-7289da?logo=discord&style=for-the-badge)](https://discord.gg/NQmW8mduXG)

## FINAL WISDOM ##

    "The worst thing that can happen is someone calling me a keyboard designer."
    -OLDMAN6955

</details>
