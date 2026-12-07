⬅️ [Retour au portfolio](../README.md)

# Topologie 8 — Switch L2, routeur et serveur

![Statut](https://img.shields.io/badge/Statut-En%20cours-2C5F8A?style=flat-square)
![Cisco IOS](https://img.shields.io/badge/Cisco%20IOS-2C5F8A?style=flat-square) ![VLAN](https://img.shields.io/badge/VLAN-2C5F8A?style=flat-square)

> Réseau compact : un switch 2960 (Switch-L2) relié à un routeur ISR4331, avec deux PC et un serveur.

## 🗺️ Schéma

![Topologie 8](docs/images/topologie.png)

## 🧱 Équipements et câblage

| Équipement | Modèle | Port | Relié à |
|---|---|---|---|
| PC0 | PC-PT | Fa0 | Switch-L2 `Fa0/1` |
| PC1 | PC-PT | Fa0 | Switch-L2 `Fa0/10` |
| Server0 | Server-PT | Fa0 | Switch-L2 `Fa0/24` |
| Switch-L2 | Cisco 2960-24TT | `Gig0/1` | Router0 `Gig0/0/1` |
| Router0 | Cisco ISR4331 | `Gig0/0/1` | Switch-L2 `Gig0/1` |

## 🌐 VLANs et adressage

| VLAN | Nom | Sous-réseau | Passerelle | Ports |
|---|---|---|---|---|
| *à compléter* | | | | `Fa0/1` |
| *à compléter* | | | | `Fa0/10` |
| *à compléter* | | | | `Fa0/24` (serveur) |

## ⚙️ Configuration réalisée

- [ ] VLANs et ports access
- [ ] Trunk `Gig0/1` vers le routeur et sous-interfaces
- [ ] Rôle du serveur (DHCP, DNS, web…) : *à compléter*
- [ ] Tests de connectivité

## ✅ Tests et résultats

*À compléter : captures des `ping` et des commandes de vérification.*

## 📁 Structure

```
topology-8/
├── README.md
├── topology-8.pkt
└── docs/images/topologie.png
```

## 🧠 Compétences mises en œuvre

`Cisco IOS` `VLAN`

---

⬅️ [Retour au portfolio](../README.md)
