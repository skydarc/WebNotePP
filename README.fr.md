# WebNote++

[English](README.md) · [Télécharger le paquet DSM](https://github.com/skydarc/WebNotePP/releases/download/v0.4.11/WebNotePP_0.4.11-1034_noarch.spk) · [Historique des versions](README_FR.txt)

Modifiez vos fichiers texte et votre code directement sur un NAS Synology, sans Docker. Dans File Station, faites un clic droit sur un fichier puis choisissez **Ouvrir avec WebNote++**. L’éditeur utilise les droits de votre compte DSM.

![Éditeur JavaScript avec explorateur et liste des fonctions](docs/screenshots/editor-fr.png)

## Installation

1. Téléchargez le [paquet WebNote++ 0.4.11](https://github.com/skydarc/WebNotePP/releases/download/v0.4.11/WebNotePP_0.4.11-1034_noarch.spk) et vérifiez son [empreinte SHA-256](downloads/SHA256SUMS).
2. Dans DSM, ouvrez le **Centre de paquets → Installation manuelle** et sélectionnez le SPK. Vérifiez les informations avant de valider.
3. Actualisez le bureau DSM et ouvrez WebNote++. Dans **Paramètres → Préférences → Intégration DSM**, choisissez une fenêtre DSM ou un onglet du navigateur.

Le paquet noarch déclare DSM 7.1-42661 comme version minimale. L’intégration à File Station peut varier selon la version de DSM. Faites un premier essai sur une copie. Pour signaler un problème, indiquez votre modèle de NAS, la version exacte de DSM et le navigateur. Masquez les informations personnelles dans les captures et journaux.

## Fonctions

- Recherche dans les documents ouverts, surlignage des occurrences et panneaux ancrables.
- Comparaison de documents, édition hexadécimale et macros.
- Historique des versions et reprise d’une session synchronisée depuis un autre appareil avec le même compte DSM.

**Avant de manipuler des fichiers sensibles**, vérifiez les options dans Préférences → Sessions. Les brouillons du navigateur et les copies synchronisées peuvent contenir des données en clair, y compris celles de fichiers locaux. Les préférences, l’historique et les sessions utilisent le dossier personnel `/home/webpad++/` lorsqu’il est disponible. La synchronisation de session ne remplace ni l’enregistrement du fichier ni une sauvegarde indépendante.

## Aperçu

Captures réalisées avec des fichiers de démonstration et une session DSM simulée.

### Recherche dans les fichiers ouverts en thème sombre

![Recherche dans les fichiers ouverts en thème sombre](docs/screenshots/search-fr.png)

### Comparaison de deux versions d’un fichier JSON

![Comparaison de deux versions d’un fichier JSON](docs/screenshots/compare-fr.png)

## Développement

Sous Linux avec GNU tar, gzip et md5sum, lancez `sh BUILD.sh` à la racine du dépôt. Le SPK est créé dans le dossier courant. Les [instructions de test](README.md#build-and-test) précisent les dépendances.

Projet indépendant de Synology et de Notepad++. Distribution sous [GPL v3](LICENSE). Consultez les [crédits et licences des composants](web/NOTICES.txt).

[Contrôles avant diffusion](WebNotePP_0.4.11_controles.md) · [Confidentialité en anglais](SECURITY.md)

Dans Préférences → Sessions, décochez **Inclure les fichiers locaux et les documents sans chemin NAS** pour les exclure des prochaines copies sur le NAS. La récupération locale reste active.
