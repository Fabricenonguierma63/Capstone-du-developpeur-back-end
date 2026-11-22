# Little Lemon Restaurant – Application de réservation de tables

Une application web développée avec React permettant de réserver des tables au restaurant Little Lemon. Ce projet met en pratique les bonnes pratiques modernes du développement React, notamment la validation des formulaires, l'accessibilité, le design adaptatif et les tests unitaires complets.

## Présentation du projet

Cette application permet aux clients de réserver une table au restaurant Little Lemon grâce à une interface web intuitive, accessible et adaptée à tous les types d'appareils.

## Fonctionnalités

- **Design adaptatif (Responsive Design)** : fonctionne parfaitement sur ordinateur, tablette et téléphone mobile.
- **Accessibilité (WCAG 2.1 AA)** : navigation complète au clavier, attributs ARIA et compatibilité avec les lecteurs d'écran.
- **Validation des formulaires** : validation complète côté client avec des messages d'erreur explicites.
- **Tests unitaires** : couverture élevée des tests avec Jest et React Testing Library.
- **Interface utilisateur moderne (UI/UX)** : conception épurée et intuitive respectant les bonnes pratiques.
- **React Router** : navigation entre plusieurs pages.
- **Gestion des états** : utilisation de `useReducer` pour gérer les créneaux horaires disponibles.

## Installation

### Prérequis

- Node.js (version 14 ou supérieure)
- npm ou yarn
- Git

### Étapes d'installation

**1. Cloner le dépôt**

```bash
git clone <your-repo-url>
cd little-lemon-react
```

**2. Installer les dépendances**

```bash
npm install
```

**3. Démarrer le serveur de développement**

```bash
npm start
```

