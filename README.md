# sonarqube-ci-tp# SonarQube CI TP

Projet Python de démonstration mettant en place un pipeline d'intégration continue (**CI**) avec **GitHub Actions**, des tests unitaires avec **Pytest** et une analyse automatique de la qualité du code sur **SonarQube Cloud**.

## Objectifs du projet
* Exécuter automatiquement les tests unitaires et calculer la couverture de code (`coverage.xml`).
* Analyser la qualité, la maintenabilité et la sécurité du code sur SonarQube Cloud.
* Valider le **Quality Gate** à chaque `push` ou `Pull Request` vers la branche `main`.
* Protéger la branche `main` contre les fusions en cas d'échec de la CI ou du Quality Gate.

## Technologies utilisées
* **Langage :** Python 3.11
* **Tests & Couverture :** `pytest`, `pytest-cov`
* **CI/CD :** GitHub Actions
* **Analyse statique :** SonarQube Cloud

## Arborescence
```text
sonarqube-ci-tp/
├── .github/workflows/
│   └── ci.yml                 # Pipeline CI (tests + scan SonarQube)
├── src/
│   ├── __init__.py
│   ├── calculator.py          # Opérations arithmétiques de base
│   └── reporting.py           # Calcul de frais, remises et résumé de commande
├── tests/
│   ├── test_calculator.py     # Tests unitaires de calculator.py
│   └── test_reporting.py      # Tests unitaires de reporting.py
├── requirements.txt           # Dépendances Python
├── sonar-project.properties   # Configuration du scanner SonarQube
└── README.md
```

## Exécution locale

1. **Cloner le dépôt :**
   ```bash
   git clone https://github.com/issambouakka/sonarqube-ci-tp.git
   cd sonarqube-ci-tp
   ```

2. **Installer les dépendances :**
   ```bash
   python -m pip install -r requirements.txt
   ```

3. **Lancer les tests et générer le rapport de couverture :**
   ```bash
   python -m pytest -v --cov=src --cov-branch --cov-report=term-missing --cov-report=xml:coverage.xml
   ```

## Intégration Continue (CI)
Le workflow `.github/workflows/ci.yml` se déclenche automatiquement sur `main` (push et Pull Request). Il exécute les tests, génère `coverage.xml` et envoie les résultats à SonarQube Cloud. La fusion d'une Pull Request est bloquée si les tests échouent ou si le Quality Gate n'est pas validé (couverture du nouveau code $\ge 80\%$, aucune anomalie bloquante).

## Auteur
**Issam Bouakka**
