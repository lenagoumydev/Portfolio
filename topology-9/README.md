⬅️ [Retour au portfolio](../README.md)

# Topologie 9 — Switch L3 et routeurs Active/Standby

![Statut](https://img.shields.io/badge/Statut-En%20cours-2C5F8A?style=flat-square)
![Cisco IOS](https://img.shields.io/badge/Cisco%20IOS-2C5F8A?style=flat-square) ![VLAN](https://img.shields.io/badge/VLAN-2C5F8A?style=flat-square) ![Switch L3](https://img.shields.io/badge/Switch%20L3-2C5F8A?style=flat-square)

> Trois départements (Marketing, IT, Direction) reliés à un switch core multicouche 3650-24PS, lui-même raccordé à deux routeurs ISR4331 : `Active-Router` et `Standby-Router`.

## 💡 À quoi ça sert ?

Elle combine un switch core L3 qui dessert trois départements (Marketing, IT, Direction) et **deux routeurs** (Active et Standby) pour que la sortie du réseau reste disponible si l'un d'eux tombe.

**Cas d'usage réel :** entreprise qui veut un cœur de réseau performant et une sortie vers l'extérieur sans point de défaillance unique.

**Notions à retenir :**
- Architecture cœur / accès
- Redondance de routeurs (Active / Standby)
- Routage inter-VLAN

## 🗺️ Schéma

![Topologie 9](docs/images/topologie.png)

## 🧱 Équipements et câblage

| Équipement | Modèle | Port | Relié à |
|---|---|---|---|
| Switch core (L3) | Cisco 3650-24PS | `Gig1/0/1` | Switch Marketing `Gig0/1` |
| | | `Gig1/0/2` | Switch IT `Gig0/1` |
| | | `Gig1/0/3` | Switch Direction `Gig0/1` |
| | | `Gig1/0/23` | Active-Router `Gig0/0/1` |
| | | `Gig1/0/24` | Standby-Router `Gig0/0/1` |
| Switch Marketing | 2960-24TT | `Fa0/1`, `Fa0/2` | Florian, Lena |
| Switch IT | 2960-24TT | `Fa0/1`, `Fa0/2` | Evan, Mohamed |
| Switch Direction | 2960-24TT | `Fa0/1`, `Fa0/2` | JM-D, Sandy |
| Active-Router / Standby-Router | ISR4331 | `Gig0/0/1` | Core `Gig1/0/23` / `Gig1/0/24` |

*Les ports du core côté routeurs sont lus sur la capture : à vérifier dans le `.pkt`.*

## 🌐 Adressage

| Département | Postes | Adresses | Sous-réseau (déduit) |
|---|---|---|---|
| Marketing | Florian, Lena | `192.168.20.10`, `192.168.20.11` | `192.168.20.0/24` |
| IT | Evan, Mohamed | `192.168.21.10`, `192.168.21.11` | `192.168.21.0/24` |
| Direction | JM-D, Sandy | `192.168.22.3`, `192.168.22.10` | `192.168.22.0/24` |

Numéros de VLAN, passerelles et adresses des routeurs : *à compléter*.

## ⚙️ Configuration réalisée

- [ ] VLANs par département, ports access et trunks vers le core
- [ ] Routage inter-VLAN (SVI sur le core ou sous-interfaces sur les routeurs) *(à préciser)*
- [ ] Redondance entre `Active-Router` et `Standby-Router` (protocole, priorités) *(à préciser)*
- [ ] Test de bascule : arrêt du routeur actif, vérification du relais par le standby

## ✅ Tests et résultats

*À compléter : `ping` entre départements, `show standby brief` ou équivalent, captures de la bascule.*

## 📁 Structure

```
topology-9/
├── README.md
├── topology-9.pkt        # d'origine : « cpt reseau avec un standby router.pkt » (séance 1)
└── docs/images/topologie.png
```

## 🧠 Compétences mises en œuvre

`Cisco IOS` `VLAN` `Switch L3` `Redondance de passerelle`

---

⬅️ [Retour au portfolio](../README.md)