L'application sera accessible à l'adresse suivante : [http://localhost:3000](http://localhost:3000).

## Exécution des tests

```bash
# Exécuter tous les tests
npm test

# Exécuter les tests avec rapport de couverture
npm test -- --coverage

# Exécuter les tests en mode surveillance
npm test -- --watch
```

## Préparation pour la production

```bash
npm run build
```

Cette commande génère une version optimisée de l'application pour la production dans le dossier `build`.

## Structure du projet

```text
little-lemon-react/
├── public/
│   └── index.html               # Modèle HTML
├── src/
│   ├── components/              # Composants réutilisables
│   │   ├── Header.js            # En-tête et navigation
│   │   ├── Footer.js            # Pied de page
│   │   └── BookingForm.js       # Formulaire de réservation
│   ├── pages/                   # Composants des pages
│   │   ├── Home.js              # Page d'accueil
│   │   ├── Reservations.js      # Page de réservation
│   │   └── ConfirmedBooking.js  # Page de confirmation
│   ├── utils/                   # Fonctions utilitaires
│   │   └── validation.js        # Logique de validation des formulaires
│   ├── __tests__/               # Fichiers de tests
│   │   └── BookingForm.test.js  # Tests complets du formulaire
│   ├── App.js                   # Composant principal
│   ├── App.css                  # Feuilles de style
│   ├── index.js                 # Point d'entrée de l'application
│   └── index.css                # Styles globaux
├── package.json                 # Dépendances et scripts
└── README.md                    # Documentation du projet
```

## Choix de conception

### Palette de couleurs

- **Couleur principale** : `#495E57` (Vert)
- **Couleur secondaire** : `#F4CE14` (Jaune)
- **Arrière-plan** : `#EDEFEE` (Gris clair)
- **Couleur de mise en évidence** : `#EE9972` (Pêche)

### Typographie

- **Police utilisée** : Karla (Google Fonts).
- Police sans empattement, claire et lisible, optimisée pour une utilisation sur le Web.

### Fonctionnalités d'accessibilité

- Utilisation des éléments HTML5 sémantiques.
- Attributs ARIA sur tous les éléments interactifs.
- Prise en charge de la navigation au clavier.
- Indicateurs visuels de mise au point (Focus).
- Messages d'erreur utilisant `role="alert"`.
- Contrastes élevés conformes aux exigences WCAG AA.
- Taille du texte adaptée aux différents appareils.

## Validation des formulaires

Le formulaire de réservation intègre plusieurs mécanismes de validation.

### Validation de la date

- Champ obligatoire.
- La date doit être ultérieure à la date actuelle.
- Les dates passées ne peuvent pas être sélectionnées.

### Validation de l'heure

- Champ obligatoire.
- Sélection parmi les créneaux horaires disponibles.

### Validation du nombre de personnes

- Champ obligatoire.
- Minimum : 1 personne.
- Maximum : 10 personnes.
- La valeur doit être un nombre valide.

### Validation du nom

- Champ obligatoire.
- Minimum de 2 caractères.

### Validation de l'adresse e-mail

- Champ obligatoire.
- L'adresse doit respecter un format e-mail valide.

Toutes les validations affichent des messages d'erreur clairs et utiles afin de guider les utilisateurs.

## Stratégie de tests

### Tests unitaires

- Tests du rendu des composants.
- Tests de validation des formulaires.
- Tests des interactions avec les utilisateurs.
- Tests d'accessibilité.
- Gestion des cas particuliers.

### Couverture des tests

- Composant du formulaire : 100 %.
- Fonctions utilitaires de validation : 100 %.
- Interactions des utilisateurs : couverture complète.

## Points de rupture du design adaptatif

- **Ordinateur** : 1 200 px et plus.
- **Tablette** : de 768 px à 1 199 px.
- **Téléphone mobile** : moins de 768 px.

## Compatibilité avec les navigateurs

- Chrome (dernière version).
- Firefox (dernière version).
- Safari (dernière version).
- Edge (dernière version).

## Gestion des cas particuliers

1. **Accès direct à la page de confirmation** : l'utilisateur est redirigé vers le formulaire de réservation.
2. **Soumission d'un formulaire invalide** : la soumission est bloquée et les erreurs sont affichées.
3. **Champs vides** : des messages de validation explicites sont présentés.
4. **Types de données invalides** : des messages d'erreur adaptés au type de données sont affichés.
5. **Valeurs hors limites** : les valeurs non autorisées sont détectées et des messages explicatifs sont présentés.

## Qualité du code

- **Conventions de nommage claires** : utilisation de noms explicites pour les variables et les fonctions.
- **Commentaires** : documentation des principales fonctions selon le format JSDoc.
- **Structure des composants** : respect du principe de responsabilité unique.
- **Fonctions utilitaires réutilisables** : séparation de la logique de validation.
- **Formatage cohérent** : configuration d'ESLint.

## Optimisation des performances

- Découpage du code avec React Router.
- Optimisation des rendus des composants.
- Utilisation d'un nombre limité de dépendances.
- Optimisations de la compilation pour la production.

## Déploiement

Cette application peut être déployée sur plusieurs plateformes :

- **Netlify** : exécuter `npm run build`, puis déposer le dossier `build` sur la plateforme.
- **Vercel** : connecter le dépôt GitHub pour bénéficier des déploiements automatiques.
- **GitHub Pages** : utiliser le paquet `gh-pages`.
- **Tout autre hébergement statique** : téléverser le contenu du dossier `build`.

## Licence

Ce projet a été réalisé à des fins pédagogiques dans le cadre du programme de certification Front-End Developer.

## Développement

### Scripts disponibles

- `npm start` : démarrer le serveur de développement.
- `npm test` : exécuter les tests.
- `npm run build` : compiler l'application pour la production.
- `npm run eject` : éjecter la configuration de Create React App (opération irréversible).

### Améliorations futures

- Intégration d'une API côté serveur (Backend).
- Vérification en temps réel de la disponibilité des tables.
- Système de confirmation des réservations par e-mail.
- Intégration d'un système de paiement.
- Tableau de bord pour la gestion des réservations.

## Contribution

Ce projet est un projet pédagogique destiné à être évalué par des pairs. Les retours, remarques et suggestions d'amélioration sont les bienvenus.

## Contact

Pour toute question ou suggestion, veuillez utiliser la section Issues du dépôt GitHub.

---

**Développé avec React.**
