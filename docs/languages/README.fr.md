# Module trackball TB3222

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · [Deutsch](README.de.md) · **Français** · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Polski](README.pl.md)

Module de détection pour trackball destiné aux claviers ZMK, équipé du **PixArt PAW3222LU-TJDU**. Le dépôt contient la documentation d’intégration, le pilote Zephyr/ZMK et les empreintes PCB permettant de monter le module assemblé sur une carte hôte.

![Dimensions et interface du module](../../docs/images/TB3222-interface.svg)

- **Carte** de 17 × 17 mm, coins R1, épaisseur 1.0 mm. Quatre trous Ø1.5 mm pour vis M1.4, espacés de 11 × 11 mm.
- **Alimentation et logique** à 3.3 V.
- **Raccordement** par demi-trous métallisés, FPC à 6 contacts au pas de 0.5 mm ou fils soudés aux demi-trous.
- **Optique** avec perçages pour la lentille d’origine associée au capteur. Le diamètre de la bille, la référence de lentille, la hauteur optique et le support restent à définir.

## Brochage et montage

Face capteur visible, FPC en bas. Les contacts FPC de gauche à droite sont **1 SDIO, 2 NCS, 3 MOTION, 4 SCLK, 5 GND, 6 VCC**. Les deux rangées latérales vont de haut en bas, VCC → GND → SCLK → MOTION → NCS → SDIO, au pas de 2.54 mm. NCS et MOTION sont actifs à l’état bas, SDIO est bidirectionnel. Le connecteur FPC à verrou basculant reçoit une nappe de 0.3 mm avec contacts sur le dessous. Couper l’alimentation et vérifier la continuité. Fixer mécaniquement le module.

## Bibliothèques et empreintes PCB

La [bibliothèque EasyEDA Professional](../../hardware/easyeda/TB3222_Module_Library.elibz2) contient 4 composants, 2 symboles et 4 empreintes associées. Après importation, rechercher **TB3222** dans la bibliothèque locale. Dans KiCad, ajouter [la bibliothèque de symboles](../../hardware/kicad/TB3222.kicad_sym) et nommer la bibliothèque d’empreintes **TB3222**.

| Variante | KiCad | EasyEDA Professional | Pastilles | NPTH | Ouverture |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

La pastille 1 est carrée (1.8 × 1.8 mm), les autres oblongues (2.2 × 1.6 mm). La version **A** conserve le centre de la carte hôte et prévoit trois lumières pour les pions de la lentille. **B / LensSlot** réunit les dégagements de la lentille, des composants passifs supérieurs et du FPC dans une seule ouverture. La variante M1.4/FPC est mécanique, avec un connecteur FPC câblé séparément.

## ZMK et documentation

Ajouter un commit vérifié au manifeste west sous `zmk-driver-tb3222`. Activer SPI, GPIO, INPUT, ZMK Pointing et `CONFIG_PAW3222`. Configurer SDIO bidirectionnel et le transfert d’événements si le module est sur la partie périphérique d’un clavier séparé. Les exemples suivront les essais sur clavier réel.

Le [guide technique](GUIDE.fr.md) explique interface, cotes, montage, import des bibliothèques, ouvertures A/B, ZMK, provenance du pilote et validation. Logiciel, documentation originale et bibliothèques CAO sous [Apache-2.0](../../LICENSE). Attributions dans [NOTICE](../../NOTICE).
