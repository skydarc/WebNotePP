WebNote++ 0.4.11-1034 · Version de test
Dans Enregistrer sur le NAS, cliquez sur un partage puis sur les sous-dossiers. Cliquez sur NAS pour revenir aux partages. La saisie directe reste disponible.
Glissez les onglets dans leur panneau avec le bouton gauche. Échap annule le déplacement.

WebNote++ 0.4.10-1033 · Version de test
Enregistrez vos documents avant la mise à jour et actualisez le bureau DSM.
Enregistrer sous transmet un fichier nommé et demande à DSM de signaler les doublons. L’alerte affiche le chemin demandé et permet de le corriger.
Déplacez un onglet en le déposant sur la moitié gauche ou droite d’un autre onglet du même panneau. Chaque panneau conserve son ordre dans la session.

WebNote++ 0.4.9-1032 · Préparation à la diffusion
Enregistrez les documents ouverts avant de mettre à jour le paquet, puis actualisez DSM.
Les préférences de langue explicites sont conservées. Sans choix enregistré, un navigateur anglophone démarre en anglais.
Dans Paramètres → Préférences → Sessions, décochez l’inclusion des fichiers locaux pour limiter les prochaines copies aux documents du NAS. Les anciennes copies restent en place.
Les anciens historiques locaux de recherche, fichiers récents et chemins ne sont plus relus en mode DSM. Leur contenu reste dans le navigateur.
Le changement de compte détecté suspend les accès DSM dans l’onglet initial. Conservez vos brouillons, fermez la fenêtre et relancez depuis le nouveau compte.

WebNote++ 0.4.8-1031 · Interface compacte
Après la mise à jour, recharger le bureau DSM et rouvrir WebNote++.
Le titre de la fenêtre indique le document actif. Un astérisque signale les modifications non enregistrées.
Le bouton lune ou soleil se trouve en fin de barre d’outils. L’état DSM apparaît à droite des menus. Sur une fenêtre étroite, survoler DSM pour lire le détail. La synchronisation de session ne remplace pas l’enregistrement du fichier.

WebNote++ 0.4.7-1030 · Fenêtres DSM
Après mise à jour, recharger le bureau DSM. Dans Paramètres → Préférences → Intégration DSM, choisir Une fenêtre dans DSM. Chaque nouvelle fenêtre demande une instance DSM distincte. Pour ouvrir plusieurs fenêtres, décocher la réutilisation. DSM gère les commandes et la présentation des tâches dans sa barre. Sans prise en charge du lancement natif, une fenêtre intégrée de secours avec sa propre barre de titre prend le relais.
Le raccourci passe par start.html. Un lien direct vers index.html ouvre l’éditeur dans le navigateur. Le mode onglet reste le choix par défaut.
Construction avec sh BUILD.sh. Tests avec node tests/test_v042.cjs, node tests/test_v043.cjs et python tests/test_v046.py puis python tests/test_v047.py (Playwright, variable CHROMIUM pour préciser le chemin). Les tests simulent les services et le bureau DSM. Valider sur NAS la barre des tâches et les commandes natives.

Le menu contextuel reste actif par défaut. Le double-clic est désactivé par défaut et limité aux fichiers texte et code reconnus. La priorité dépend des autres applications installées dans DSM. L’association à un utilisateur dépend du nom transmis par le bureau DSM. Les réglages sont inclus dans la synchronisation et l’export des préférences. La géométrie reste locale.

Fichier → Sessions récentes → Gérer les sessions…
Une ouverture vierge conserve la dernière session non vide. Le rafraîchissement garde la copie locale. Les documents déjà ouverts restent intacts et les doublons sont détachés de leur chemin. Restaurer ne modifie pas le NAS source. Pour recréer un fichier supprimé, utiliser Enregistrer sous (NAS).
Préférences → Sessions règle la synchronisation, le nom du navigateur, les brouillons, la restauration au démarrage et la conservation. Le nom est propre à ce navigateur. Les copies incluent les fichiers locaux et peuvent contenir des secrets en clair dans /home/webpad++/sessions/. Les fichiers internes de /home/webpad++ sont exclus.
Chaque navigateur nettoie ses sessions au démarrage, avec une grâce de 24 h et conservation de la plus récente. Historique de session limité à 200 entrées, distinct des versions manuelles. Les dernières frappes peuvent rester locales si le navigateur est fermé avant la fin de la synchronisation. Une coupure prolongée peut faire perdre des états intermédiaires.
Préférences → Coloration active le surlignage du mot entier sélectionné, sensible à la casse. Ctrl+F et Ctrl+H reprennent une sélection sur une seule ligne.
WebNote++ v0.2.3 — SPK universel DSM 7.1+. Code source correspondant, GPL-3.0 avec ressources Notepad++ (voir LICENSE, upstream-notepadpp-icons et web/NOTICES.txt). CodeMirror MIT. Construire via ./BUILD.sh. Le paquet utilise les droits File Station de la session DSM, sans privilège root. Nouveau : menu contextuel fichiers/dossiers, création, renommage, suppression confirmée, copie de chemin, actualisation. Suppression des partages racine interdite. Nouveau document enregistré sur NAS par défaut. Tester avec fichiers sans importance ; suppression selon politique DSM. Tests via tests/test_inline.py et tests/test_context.py (API simulée).

