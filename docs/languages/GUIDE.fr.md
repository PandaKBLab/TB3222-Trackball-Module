# Guide technique TB3222

[English](GUIDE.en.md) · [简体中文](GUIDE.zh-CN.md) · [日本語](GUIDE.ja.md) · [Deutsch](GUIDE.de.md) · **Français** · [Español](GUIDE.es.md) · [Português (Brasil)](GUIDE.pt-BR.md) · [한국어](GUIDE.ko.md) · [Italiano](GUIDE.it.md) · [Русский](GUIDE.ru.md) · [Polski](GUIDE.pl.md)

[README du projet](README.fr.md) · [Données d’interface](../../hardware/interface.json)

## Interface et brochage

Le **PAW3222LU-TJDU** fonctionne à **3.3 V** en alimentation et en logique. Relier les masses. Couper l’alimentation avant de câbler ou de manipuler la nappe. Observer la face capteur, FPC en bas. L’origine est en haut à gauche, X vers la droite et Y vers le bas. La vue arrière est en miroir. Les contacts FPC sont numérotés de 1 à 6 de gauche à droite.

| Broche | Signal | Direction et fonction | Y / mm |
| --- | --- | --- | ---: |
| 1 | SDIO | Données série bidirectionnelles | 14.85 |
| 2 | NCS | Sélection en entrée, active à l’état bas | 12.31 |
| 3 | MOTION | Interruption de mouvement en sortie, active à l’état bas | 9.77 |
| 4 | SCLK | Horloge série en entrée | 7.23 |
| 5 | GND | Masse commune | 4.69 |
| 6 | VCC | Alimentation 3.3 V | 2.15 |

Les demi-trous à X=0 et 17 sont au pas de 2.54 mm. Ordre descendant VCC → GND → SCLK → MOTION → NCS → SDIO. Les deux pastilles d’un même signal partagent le numéro. Le contrôleur pilote NCS et SCLK, reçoit MOTION sur une entrée d’interruption et utilise une seule ligne SDIO bidirectionnelle. Vérifier multiplexage et compatibilité du pilote. Éviter d’alimenter VCC avec deux sources indépendantes.

FPC à 6 contacts, pas 0.5 mm, contacts inférieurs, verrou basculant, nappe de 0.3 mm. Ouvrir le verrou, insérer droit jusqu’en butée puis refermer. Contrôler le sens des contacts et la continuité aux deux extrémités. La couleur du renfort ne définit pas le brochage. La nappe ne porte aucune charge mécanique.

## Dimensions et installation

![Dessin mécanique](../../docs/images/TB3222-interface.svg)

Dimensions en mm. PCB **17 × 17**, coins R1, carte nue **1.0 mm**. Trous Ø1.5 de passage M1.4 aux centres (3,3), (14,3), (3,14), (14,14), entraxe 11 × 11. Perçage nominal des demi-trous Ø0.9144, emprise cuivre du module 1.524 mm. Les pastilles de la carte hôte ont leur propre cote. Hauteur totale, diamètre de bille, référence exacte de lentille, distance de travail et dimensions du support restent à déterminer sur pièces. Les coordonnées ci-dessous sont affichées au millième, les tolérances de fabrication restent à valider. Vérifier référence, pions, hauteur et sens si la lentille change.

| Pion | X | Y | Trou module | Lumière A, largeur × longueur |
| --- | ---: | ---: | ---: | ---: |
| L1 | 4.993 | 11.226 | Ø1.45 | 2.0 × 2.4 |
| L2 | 11.978 | 11.226 | Ø2.00 | 2.5 × 2.9 |
| L3 | 11.978 | 5.816 | Ø1.45 | 2.0 × 2.4 |

Pour le montage vissé, choisir des appuis plans, entretoises isolantes et une longueur de vis adaptée. Vérifier le dégagement des écrous, rondelles et extrémités vis-à-vis des composants et de l’optique. Laisser de la place pour ouvrir le verrou et courber la nappe. Prévoir un dispositif anti-traction pour nappes et fils. Pour souder le module, aligner les broches et pointer les coins opposés. Vérifier masque, cuivre, dégagement arrière et support. Qualifier le pochoir et une éventuelle seconde refusion sur le module assemblé.

## Empreintes et import CAO

| Variante | KiCad | EasyEDA Professional | Pastilles | NPTH hôte | Ouverture |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

Origine au centre du module, fixations à (±5.5, ±5.5). Trous hôte suggérés Ø1.6 NPTH, trous du module Ø1.5. Douze pastilles CMS pour six signaux dans les versions électriques. Pastille 1 carrée **1.8 × 1.8 mm**, 2–6 oblongues **2.2 × 1.6 mm**. Expansion du masque de 0.05 mm et couche de pâte en face avant. La version mécanique M1.4/FPC a zéro pastille électrique, prévoir un connecteur séparé.

- **KiCad 10.0.5.** Enregistrer `hardware/kicad/TB3222.pretty` sous **TB3222** et [TB3222.kicad_sym](../../hardware/kicad/TB3222.kicad_sym) pour les quatre symboles associés. Placer un `.kicad_mod` isolé dans un dossier `.pretty`. Fab indique corps et orientation. Courtyard A 20 × 18 mm, B X=±10 et Y=−9 à +9.5. Contours de découpe fermés dans `Edge.Cuts`.
- **EasyEDA Professional V4.1.93.** Importer la [bibliothèque complète](../../hardware/easyeda/TB3222_Module_Library.elibz2) dans la bibliothèque personnelle et rechercher **TB3222**. Quatre composants, deux symboles, quatre empreintes associées. [Fichiers natifs .efoo 3.0](../../hardware/easyeda) disponibles séparément. L’archive correspond aux [sources anonymisées](../../hardware/easyeda/library-source). Privilégier la bibliothèque complète pour remplacer l’ancienne version à pastilles rectangulaires.

