# WebNote++ 0.4.9-1032 — Bilan avant publication

La version est prête pour une validation sur NAS. La revue porte sur les sources, les mentions fournies, le paquet et des essais fonctionnels dans Chromium avec DSM simulé. Elle ne constitue ni une certification de sécurité ni un avis juridique.

## Sécurité et confidentialité

| Contrôle | Constat |
| --- | --- |
| Exécution | Paquet statique, privilège package, sans démon. Les scripts d’installation ne lancent aucun serveur supplémentaire. |
| Accès DSM | Appels File Station sur la même origine. Aucun mot de passe demandé par WebNote++. Le jeton DSM peut rester dans le stockage de session pour l’actualisation. |
| Changement de compte | Blocage des appels File Station si le compte exposé par DSM change. Le brouillon reste accessible dans l’onglet. Contrôle du profil conservé pour la synchronisation. |
| Historique du navigateur | Nouvelles recherches, fichiers récents et dossiers mémorisés séparés par compte identifiable. Sinon, stockage limité à l’onglet en mode DSM. Les anciennes clés restent sur le poste. |
| Pages HTML | Politique CSP sur les deux pages. Scripts locaux et empreintes des scripts intégrés, connexions limitées à la même origine, aucun objet embarqué, pas de transmission du référent. Les styles intégrés restent permis. |
| Diffusion | Contrôle ciblé des sources pour repérer les identifiants locaux connus, les clés privées et les jetons GitHub usuels. Aucun de ces éléments repéré. Pas de recherche exhaustive de secrets. |

**Attention aux données en clair.** Les brouillons restent accessibles hors ligne après déconnexion. Les copies synchronisées dans `/home/webpad++/sessions/` peuvent contenir des secrets. Le réglage **Inclure les fichiers locaux et les documents sans chemin NAS** est activé par défaut pour conserver le comportement de la v0.4.8. Le désactiver ne supprime pas les anciennes copies. Pour exclure aussi les brouillons de fichiers NAS, désactiver leur conservation sur le NAS. Pour un fichier sensible, désactiver toute synchronisation de session et vérifier également l’historique des versions.

Un navigateur partagé n’assure pas une séparation complète. Les macros enregistrées peuvent contenir du texte saisi et figurer dans les préférences exportées. Utiliser un profil de navigateur distinct par personne. Si DSM ne fournit aucun nom de compte, le contrôle du changement de compte par nom n’est pas disponible.

## Licences

La distribution existante annonce la GPL version 3. Le texte complet est désormais à la racine des sources et dans le paquet. Les mentions d’origine sont conservées. La liste figure dans `web/NOTICES.txt`.

| Composant | Justificatif livré |
| --- | --- |
| Traductions adaptées de Notepad++ | GPL v3, fichier LICENSE-NOTEPADPP.txt et révision indiquée par les versions précédentes |
| CodeMirror 5.58.3, modes et thème | MIT, LICENSE-CODEMIRROR.txt et mentions dans les fichiers |
| TypeScript 5.8.3 | Apache 2.0, texte et mentions tierces dans vendor/formatter |
| PostCSS 8.5.6 | MIT, texte et script de création du module |
| nanoid et picocolors | MIT et ISC, textes inclus |

Publier le ZIP des sources correspondant au SPK dans la même release. Les versions exactes de nanoid et picocolors ne sont pas établies. La provenance de chaque ressource graphique et la correspondance avec toutes les sources amont n’ont pas été vérifiées indépendamment. Aucun audit de maintenance des dépendances n’a été réalisé.

## Interface et essais

Le choix explicite de langue garde la priorité. Un navigateur anglophone passe automatiquement en anglais au premier démarrage. Les autres navigateurs conservent le français par défaut. Les langues allemande, espagnole et italienne restent disponibles sans nouvelle validation.

Tests Node et Chromium effectués avec DSM simulé sur les sessions, la recherche, File Station, les fenêtres, les titres, le thème, la reconnexion, les préférences FR/EN, le changement de compte et les exclusions. Des textes de diagnostic ou des erreurs rares peuvent encore apparaître en français. Les tests historiques des versions antérieures à la 0.4.2 ne font pas partie de cette validation.

## Derniers essais sur un NAS de test

1. Enregistrer les travaux en cours et mettre à jour depuis la 0.4.8. Vérifier la connexion, le clic droit File Station et les deux modes d’ouverture.
2. Sur un fichier jetable, contrôler l’enregistrement avec un compte autorisé et le refus avec un compte en lecture seule.
3. Désactiver les copies locales et saisir un texte témoin dans un nouveau document. Vérifier sa récupération locale après actualisation et son absence des nouvelles copies synchronisées sur un autre appareil.
4. Changer de compte DSM et contrôler la séparation des nouvelles recherches et des sessions. Vérifier la restauration d’un brouillon hors connexion avec le compte initial.
5. Contrôler les fenêtres étroites et les commandes de File Station en français et en anglais.
