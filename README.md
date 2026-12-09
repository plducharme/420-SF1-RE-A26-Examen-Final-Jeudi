# 420-SF1-RE Automne 2026 - Examen Final - Partie Pratique

# Documentation Permise
- Vous avez droit à toute la documentation y compris les notes de cours et le dépôt du cours :
[Dépôt du code](https://github.com/plducharme/420-SF1-RE-A26)
- Toutes IAs sont strictement interdites
  - Ceci inclus l'AI Google Gemini des recherches web.

# Instructions
- Inscrire votre prénom, nom et nom d'usager Github dans le fichier ``tresor.py``
- Seulement les ordinateurs du CEGEP peuvent être utilisés
- Ne pas oublier de faire vos "commit and push"
  - Vous pouvez les faire au fur et à mesure
  - À l'heure limite de l'examen, le serveur n'acceptera plus les "push"

# Configuration de PyCharm (obligatoire avant de commencer)

## 1. Désactiver la complétion « inline » (suggestions de lignes complètes)
PyCharm peut suggérer des lignes de code complètes en gris pendant que vous tapez. Ces suggestions sont générées par un
modèle d'IA et sont **interdites** pendant l'examen.

1. Ouvrir les paramètres : ``File`` → ``Settings`` (Windows : ``Ctrl+Alt+S``, macOS : ``Cmd+,``)
2. Aller dans ``Editor`` → ``General`` → ``Code Completion`` → ``Inline``
   - Sur une version plus ancienne de PyCharm : ``Editor`` → ``General`` → ``Inline Completion``
   - Astuce : tapez ``inline`` dans la barre de recherche en haut à gauche des paramètres
3. **Décocher** ``Enable inline completion using language models``
   - Sur une version plus ancienne : décocher ``Enable local Full Line completion suggestions``
     (et ``Enable cloud completion suggestions`` si présent)
4. Cliquer sur ``Apply`` puis ``OK``
5. Vérification : en tapant du code, aucune suggestion de ligne complète en gris ne doit apparaître.

> La complétion standard (la liste qui propose les noms de variables et de méthodes) est permise et reste active.

## 2. Activer la vérification PEP 8
La PEP 8 fait partie de la correction. Assurez-vous que PyCharm vous avertit des erreurs de style.

1. Ouvrir les paramètres : ``File`` → ``Settings`` (Windows : ``Ctrl+Alt+S``)
2. Aller dans ``Editor`` → ``Inspections`` → ``Python``
   - Astuce : tapez ``PEP 8`` dans la barre de recherche
3. **Cocher** les deux inspections suivantes :
   - ``PEP 8 coding style violation``
   - ``PEP 8 naming convention violation``
4. Pour chacune, changer la ``Severity`` pour ``Weak Warning`` (afin que les erreurs soient soulignées et plus visibles)
5. Cliquer sur ``Apply`` puis ``OK``
6. Vérification : l'icône en haut à droite de l'éditeur affiche le nombre d'avertissements. Corrigez-les avant votre
   dernier « commit and push ».

   
## Contexte
Un dragon un peu désorganisé vous demande de l'aider à faire l'inventaire de son trésor. Il vous décrit son trésor
sous forme d'un message où chaque objet est séparé par un espace, par exemple : ``Or rubis or Diamant épée or rubis``

Le fichier ``tresor.py`` contient déjà un dictionnaire ``VALEURS`` qui donne la valeur (en pièces) de chaque type d'objet
connu. **Vous ne devez pas modifier ce dictionnaire.**

## Implémentation
On vous demande de :
1) (4 pts) Écrire une fonction ``compter_objets(message)`` qui :
   - remplacer le ``pass`` par votre implémentation
   - reçoit une chaîne message en paramètre
   - utilise obligatoirement split() pour découper le message en objets, le caractère espace est utilisé pour séparer les objets
   - convertit chaque objet en minuscules (``Or`` et ``or`` sont le même objet)
   - construit et retourne un dictionnaire dont :
     - les clés sont les noms des objets (en minuscules),
     - les valeurs sont le nombre de fois que l'objet apparaît dans le message.
   - Exemple : ``"Or rubis or"`` retourne ``{"or": 2, "rubis": 1}``

2) (4 pts) Écrire une fonction ``calculer_valeur(inventaire)`` qui :
   - remplacer le ``pass`` par votre implémentation
   - reçoit en paramètre le dictionnaire retourné par ``compter_objets()``
   - calcule et retourne la valeur totale du trésor en utilisant le dictionnaire ``VALEURS`` :
     - pour chaque objet : valeur de l'objet × quantité
     - un objet qui n'est **pas** dans ``VALEURS`` vaut 1 pièce
   - Exemple : ``{"or": 2, "épée": 1}`` vaut ``2 × 50 + 1 × 1 = 101``

3) (4 pts) Écrire une fonction ``statistiques_inventaire(inventaire)`` qui :
   - remplacer le ``pass`` par votre implémentation
   - reçoit en paramètre le dictionnaire retourné par ``compter_objets()``
   - Doit retourner, dans cet ordre :
     - le nombre total d'objets (somme de toutes les quantités),
     - le nombre d'objets différents,
     - le nom de l'objet le plus fréquent
       - en cas d'égalité, c'est l'objet apparu en premier dans le message qui est retourné
   - Si l'inventaire est vide, la fonction retourne ``(0, 0, "")``

4) (4 pts) Écrire une fonction ``afficher_resultats()`` qui :
   - remplacer le ``pass`` par votre implémentation
   - reçoit en paramètres :
     - l'inventaire (le dictionnaire),
     - la valeur totale du trésor,
     - le nombre total d'objets,
     - le nombre d'objets différents,
     - l'objet le plus fréquent,
   - et qui se charge d’afficher le tout proprement à l’écran.
     - Chaque objet de l'inventaire doit être affiché sur sa propre ligne avec sa quantité

5) (4 pts) Dans le programme principal :
   - demander à l’utilisateur de saisir la description du trésor,
   - appeler les fonctions ``compter_objets(message)``, ``calculer_valeur(inventaire)``, ``statistiques_inventaire(inventaire)``
     et utiliser les retours de celles-ci pour appeler ``afficher_resultats()``.


## Barême et correction
- 4 points pour chacun des 5 items
- Respect des conventions de nommage
- Respect des PEP-008


## Tests Optionnels
Pour vous aider, j'ai ajouté des tests unitaires dans le fichier ``tresor_test.py``. Vous pouvez exécuter ce module et
vous voir si les trois premières méthodes fonctionnent correctement. PyCharm vous affichera une vue dans le bas qui indiquera si les tests
ont réussi ou échoué. Vous n'êtes pas obligé de les utiliser.
