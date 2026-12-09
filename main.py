import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


# 1. Data Import
df = pd.read_excel("data/census2021.xlsx")

# 2. Data Cleaning
df.columns = df.columns.str.strip()


# 4. Data Filtering
municipalities = df[df["Ένδειξη επιπέδου"] == 5].copy()
regions = df[df["Ένδειξη επιπέδου"] == 3].copy()

# 5. Data Validation
mask = df["Μόνιμος Πληθυσμός 2021"] != (df["Άρρενες 2021"] + df["Θήλεις 2021"])

#print("des",df[mask] , "des") 

# 6. Change per Region
regions["Change"] = (
    regions["Μόνιμος Πληθυσμός 2021"] -
    regions["Μόνιμος Πληθυσμός 2011"]
)


regions = regions.sort_values("Change")

# GDP Data Import
gdp = pd.read_excel("data/gdp.xlsx", header=8)

# Select columns
gdp = gdp[["Περιφέρειες και νομοί", 2011]].copy()

# Rename columns
gdp = gdp.rename(columns={
    "Περιφέρειες και νομοί": "Region",
    2011: "GDP_2011"
})

# Data Cleaning
gdp = gdp.dropna(subset=["Region", "GDP_2011"])
gdp["Region"] = gdp["Region"].str.strip()

selected = [
    "Αττική",
    "Βόρειο Αιγαίο",
    "Νότιο Αιγαίο",
    "Κρήτη",
    "Ανατολική Μακεδονία, Θράκη",
    "Κεντρική Μακεδονία",
    "Δυτική Μακεδονία",
    "Ήπειρος",
    "Θεσσαλία",
    "Ιόνια Νησιά",
    "Δυτική Ελλάδα",
    "Στερεά Ελλάδα",
    "Πελοπόννησος"
]

gdp_regions = gdp[gdp["Region"].isin(selected)].copy()

#print(gdp_regions)
#print(gdp_regions.shape)
#print(gdp_regions["Region"].nunique())

mapping = {
    "ΠΕΡΙΦΕΡΕΙΑ ΑΤΤΙΚΗΣ": "Αττική",
    "ΠΕΡΙΦΕΡΕΙΑ ΒΟΡΕΙΟΥ ΑΙΓΑΙΟΥ": "Βόρειο Αιγαίο",
    "ΠΕΡΙΦΕΡΕΙΑ ΝΟΤΙΟΥ ΑΙΓΑΙΟΥ": "Νότιο Αιγαίο",
    "ΠΕΡΙΦΕΡΕΙΑ ΚΡΗΤΗΣ": "Κρήτη",
    "ΠΕΡΙΦΕΡΕΙΑ ΑΝΑΤΟΛΙΚΗΣ ΜΑΚΕΔΟΝΙΑΣ ΚΑΙ ΘΡΑΚΗΣ": "Ανατολική Μακεδονία, Θράκη",
    "ΠΕΡΙΦΕΡΕΙΑ ΚΕΝΤΡΙΚΗΣ ΜΑΚΕΔΟΝΙΑΣ": "Κεντρική Μακεδονία",
    "ΠΕΡΙΦΕΡΕΙΑ ΔΥΤΙΚΗΣ ΜΑΚΕΔΟΝΙΑΣ": "Δυτική Μακεδονία",
    "ΠΕΡΙΦΕΡΕΙΑ ΗΠΕΙΡΟΥ": "Ήπειρος",
    "ΠΕΡΙΦΕΡΕΙΑ ΘΕΣΣΑΛΙΑΣ": "Θεσσαλία",
    "ΠΕΡΙΦΕΡΕΙΑ ΙΟΝΙΩΝ ΝΗΣΩΝ": "Ιόνια Νησιά",
    "ΠΕΡΙΦΕΡΕΙΑ ΔΥΤΙΚΗΣ ΕΛΛΑΔΑΣ": "Δυτική Ελλάδα",
    "ΠΕΡΙΦΕΡΕΙΑ ΣΤΕΡΕΑΣ ΕΛΛΑΔΑΣ": "Στερεά Ελλάδα",
    "ΠΕΡΙΦΕΡΕΙΑ ΠΕΛΟΠΟΝΝΗΣΟΥ": "Πελοπόννησος"
}

regions["Region"] = regions["Περιγραφή"].str.strip().map(mapping)

combined = pd.merge(
    regions,
    gdp_regions,
    on="Region",
    how="left",
    validate="one_to_one"
)

combined["Change_Percent"] = (combined["Change"] / combined["Μόνιμος Πληθυσμός 2011"]) * 100

correlation = combined["GDP_2011"].corr(combined["Change_Percent"])

print("Correlation:", correlation)

plt.figure(figsize=(10, 6))

plt.scatter(
    combined["GDP_2011"],
    combined["Change_Percent"]
)

for _, row in combined.iterrows():
    plt.annotate(
        row["Region"],
        (row["GDP_2011"], row["Change_Percent"]),
        fontsize=8,
        xytext=(5, 5),
        textcoords="offset points"
    )

x = combined["GDP_2011"]
y = combined["Change_Percent"]

m, b = np.polyfit(x, y, 1)

combined["Fitted"] = m * x + b

combined["Residual"] = (
    combined["Change_Percent"] - combined["Fitted"]
)

plt.plot(x, m * x + b, color="red")
r_squared = correlation ** 2

print("R-squared:", r_squared)

plt.xlabel("GDP per capita 2011 (€)")
plt.ylabel("Population change (%)")
plt.title("GDP vs Population Change (2011-2021)")
plt.grid(alpha=0.2)
plt.tight_layout()
plt.show()

# #Plot

# plt.figure(figsize=(12, 8))

# colors = ["#D9534F" if x < 0 else "#2E8B57"
#           for x in regions["Change"]]

# plt.barh(regions["Περιγραφή"], regions["Change"], color=colors)

# plt.title("Population Change in Greece (2011–2021)")
# plt.xlabel("Population Change")
# plt.axvline(0, color="black", linewidth=0.8)
# plt.grid(axis="x", alpha=0.2)
# plt.tight_layout()

# plt.show()