0.1.5 : 32 icônes SVG, états dynamiques, caractères invisibles, guides d’indentation, liste des documents. Fonctions non implémentées restent désactivées.

Version 0.1.5 : vues gauche/droite et haut/bas, onglets contextuels,
clonage de documents avec historique partagé, macros locales au navigateur,
éditeur hexadécimal (ouverture binaire, modification, insertion, suppression,
recherche, offset, annulation et inspection numérique). Limite de 5 Mio par fichier.
Macros : enregistrements d'opérations d'édition relatives, pas un portage des macros
Scintilla ni un moteur de scripts. Carte, liste des fonctions et langage personnalisé
sont des implémentations simplifiées. Surveillance par interrogation toutes les 15 s.
Tests Chromium hors DSM via HTML inline et API File Station simulée. DSM réel à valider.

Version 0.1.6 : URL stable index.html, CSS/JS et dictionnaires versionnés,
interface FR/EN/DE/ES/IT (Paramètres > Préférences), changement sans rechargement,
préférence mémorisée dans le navigateur, menu Outils > Éditeur hexadécimal,
icône Remplacer modernisée. Traductions dans web/locales/ ; messages DSM et
boîtes natives du navigateur peuvent dépendre de leur propre langue.
Test : python tests/test_languages.py.

Version 0.1.7 : fenêtre commune Rechercher / Remplacer, quatre onglets,
historique, modes normal/étendu/regex JavaScript, casse, mots entiers,
bouclage, sélection, comptage, résultats cliquables, remplacements dans les
documents ouverts (confirmation et sauvegarde manuelle), marques et signets.
Recherche NAS en lecture seule : 200 fichiers, 20 Mio, 200 dossiers,
500 résultats affichés, 50 000 correspondances maximum. Les fichiers binaires
sont ignorés. Pas de remplacement des fichiers fermés, ni recherche par projet,
ni transparence de la fenêtre. La syntaxe regex JavaScript peut différer de Boost.
Tests : python tests/test_search.py et tests/test_context.py (API DSM simulée).

Version 0.1.8 : recherche flottante non modale, déplaçable, opacité 72 % hors focus ; trois icônes de fichier avec réserve transparente autour des symboles.

Version 0.1.9 : Paramètres > Préférences : transparence de la palette de recherche réglable de 0 à 60 %, défaut 28 % (opacité 72 %), aperçu, réinitialisation et mémorisation locale.

Version 0.1.10 : une flèche par tabulation dans les deux vues ; Outils > Formater le code, aperçu réel, profils par langage, indentation automatique, sélection ou document, annulation en une opération. Moteurs embarqués : TypeScript 5.8.3 (Apache-2.0) pour JavaScript, PostCSS 8.5.6 (MIT) pour CSS ; JSON et HTML : formateurs locaux. Chargement des moteurs JS/CSS à la demande. Aucun CDN. Formatage limité à 512 Kio, pas de césure selon longueur maximale de ligne. HTML : espaces de texte et zones brutes préservés par défaut ; séparation des blocs et formatage des scripts/styles optionnels, à contrôler dans l’aperçu. Pas de prise en charge PHP, Python, C++ à ce stade. Ne sauvegarde pas le document automatiquement. Test : python tests/test_format.py (moteurs intégrés directement dans Chromium, pas de DSM réel).

Version 0.1.11 : panneaux latéraux à onglets, redimensionnables, mémorisés dans le navigateur. À gauche Explorateur et Liste des documents ; à droite Carte du document (canvas virtualisé, tokens colorisés, repère de zone visible, navigation clic/glisser) et Liste des fonctions (arbre, filtre, tri, navigation). Analyse heuristique, non exhaustive, bornée à 25 000 lignes, 1 Mio de texte et 5 000 symboles. Pas de déplacement libre des panneaux entre les zones. Tests Chromium : tests/test_docks.py.

