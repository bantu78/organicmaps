# Source complémentaire — collecte Overture pour StreetFinder

Date de déclenchement : 6 décembre 2026  
Périmètre : enveloppe de recherche Brazzaville `15.10,-4.40,15.45,-4.10`  
Objectif : obtenir un jeu de segments routiers additionnel, sans fusion automatique avec OSM ni avec le registre officiel des 104 rues.

## Précautions d'interprétation

- L'enveloppe est une bbox de collecte, pas une limite administrative.
- Overture Transportation conserve ses identifiants GERS, versions, noms et objets `sources[]`.
- Overture peut intégrer des données OpenStreetMap : une correspondance OSM/Overture ne sera donc pas considérée comme une double preuve indépendante.
- Les noms et géométries supplémentaires seront des candidats de découverte uniquement.
- Le rapprochement final doit conserver l'identifiant source, la provenance et un statut de revue distinct.
- La limite légale Poto-Poto demeure 9,32 km² selon la loi 11-2011 ; le masque OSM 16357198 n'est pas promu en limite légale.

## Exécution

Le workflow `Brazzaville Street Finder checks` exécute le collecteur Overture via le client officiel et publie un artefact séparé. Les résultats seront évalués sur :
1. succès de la collecte et version de la release ;
2. nombre de segments et de noms ;
3. couverture géographique de l'enveloppe ;
4. champs de provenance et présence de sources OSM ;
5. éventuelles correspondances candidates aux 40 entrées sans géométrie OSM.

Aucune géométrie ne sera automatiquement validée ou publiée à l'issue de cette collecte.
