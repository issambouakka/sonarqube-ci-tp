# SonarQube CI TP

Projet Python mettant en place un pipeline d'intégration continue (CI) avec **GitHub Actions**, des tests unitaires **Pytest** (avec rapport de couverture `coverage.xml`) et une analyse statique automatisée sur **SonarQube Cloud**.

## Architecture du projet

```text
sonarqube-ci-tp/
├── .github/
│   └── workflows/
│       └── ci.yml               # Pipeline CI (tests, couverture, scan SonarQube)
├── src/
│   ├── __init__.py
│   ├── calculator.py            # Fonctions de calcul de base
│   └── reporting.py             # Frais de port, remises fidélité et résumés de commande
├── tests/
│   ├── test_calculator.py       # Tests unitaires pour calculator.py
│   └── test_reporting.py        # Tests unitaires pour reporting.py
├── requirements.txt             # Dépendances Python (pytest, pytest-cov)
├── sonar-project.properties     # Configuration du scanner SonarQube Cloud
└── README.md
```

## Exécution en local

1. **Cloner le dépôt et installer les dépendances :**
   ```bash
   git clone [https://github.com/issambouakka/sonarqube-ci-tp.git](https://github.com/issambouakka/sonarqube-ci-tp.git)
   cd sonarqube-ci-tp
   pip install -r requirements.txt
   ```

2. **Lancer les tests et générer le rapport de couverture :**
   ```bash
   pytest --cov=src --cov-report=term-missing --cov-report=xml
   ```

## Pipeline CI & Qualité logicielle

Le workflow `.github/workflows/ci.yml` s'exécute automatiquement à chaque `push` ou `pull_request` vers `main` :

- **Tests & Couverture :** Exécution de la suite Pytest et génération du fichier `coverage.xml`.
- **Analyse statique :** Envoi du code et de la couverture vers SonarQube Cloud (`SonarSource/sonarqube-scan-action`) avec vérification du **Quality Gate « Sonar way »** (`sonar.qualitygate.wait=true`).
- **Protection de branche :** La branche `main` exige le passage par une Pull Request ainsi que la réussite des vérifications CI et SonarQube avant toute fusion.

## Auteur

**Issam Bouakka** — TP5 Intégration Continue & Qualité Logicielle
