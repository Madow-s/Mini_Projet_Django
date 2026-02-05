
## Rapport mini-projet Django

**Par : Madeleine SARR**

Tout d’abord, nous créons l’environnement de travail appelé **TP1DJANGO**. Dans ce dossier, nous démarrons le projet que nous nommons **MonProjet**, puis, dans le fichier `settings.py`, nous modifions la langue de l’application.

Ensuite, nous créons une application appelée **monapp**, dans laquelle nous ajoutons un dossier **templates**. À l’intérieur de ce dossier, nous créons un sous-dossier **monapp** afin d’y placer les fichiers HTML.

### Sous-programmes

Dans le fichier `views.py`, nous créons trois sous-programmes : **accueil**, **apropos** et **contact**, qui retournent respectivement les pages **accueil.html**, **apropos.html** et **contact.html**.

### Les routes

Dans le fichier `urls.py` du dossier **MonProjet**, nous ajoutons les routes permettant d’afficher ces pages HTML.


### Templates

Les pages HTML sont créées dans le dossier **monapp** situé dans le dossier **templates** de l’application **monapp**.
Dans le fichier **base.html**, nous créons le menu en nous inspirant d’un exemple de la documentation **Bootstrap**, en ajoutant le lien Bootstrap dans la balise appropriée, ainsi qu’un pied de page (footer).

Nous ajoutons ensuite le chemin vers le dossier **templates** dans le fichier `settings.py`, sans quoi les pages ne s’afficheraient pas.

Puis, nous créons les trois autres templates qui héritent de **base.html**.

**accueil.html** contient une phrase de bienvenue ;
**apropos.html** affiche une image suivie des informations du site ;
**contact.html** présente un formulaire de contact.

Le fichier **style.css** est placé dans le dossier **css**, tandis que l’image est placée dans le dossier **images**. Les dossiers **css** et **images** sont situés dans **static/monapp**. Pour les utiliser, nous chargeons le module **static** dans le fichier **base.html**.


### Ajout du CSS

Enfin, nous appliquons le fichier **style.css** aux pages et ajoutons un style personnalisé au menu de navigation.

