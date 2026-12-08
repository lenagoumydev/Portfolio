⬅️ [Retour au portfolio](../README.md)

# Topologie 10 — Pare-feu ASA 5505 (INSIDE / DMZ / OUTSIDE)

![Statut](https://img.shields.io/badge/Statut-En%20cours-2C5F8A?style=flat-square)
![Cisco ASA](https://img.shields.io/badge/Cisco%20ASA-2C5F8A?style=flat-square) ![Pare-feu](https://img.shields.io/badge/Pare--feu-2C5F8A?style=flat-square) ![DMZ](https://img.shields.io/badge/DMZ-2C5F8A?style=flat-square) ![Switch L3](https://img.shields.io/badge/Switch%20L3-2C5F8A?style=flat-square)

> Un pare-feu Cisco ASA 5505 sépare trois zones : le réseau interne (INSIDE), une DMZ hébergeant un serveur, et l'extérieur (OUTSIDE) relié à un routeur.

## 💡 À quoi ça sert ?

Elle montre comment un pare-feu **ASA 5505** sépare le réseau en trois zones : INSIDE (postes internes), DMZ (serveur accessible de l'extérieur) et OUTSIDE (Internet). Chaque zone a un niveau de sécurité, et le pare-feu décide quel trafic peut passer de l'une à l'autre.

**Cas d'usage réel :** protéger le réseau interne tout en publiant un serveur (web, mail) vers l'extérieur.

**Notions à retenir :**
- Zones et niveaux de sécurité (`nameif`, `security-level`)
- DMZ
- NAT et listes de contrôle d'accès (ACL)

## 🗺️ Schéma

![Topologie 10](docs/images/topologie.png)

## 🧱 Zones et câblage

| Zone | Équipements | Interface ASA |
|---|---|---|
| **INSIDE** | PC floriant, PC lena, switch 2960-24TT (`Switch0`), switch multicouche 3650-24PS (`Multilayer Switch0`) | `Et0/1` ← core `Gig1/0/24` |
| **DMZ** | Server-PT « DMZ » (`Fa0`) | `Et0/2` |
| **OUTSIDE** | Router0 ISR4331 (`Gig0/0/1`), PC2 (relié à `Gig0/0/0`) | `Et0/0` ↔ `Gig0/0/1` |

Chaîne INSIDE : floriant (`Fa0/1`) et lena (`Fa0/2`) → `Switch0` → `Gig0/1` vers le core `Gig1/0/1` → core `Gig1/0/24` → ASA `Et0/1`.

## 🌐 Adressage et niveaux de sécurité

| Interface ASA | Nom (zone) | Adresse | Niveau de sécurité |
|---|---|---|---|
| `Et0/1` | inside | *à compléter* | *à compléter (100)* |
| `Et0/2` | dmz | *à compléter* | *à compléter (50)* |
| `Et0/0` | outside | *à compléter* | *à compléter (0)* |

## ⚙️ Configuration réalisée

- [ ] Nommage des interfaces et niveaux de sécurité
- [ ] Routage du réseau interne vers l'ASA (core L3)
- [ ] NAT / PAT pour la sortie vers OUTSIDE
- [ ] Règles d'accès (ACL) autorisant OUTSIDE → serveur DMZ
- [ ] Tests : INSIDE → DMZ, INSIDE → OUTSIDE, OUTSIDE → DMZ autorisé, OUTSIDE → INSIDE bloqué

## ✅ Tests et résultats

*À compléter : `ping` entre zones, `show nameif`, `show access-list`, `show nat`.*

> ⚠️ Sur la capture, les liaisons côté OUTSIDE (`Et0/0`, routeur, PC2) sont en rouge, c'est-à-dire non montées. Vérifier l'état des ports avant de documenter les tests.

## 📁 Structure

```
topology-10/
├── README.md
├── topology-10.pkt       # d'origine : « aza 5505.pkt » (séance 3)
└── docs/images/topologie.png
```

## 🧠 Compétences mises en œuvre

`Cisco ASA` `Pare-feu` `DMZ` `NAT` `ACL` `Segmentation réseau`

---

⬅️ [Retour au portfolio](../README.md)