Version 0.1.12 : restauration des onglets NAS après rafraîchissement dans le même onglet du navigateur (sessionStorage : chemins et état des vues uniquement, aucun contenu ni identifiant). Réouverture via File Station après authentification, fichiers absents signalés, aucun enregistrement automatique. Les modifications non enregistrées et les documents locaux ne sont pas restaurés. Test Chromium : tests/test_workspace_inline.py (stockage et API simulés).

Version 0.1.13 : restauration locale des copies de travail (textes, octets, nouveaux documents, état modifié, encodage, vues et curseurs), même après expiration de la session DSM. Session du même onglet : sessionStorage et, si quota dépassé, IndexedDB avec dernier point de sauvegarde confirmé. Aucun identifiant DSM stocké, aucune écriture automatique sur le NAS. Le contenu local demeure lisible dans cet onglet après déconnexion : fermer les documents ou effacer les données du site sur un poste partagé. Les copies IndexedDB orphelines sont purgées au prochain lancement après 7 jours. Avertissement de fermeture si la sauvegarde locale de modifications n’est pas confirmée. La copie de travail n’est pas relue automatiquement sur le NAS ; une sauvegarde ultérieure demande confirmation de remplacement. Ne garantit pas la récupération après suppression du stockage, fermeture définitive de l’onglet ou panne avant la fin du point de sauvegarde. Historique d’annulation non restauré. Tests : tests/test_workspace_inline.py.

Version 0.1.14 : Enregistrer et Tout enregistrer restent accessibles hors connexion pour les documents concernés. Alerte explicite si destination inaccessible ou écriture refusée, sans effacer le brouillon. Possibilité de télécharger une copie ou de se reconnecter ; aucun remplacement automatique. SynoToken mémorisé séparément dans sessionStorage (même onglet, jamais dans les brouillons), revérifié par File Station au démarrage, supprimé en cas de rejet de session. Aucun mot de passe ni SID stocké. Après mise à niveau, une première connexion peut être nécessaire pour récupérer le jeton. Tests simulés : tests/test_session_save.py.

Version 0.1.15 : docking générique des panneaux à gauche, droite, haut, bas ou flottants dans la page. Déplacement par glisser ou menu de la barre de titre, double-clic pour détacher/réancrer, dimensions et disposition mémorisées, réinitialisation via Paramètres. Commutateur de documents : colonnes Nom et Ext., tri, sélection multiple et commandes de fermeture/enregistrement. Panneau de résultats commun aux recherches multiples : regroupement par fichier, lignes et surlignage, double-clic pour navigation, filtre et historique en mémoire (10 recherches maximum, plafond de 24 millions de caractères, 500 occurrences affichées par recherche). Résultats obsolètes refusés. Aucun remplacement sur disque ni nouvelle permission DSM. Les panneaux flottants restent dans le navigateur, pas de fenêtres système séparées.

Version 0.1.16 : aperçu du panneau sous le curseur durant le glissement, clic droit sur le titre pour ancrer/détacher (sans bouton double flèche), icône du commutateur redessinée. Commutateur à droite par défaut pour les nouvelles dispositions.

Version 0.2.0 : huit menus et préférences restructurés. Pas de plein écran ou mode post-it. Réglages par catégorie, restauration des brouillons toujours active, suppression toujours confirmée. Langages CodeMirror supplémentaires (coloration, pas compilation). Encodages : tables dérivées des codecs Python, lecture et écriture strictes, conservation du fichier original tant que le document n’est pas modifié ; certaines séquences multioctets alternatives sont réencodées de manière canonique après modification. Réinterprétation uniquement sur un document non modifié. ANSI désigne Windows-1252. Les fonctions SHA nécessitent HTTPS/Web Crypto. MD5, SHA-1 et CRC32 sont des sommes de contrôle, pas des garanties de sécurité. Panneau de dossier de travail distinct de l’explorateur général. Historique de modification limité aux positions de modifications de la session ; repliement par niveau basé sur l’indentation. Les fonctions propres à Windows, les projets multiples, les plugins DLL, l’édition des macros natives, le tail automatique des logs et certains encodages rares (notamment GB18030) ne sont pas inclus.

Version 0.2.1 : gestion des documents en tableau (nom, chemin, type, octets), tri des colonnes et des onglets, sélection multiple et commandes groupées. Menu Documents > Trier par à un seul niveau. Outils : formatage et assistance, éditeur hexadécimal, conversion Base64 et calcul d’empreintes séparés.

Version 0.2.2 : alignement commun des menus, gouttière fixe pour les coches, raccourcis et flèches de sous-menu alignés à droite, marges homogènes des menus contextuels. URL inchangée.

Version 0.2.3 : menus compacts, taille de police interface/menus (10–16 px, 12 px par défaut), symboles spéciaux indépendants et marques de retour automatique, navigation et déplacement des onglets, cinq couleurs conservées dans la session de travail.

