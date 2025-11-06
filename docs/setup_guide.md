# Setup Guide: Customer Segmentation (RFM)

## Prerequisites
- PostgreSQL instance (e.g., Neon.tech or ElephantSQL)
- Tableau Desktop or Public
- GitHub Account

## Steps
1. Upload dataset to `data/transactions.csv`.
2. Set `POSTGRES_URL` secret in GitHub Actions.
3. Run ETL locally or let CI/CD handle it.
4. Connect Tableau to PostgreSQL table `customer_rfm`.
5. Publish and embed Tableau dashboard on Hostinger.
