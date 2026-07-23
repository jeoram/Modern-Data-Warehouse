# Modern Data Warehouse

Conception d’un pipeline ETL/ELT traitant 65 000+ lignes et 80+ variables avec Python, PostgreSQL, dbt et Airflow. Automatisation de l’ingestion, du nettoyage et de la transformation des données via des workflows orchestrés. Création de modèles analytiques et dashboards Power BI pour exploiter les données et faciliter la prise de décision.

## Architecture

- **PostgreSQL**: Serves as the core data warehouse, storing the raw survey data in a dedicated schema.
- **Python**: Used for data ingestion and fast loading of the CSV into PostgreSQL.
- **dbt (data build tool)**: Handles data transformation by creating analytics-ready models from the raw survey tables.
- **Airflow**: Orchestrates the entire ETL pipeline, scheduling and monitoring ingestion and transformation tasks.
- **Power BI**: Connects to the structured analytics views in PostgreSQL to create interactive dashboards.

## Quick Start

1. Start the Docker stack (PostgreSQL + Airflow):
   ```bash
   docker compose up -d
   ```
2. Load the survey data into PostgreSQL:
   ```bash
   docker compose run --rm airflow-scheduler python /opt/airflow/scripts/fast_load.py
   ```
3. Run dbt models to transform the data:
   ```bash
   docker compose run --rm airflow-scheduler dbt run --project-dir /opt/airflow/dbt --profiles-dir /opt/airflow/dbt
   ```
🎯 L'Objectif : Bâtir une architecture de bout en bout pour l'aide à la décision
L'objectif principal de ce projet Modern Data Warehouse n'est pas seulement de traiter des données, mais de démontrer comment transformer de la donnée brute en intelligence métier (Business Intelligence) grâce à une chaîne de valeur automatisée, robuste et évolutive.

Il illustre concrètement ce que l'on appelle la Modern Data Stack, dont la mission se divise en trois grandes étapes :

Centraliser l'information (L'Entrepôt / PostgreSQL) : L'objectif est de mettre fin aux données dispersées en créant une source unique de vérité. La donnée brute est ingérée rapidement (via Python) pour être stockée dans un environnement fiable et structuré.

Fiabiliser et structurer la donnée (La Transformation / dbt) : Les données brutes étant souvent inexploitables telles quelles, l'enjeu est de les nettoyer, les croiser et les modéliser. Cette étape permet d'appliquer les règles métier de l'entreprise (via dbt) afin de produire des indicateurs clairs, testés et prêts à être analysés.

Garantir la mise à jour et visualiser (L'Orchestration et la BI / Airflow & Power BI) : Une donnée n'a de valeur que si elle est à jour et compréhensible. L'objectif final est de planifier et surveiller automatiquement toutes ces opérations (via Airflow) pour alimenter, sans intervention humaine, des tableaux de bord interactifs (via Power BI). Cela permet aux décideurs d'avoir accès à des indicateurs frais et fiables au quotidien.

En résumé : Ce projet est un "modèle" (template) grandeur nature. Il montre comment automatiser le cheminement de la donnée depuis sa source jusqu'à l'écran d'un décideur, en s'appuyant sur les meilleures pratiques et outils standards de l'industrie (ELT : Extract, Load, Transform).
## Notes

The data ingestion script expects the survey CSV file to be located at:
- `c:/Users/jeora/Downloads/Stack Overflow Annual Developer Survey 2024/survey_results_public.csv`

If you are running the project inside Docker, ensure you mount the file properly or adjust the `SURVEY_CSV_PATH` environment variable as needed.