v0.4.0-1022 — Comparaison et espace personnel DSM (bêta)
- Outils > Comparer les documents : deux documents texte ouverts, comparaison par lignes, surbrillance intraligne des zones modifiées, fusion par bloc. Options espaces et casse. Au-delà de 2 millions de cellules LCS, le bloc restant est présenté comme un bloc étendu ; limite 2 Mio cumulés et 6 000 lignes affichées. Les opérations de fusion modifient seulement le brouillon, pas le fichier NAS.
- Outils > Comparer avec la version enregistrée : comparaison avec le fichier actuel du NAS en lecture seule.
- /home/webpad++/config et /home/webpad++/history créés sous le compte DSM connecté si le partage home est accessible. Aucune élévation de privilèges.
- Paramètres > Historique des versions : activation explicite par utilisateur. Avant chaque remplacement d’un fichier NAS existant, copie exacte des octets précédents (sans doublons consécutifs). Si l’archivage actif échoue, l'enregistrement est bloqué. Maximum 100 versions par chemin, sans suppression automatique. Limite de 5 Mio par fichier. Les renommages/déplacements ne migrent pas l’historique.
- Affichage > Historique des versions : panneau dockable ; ouvrir, comparer (texte), restaurer dans le brouillon ou supprimer une version. L’enregistrement est toujours manuel. Si une ancienne version ne peut être reproduite exactement en texte, restauration possible en hexadécimal.
- Paramètres > Synchroniser les préférences : import NAS vers navigateur ou export navigateur vers NAS, avec vérification de changement distant. Option automatique d'envoi des modifications locales toutes les 60 s après appairage explicite ; les changements distants sont signalés pour choix manuel. Configuration : /home/webpad++/config/preferences.json. Import/export JSON également disponibles. Pas de synchronisation des brouillons, fichiers récents, historique des recherches, identifiants ou jetons.
- File Station ne fournit pas de verrou transactionnel : les vérifications avant écriture réduisent les conflits mais ne garantissent pas une écriture atomique face à une modification simultanée externe.
- Tests Chromium : tests/test_v040.py (comparaison aléatoire, fusion, copies binaires, échec d'archive, synchronisation et conflit simulé), tests/test_v023.py et tests/test_session_save.py. Validation sur DSM réel nécessaire. Traduction des commandes principales dans les cinq langues ; certains nouveaux messages restent en français.

v0.4.1-1023 — Menus et préférences unifiées
- Paramètres : Préférences, Synchroniser/Importer/Exporter les préférences, Réinitialiser la disposition des fenêtres. Thème dans Préférences > Mode sombre (bouton de thème toujours disponible).
- Édition > Conversion des fins de ligne : Unix LF, Windows CRLF, Mac ancien CR ; coche du format actif.
- Affichage : familles de commandes et sous-menus Navigation/Déplacement/Couleurs des onglets. Pas de défilement dans les dimensions normales ; défilement de secours si la fenêtre devient trop petite.
- Préférences > Historique des versions : activation et nombre maximal (10/20/50/100/200/500). Aucune purge automatique ; à la limite, l'archivage d'une nouvelle version est bloqué et l'original n'est pas écrasé. Les copies binaires existantes ne sont pas modifiées.
- Préférences > Synchronisation : activation de l'envoi automatique après appairage par la commande de synchronisation. Paramètres privés dans /home/webpad++/preferences.json ; pas de stockage des identifiants, jetons ou brouillons dans ce fichier.
- Migration v0.4.0 : lecture des deux anciens fichiers, fusion dans le nouveau fichier, relecture de vérification avant suppression des anciens paramètres. Si la suppression échoue, les anciens fichiers sont laissés en place et ignorés. Le répertoire history et ses fichiers de versions sont conservés. Si le partage home existe mais que la configuration ne peut pas être vérifiée, le remplacement d'un fichier NAS est bloqué par précaution ; sans partage home, fonctionnement sans historique. Les réglages de l'historique sont ceux du NAS, et non d'un navigateur non synchronisé.
- Le navigateur garde son cache local et son appairage. L'activation de l'auto-synchronisation se fait dans les préférences, puis la première synchronisation est manuelle. L'import JSON en ligne peut appliquer les réglages de l'historique ; hors connexion, la politique NAS reste inchangée.
- Tests Chromium avec File Station simulé : test_v041.py (migration, conservation des archives, conversion EOL, menus sans défilement à 420–768 px), test_v040.py (comparaison, sauvegarde, synchronisation), test_v023.py et test_v022.py (symboles, onglets, menus).
