⬅️ [Retour au portfolio](../README.md)

# Topologie 11 — Router-on-a-stick, DHCP et serveur Web

![Statut](https://img.shields.io/badge/Statut-En%20cours-2C5F8A?style=flat-square)
![Cisco IOS](https://img.shields.io/badge/Cisco%20IOS-2C5F8A?style=flat-square) ![VLAN](https://img.shields.io/badge/VLAN-2C5F8A?style=flat-square) ![DHCP](https://img.shields.io/badge/DHCP-2C5F8A?style=flat-square)

> Un switch 2960 relié à un routeur ISR4331 par un seul lien, avec trois postes (dont un poste « Stagiaire »), un serveur DHCP et un serveur Web.

## 💡 À quoi ça sert ?

Elle illustre un réseau d'entreprise simple : trois postes (dont un poste « Stagiaire »), un serveur DHCP pour les adresses et un serveur Web, tous reliés à un switch et routés par un seul routeur. Elle sert à vérifier que les postes obtiennent une adresse et accèdent au service web.

**Cas d'usage réel :** petit site avec services internes (intranet, DHCP) derrière un routeur.

**Notions à retenir :**
- Router-on-a-stick
- Serveur DHCP et serveur Web
- Tests d'accès aux services

## 🗺️ Schéma

![Topologie 11](docs/images/topologie.png)

## 🧱 Équipements et câblage

| Équipement | Modèle | Port | Relié à |
|---|---|---|---|
| PC0, PC1, Stagiaire | PC-PT | Fa0 | Switch0 `Fa0/1`, `Fa0/2`, `Fa0/10` *(association exacte à vérifier)* |
| Web Server | Server-PT | Fa0 | Switch0 `Fa0/23` |
| DHCP Server | Server-PT | Fa0 | Switch0 `Fa0/24` |
| Switch0 | Cisco 2960-24TT | `Gig0/1` | Router0 `Gig0/0/1` |
| Router0 | Cisco ISR4331 | `Gig0/0/1` | Switch0 `Gig0/1` |

## 🌐 VLANs et adressage

*À compléter : VLANs des postes et des serveurs, sous-réseaux, passerelles, plage DHCP.*

## ⚙️ Configuration réalisée

- [ ] VLANs et ports access
- [ ] Trunk `Gig0/1` et sous-interfaces du routeur (router-on-a-stick)
- [ ] Serveur DHCP et relais DHCP sur le routeur
- [ ] Serveur Web accessible depuis les VLANs clients

## ✅ Tests et résultats

*À compléter : obtention d'adresse DHCP, accès web depuis un poste, `ping` inter-VLAN.*

## 📁 Structure

```
topology-11/
├── README.md
├── topology-11.pkt       # à ajouter : « router on a stick v1.pkt »
└── docs/images/topologie.png
```

## 🧠 Compétences mises en œuvre

`Cisco IOS` `VLAN` `Router-on-a-stick` `DHCP`

---

⬅️ [Retour au portfolio](../README.md)
