# Topologie 7 — Routeurs Active/Standby et switch multicouche

![Statut](https://img.shields.io/badge/Statut-En%20cours-2C5F8A?style=flat-square)
![Cisco IOS](https://img.shields.io/badge/Cisco%20IOS-2C5F8A?style=flat-square) ![HSRP](https://img.shields.io/badge/HSRP-2C5F8A?style=flat-square) ![Switch L3](https://img.shields.io/badge/Switch%20L3-2C5F8A?style=flat-square)

> Redondance de passerelle avec deux routeurs ISR4331 (`Active_router` et `Standby_router`) reliés à un switch multicouche 3650, qui dessert trois switches d'accès.

## 🗺️ Schéma

![Topologie 7](docs/images/topologie.png)

## 🧱 Équipements et câblage

| Équipement | Modèle | Port | Relié à |
|---|---|---|---|
| Active_router | ISR4331 | `Gig0/0/0` | Switch multicouche `Gig1/0/24` |
| Standby_router | ISR4331 | `Gig0/0/0` | Switch multicouche `Gig1/0/23` |
| Switch multicouche | Cisco 3650 | `Gig1/0/1` | Switch *accounts* `Gig0/1` |
| | | `Gig1/0/2` | Switch_direction `Gig0/1` |
| | | `Gig1/0/3` | 3ᵉ switch d'accès `Gig0/1` *(nom à compléter)* |
| Switch accounts | 2960-24TT | `Fa0/1`, `Fa0/2` | thomas, brice |
| Switch_direction | 2960-24TT | `Fa0/1`, `Fa0/2` | marion, fred |
| 3ᵉ switch d'accès | 2960-24TT | `Fa0/1`, `Fa0/2` | mathieu, adam |

## 🌐 VLANs et adressage

| VLAN | Nom | Sous-réseau | Passerelle virtuelle |
|---|---|---|---|
| *à compléter* | accounts | *à compléter* | *à compléter* |
| *à compléter* | direction | *à compléter* | *à compléter* |
| *à compléter* | *3ᵉ service* | *à compléter* | *à compléter* |

## ⚙️ Configuration réalisée

- [ ] VLANs sur le switch multicouche et ports trunk vers les switches d'accès
- [ ] Ports access des switches d'accès
- [ ] Interfaces des deux routeurs et protocole de redondance (priorités, preempt)
- [ ] Test de bascule : arrêt du routeur actif, vérification que le standby prend le relais

## ✅ Tests et résultats

*À compléter : `show standby brief` sur chaque routeur, `ping` continu pendant la bascule.*

## 📁 Structure

```
topology-7/
├── README.md
├── topology-7.pkt
└── docs/images/topologie.png
```

## 🧠 Compétences mises en œuvre

`Cisco IOS` `HSRP` `Switch L3` `VLAN`

---

⬅️ [Retour au portfolio](../README.md)
