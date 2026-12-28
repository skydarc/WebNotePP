# WebNote++ 0.4.11-1034

Le test Node 24 `node tests/test_0411.mjs` utilise les fonctions de l’application avec des éléments d’interface et un NAS simulés. Il vérifie la navigation dans les dossiers, les requêtes multipart, la reprise après erreur et le réordonnancement des onglets.

## Vérifications à faire dans Firefox sous Linux

1. Vérifier la version 0.4.11 dans la barre d’état. Ouvrir trois documents et déplacer le premier vers la droite du troisième. Vérifier l’ordre après actualisation avec des documents enregistrés.
2. Vérifier qu’Échap annule le déplacement et que la croix ferme toujours le bon document.
3. Depuis un nouveau document, ouvrir Enregistrer sur le NAS. Cliquer sur NAS, un partage puis un dossier. Vérifier le champ destination et le bouton de remontée.
4. Enregistrer un nouveau nom et vérifier le contenu depuis File Station. Refaire le test sous Safari sur DSM 7.4.1 Update 2 pour le cas 418.
