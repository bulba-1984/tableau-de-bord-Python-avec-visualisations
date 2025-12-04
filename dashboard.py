import pandas as pd
import matplotlib.pyplot as plt

# Charger le fichier Excel
file_path = "Accelerator+Program+Data+Set_2021.06.07 (1).xlsx"
df = pd.read_excel(file_path)

# Vérifier les premières lignes
print(df.head())

# Créer une colonne "Order Month" à partir de la date de commande
if 'Order Date' in df.columns:
    df['Order Month'] = pd.to_datetime(df['Order Date']).dt.to_period('M')

# Graphique à colonnes : Segment, Category, Ship Mode vs Sum of Sales
col_chart = df.groupby(['Segment','Category','Ship Mode'])['Sales'].sum().unstack(fill_value=0)
col_chart.plot(kind='bar', figsize=(10,6))
plt.title("Ventes par Segment, Catégorie et Statut d'expédition")
plt.ylabel("Somme des ventes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graph_colonnes.png")
plt.show()

# Graphique à barres : Region, Ship Mode vs Sum of Quantity
bar_chart = df.groupby(['Region','Ship Mode'])['Quantity'].sum().unstack(fill_value=0)
bar_chart.plot(kind='barh', figsize=(10,6))
plt.title("Quantité par Région et Statut d'expédition")
plt.xlabel("Somme des quantités")
plt.tight_layout()
plt.savefig("graph_barres.png")
plt.show()

# Graphique linéaire : Order Month vs Cumulative Profit
if 'Profit' in df.columns:
    profit_cumsum = df.groupby('Order Month')['Profit'].sum().cumsum()
    profit_cumsum.plot(kind='line', marker='o', figsize=(10,6))
    plt.title("Profit total cumulé par mois de commande")
    plt.ylabel("Profit cumulé")
    plt.xlabel("Mois de commande")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("graph_lineaire.png")
    plt.show()

# Diagramme circulaire : Segment vs Sum of Profit
pie_chart = df.groupby('Segment')['Profit'].sum()
pie_chart.plot(kind='pie', autopct='%1.1f%%', startangle=140, figsize=(8,8))
plt.title("Répartition des profits par Segment")
plt.ylabel("")
plt.tight_layout()
plt.savefig("graph_pie.png")
plt.show()

print("Tous les graphiques ont été générés avec succès.")