EasyEDA utilise des mils et Y vers le haut. Le générateur effectue la conversion. Conserver origine et échelle. Component Shape et Component Marking indiquent le corps et le repère, les perçages/découpes utilisent les régions de fraisage Multi-Layer. Pour un montage retourné, mettre en miroir le composant avec l’ouverture décentrée. Après modification de [interface.json](../../hardware/interface.json), [régénérer les deux formats](../../tools/generate_footprints.py) et vérifier la géométrie.

## Dégagements sur la carte hôte

![Ouvertures A et B](../../docs/images/TB3222-AB-clearance.svg)

Repère blanc d’origine sur le module : axes du trait **8.90 × 7.30**, trait d’environ 0.10, extérieur proche de 9.00 × 7.40. Centre (8.493, 8.534), soit (−0.007, +0.034) du centre du module. Il indique la position. Le champ optique reste à établir.

**A.** Les trois premières variantes ont trois lumières traversantes verticales non métallisées aux pions L1–L3, jeu radial minimal env. 0.25 mm. Le substrat central reste en place. La sérigraphie 9.10 × 7.50 laisse libres les lumières.

**B / LensSlot.** Usiner les zones superposées en une seule ouverture traversante non métallisée. Elle couvre les trois pions.

| Zone | Plage X | Plage Y | Dimensions |
| --- | --- | --- | --- |
| Lentille | 3.743–13.243 | 4.584–12.484 | 9.50 × 7.90 |
| Composants passifs en haut | 5.550–11.550 | 2.400–5.400 | 6.0 × 3.0 |
| Connecteur FPC | 5.501–11.501 | 12.400–17.400 | 6.0 × 5.0 |

Raccords R0.5, correspondant à une fraise nominale Ø1.0. Zone centrale agrandie d’env. 0.30 par côté. Ouverture FPC prolongée de 0.4 mm au-delà de la projection du bord inférieur. Sérigraphie blanche à 0.30 de l’ouverture, repère du bas dégagé. Trous et pastilles restent en place. Ces ouvertures concernent la carte hôte. Contrôler dépassement des pions, hauteur, diamètre de fraise, accès au verrou et rayon de courbure.

## Intégration ZMK

Ajouter `zmk-driver-tb3222` à la configuration west du clavier, fixé à un commit vérifié. [Module Zephyr](../../zephyr/module.yml), [CMake](../../CMakeLists.txt), [Kconfig](../../Kconfig), [pilote](../../src/paw3222.c) et [liaison devicetree](../../dts/bindings/pixart,paw3222.yaml) utilisent `pixart,paw3222`. Le capteur concerné est le PAW3222LU-TJDU. Gérer les accès aux dépendances privées hors du manifeste.

Activer `CONFIG_ZMK_POINTING` et `CONFIG_PAW3222` avec SPI/GPIO/INPUT. Vérifier `spi-max-frequency` sur la cible (limite de référence amont 2 MHz). Définir `irq-gpios` pour MOTION actif bas. `res-cpi` va de 608 à 4826 par 38, avec 1216 encodable. Mesurer l’effet de `force-awake` sur la consommation. `power-gpios` pilote un éventuel interrupteur externe.

SPI mode 3 à un seul SDIO bidirectionnel. L’amont nRF SPIM mappe MOSI et MISO sur une même GPIO. Vérifier les commutations et signaux avant de relier les sorties. Relier l’entrée Zephyr à `zmk,input-listener` et transférer les événements du périphérique d’un clavier séparé au central. Les processeurs d’entrée ZMK gèrent les axes. La liaison ne déclare pas `invert-x` ou `invert-y`.

Essais avant publication d’exemples : relever clavier/PCB, MCU, câblage, commit ZMK, sens de montage, configuration du pilote, rôle dans le clavier séparé, mouvement, clic, veille/réveil et reconnexion Bluetooth. Pour la consommation, relever alimentation, point de mesure et réglages. [Modules ZMK](https://zmk.dev/docs/features/modules) · [Périphériques de pointage](https://zmk.dev/docs/hardware-integration/pointing)

## Provenance et état des vérifications

Pilote Apache-2.0 issu de [sekigon-gonnoc, commit df65288](https://github.com/sekigon-gonnoc/zmk-driver-paw3222/commit/df652881be2520bde4f64ab6ca35e4c5708f4f9b), dérivé de Zephyr input_paw32xx de Google LLC. Intégration du module/DTS, déplacement d’en-tête, commentaires CPI et dépendances SPI/GPIO/INPUT. Registres, initialisation et événements conservent la logique amont. [NOTICE](../../NOTICE)

Contrôles du **2026-11-05** : cotes et interface, lecture KiCad et SVG, réouverture/associations EasyEDA, géométrie des pastilles/trous/ouvertures et contenu de l’archive. Les 475 enregistrements hors en-tête du PCB du module étaient identiques et les UUID d’empreintes et le symbole à six signaux ont été conservés. [Vérification du paquet](../../tools/check_package.py)

Compilation pour le clavier cible, communication matérielle, ajustage, hauteur optique, suivi et consommation restent à vérifier. Le dépôt diffuse le pilote, les interfaces, symboles et empreintes hôte. Schéma, routage, fabrication, Gerber et nomenclature internes restent non publiés. [Apache-2.0](../../LICENSE)
