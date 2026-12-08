⬅️ [Retour au portfolio](../README.md)

# Topologie 6 — 3 VLANs et serveur DHCP

![Statut](https://img.shields.io/badge/Statut-En%20cours-2C5F8A?style=flat-square)
![Cisco IOS](https://img.shields.io/badge/Cisco%20IOS-2C5F8A?style=flat-square) ![VLAN](https://img.shields.io/badge/VLAN-2C5F8A?style=flat-square) ![DHCP](https://img.shields.io/badge/DHCP-2C5F8A?style=flat-square)

> Segmentation d'un réseau en 3 VLANs (Marketing, Direction, Services) avec un serveur DHCP centralisé et un routeur ISR4331.

## 💡 À quoi ça sert ?

Elle regroupe trois départements (Marketing, Direction, Services) dans des VLANs séparés, avec un serveur DHCP central qui donne leur adresse aux postes. Un seul routeur ISR4331 relie les VLANs entre eux.

**Cas d'usage réel :** petite structure qui veut séparer ses services et centraliser l'attribution des adresses IP.

**Notions à retenir :**
- Segmentation par VLAN
- Serveur DHCP centralisé et relais DHCP
- Routage inter-VLAN par le routeur

## 🗺️ Schéma

![Topologie 6](docs/images/topologie.png)

## 🧱 Équipements et câblage

| Équipement | Modèle | Port | Relié à | VLAN |
|---|---|---|---|---|
| PC0 | PC-PT | Fa0 | Switch0 `Fa0/1` | Marketing (20) |
| PC1 | PC-PT | Fa0 | Switch0 `Fa0/2` | Direction (30) |
| Laptop0 | Laptop-PT | Fa0 | Switch0 `Fa0/3` | *à compléter* |
| Server DHCP | Server-PT | Fa0 | Switch0 `Fa0/20` | Services (40) |
| Switch0 | Cisco 2960-24TT | `Gig0/1` | Router0 `Gig0/0/1` | lien vers le routeur |
| Router0 | Cisco ISR4331 | `Gig0/0/1` | Switch0 `Gig0/1` | passerelle des VLANs |

## 🌐 VLANs

| VLAN | Nom | Sous-réseau | Passerelle |
|---|---|---|---|
| 20 | Marketing | *à compléter* | *à compléter* |
| 30 | Direction | *à compléter* | *à compléter* |
| 40 | Services | *à compléter* | *à compléter* |

## ⚙️ Configuration réalisée

- [ ] Création des VLANs 20, 30, 40 sur le switch
- [ ] Ports access (`Fa0/1`, `Fa0/2`, `Fa0/3`, `Fa0/20`) et trunk `Gig0/1`
- [ ] Sous-interfaces du routeur sur `Gig0/0/1` (un seul lien pour 3 VLANs)
- [ ] Serveur DHCP dans le VLAN 40 + relais DHCP (`ip helper-address`) sur les VLANs clients
- [ ] Tests : les postes obtiennent une adresse et communiquent entre VLANs

## ✅ Tests et résultats

*À compléter : captures des `ping`, de `show vlan brief` et de `show ip interface brief`.*

## 📁 Structure

```
topology-6/
├── README.md
├── topology-6.pkt        # fichier Packet Tracer
└── docs/images/topologie.png
```

## 🧠 Compétences mises en œuvre

`Cisco IOS` `VLAN` `DHCP`

---

⬅️ [Retour au portfolio](../README.md)
