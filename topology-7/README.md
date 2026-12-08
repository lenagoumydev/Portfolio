⬅️ [Retour au portfolio](../README.md)

# Topologie 7 — Routage inter-VLAN sur switch multicouche (L3)

![Statut](https://img.shields.io/badge/Statut-En%20cours-2C5F8A?style=flat-square)
![Cisco IOS](https://img.shields.io/badge/Cisco%20IOS-2C5F8A?style=flat-square) ![VLAN](https://img.shields.io/badge/VLAN-2C5F8A?style=flat-square) ![Switch L3](https://img.shields.io/badge/Switch%20L3-2C5F8A?style=flat-square) ![Inter-VLAN](https://img.shields.io/badge/Routage%20inter--VLAN-2C5F8A?style=flat-square)

> Un switch core de niveau 3 assure le routage entre les VLANs des départements, à la place du routeur. Deux routeurs ISR4331 sont raccordés au core.

## 💡 À quoi ça sert ?

Elle sert à faire le routage entre VLANs **dans le switch core (L3)** plutôt que dans le routeur. Le trafic entre départements reste dans le cœur du réseau, ce qui évite l'aller-retour vers le routeur et supporte mieux la montée en charge. Les routeurs ne servent plus qu'à la sortie du réseau.

**Cas d'usage réel :** réseaux d'entreprise où beaucoup de trafic circule entre départements.

**Notions à retenir :**
- Switch multicouche et interfaces SVI
- `ip routing`
- Architecture cœur / accès

## 📋 Consignes

**Créer une topologie avec :**

- un switch de niveau 2 par département (Marketing, Accounts, Direction) ;
- deux machines par département, branchées au switch L2 ;
- un switch core (L3) branché aux switches L2 et aux routeurs 1 et 2.

**Objectif :** faire fonctionner le routage inter-VLAN via le switch L3 et non via le routeur.

## 🎯 Objectif et principe

Dans les topologies précédentes (1, 4, 6, 8), le routage entre VLANs passait par le routeur (*router-on-a-stick*). Ici, c'est le **switch multicouche 3650** qui route : chaque VLAN dispose d'une interface virtuelle **SVI** (`interface vlan X`) portant l'adresse de passerelle, et le routage IP est activé avec `ip routing`. Le trafic entre départements reste donc dans le core, sans aller-retour vers un routeur.

Les routeurs 1 et 2 (`Active_router` et `Standby_router`) sont raccordés au core par des liens routés ou trunk *(à préciser)*. Ils servent de sortie du réseau.

## 🗺️ Schéma

![Topologie 7](docs/images/topologie.png)

## 🧱 Équipements et câblage

| Équipement | Modèle | Port | Relié à |
|---|---|---|---|
| Active_router (routeur 1) | ISR4331 | `Gig0/0/0` | Core `Gig1/0/24` |
| Standby_router (routeur 2) | ISR4331 | `Gig0/0/0` | Core `Gig1/0/23` |
| Switch core (L3) | Cisco 3650 | `Gig1/0/1` | Switch *accounts* `Gig0/1` |
| | | `Gig1/0/2` | Switch_direction `Gig0/1` |
| | | `Gig1/0/3` | Switch du 3ᵉ département (Marketing) `Gig0/1` |
| Switch accounts (L2) | 2960-24TT | `Fa0/1`, `Fa0/2` | thomas, brice |
| Switch_direction (L2) | 2960-24TT | `Fa0/1`, `Fa0/2` | marion, fred |
| Switch Marketing (L2) | 2960-24TT | `Fa0/1`, `Fa0/2` | mathieu, adam |

## 🌐 VLANs et adressage

| Département | VLAN | Postes | Sous-réseau | SVI (passerelle) sur le core |
|---|---|---|---|---|
| Accounts | *à compléter* | thomas, brice | *à compléter* | *à compléter* |
| Direction | *à compléter* | marion, fred | *à compléter* | *à compléter* |
| Marketing | *à compléter* | mathieu, adam | *à compléter* | *à compléter* |

## ⚙️ Configuration à réaliser / réalisée

- [ ] VLANs créés sur le core (ou propagés par VTP) et sur les switches L2
- [ ] Ports access `Fa0/1` et `Fa0/2` de chaque switch L2 dans le VLAN du département
- [ ] Trunks 802.1Q du core vers les trois switches L2
- [ ] `ip routing` activé sur le core et une SVI par VLAN
- [ ] Liaisons du core vers les routeurs 1 et 2 (`Gig1/0/24` et `Gig1/0/23`)
- [ ] Rôle des deux routeurs (route par défaut, redondance éventuelle) *(à préciser)*

## ✅ Tests et résultats

À réaliser et à documenter avec des captures :

- `ping` entre deux postes de départements différents (ex. thomas → marion) : réussi, sans passer par un routeur
- `show ip route` et `show ip interface brief` sur le core : réseaux des SVI présents
- `traceroute` entre deux VLANs : un seul saut, la SVI du core

## 📁 Structure

```
topology-7/
├── README.md
├── topology-7.pkt        # fichier Packet Tracer
└── docs/images/topologie.png
```

## 🧠 Compétences mises en œuvre

`Cisco IOS` `VLAN` `Trunk 802.1Q` `Switch L3 / SVI` `Routage inter-VLAN`

---

⬅️ [Retour au portfolio](../README.md)
