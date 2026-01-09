import oracledb

# ======================
# ⚡ Initialisation Oracle Client AVANT tout import Streamlit
# ======================
oracledb.init_oracle_client(
    lib_dir=r"C:\Users\lilia\Downloads\instantclient-basic-windows\instantclient_23_8"
)

import streamlit as st
import plotly.express as px
from db import load_data

# ======================
# Configuration Streamlit
# ======================
st.set_page_config(page_title="Dashboard KPI Médical", layout="wide")
st.title("📊 Dashboard KPI – Base Médicale")

# ======================
# KPI PATIENTS
# ======================
st.header("🧍 Patients")

col1, col2, col3, col4 = st.columns(4)

# KPI 1 - Nombre de patients
df_patients = load_data("SELECT COUNT(*) nb FROM patient")
col1.metric("Nombre de patients", int(df_patients.iloc[0, 0]))

# KPI 4 - Âge moyen
df_age = load_data("""
SELECT ROUND(AVG(MONTHS_BETWEEN(SYSDATE, date_naissance)/12),2) age
FROM patient
""")
col2.metric("Âge moyen", df_age.iloc[0, 0])

# KPI 2 - Répartition par sexe
df_sexe = load_data("""
SELECT sexe, COUNT(*) nb
FROM patient
GROUP BY sexe
""")
fig_sexe = px.pie(df_sexe, names="SEXE", values="NB", title="Répartition par sexe")
col3.plotly_chart(fig_sexe, use_container_width=True)

# KPI 3 - Groupes sanguins
df_groupe = load_data("""
SELECT groupe_sanguin, COUNT(*) nb
FROM patient
GROUP BY groupe_sanguin
""")
fig_groupe = px.bar(df_groupe, x="GROUPE_SANGUIN", y="NB", title="Groupes sanguins")
col4.plotly_chart(fig_groupe, use_container_width=True)

# ======================
# KPI CONSULTATIONS
# ======================
st.header("🩺 Consultations")

df_cons = load_data("SELECT COUNT(*) nb FROM consultation")
st.metric("Nombre total de consultations", int(df_cons.iloc[0, 0]))

df_spec = load_data("""
SELECT m.specialite, COUNT(*) nb
FROM consultation c
JOIN medecin m ON c.medecin_id = m.medecin_id
GROUP BY m.specialite
ORDER BY nb DESC
""")
fig_spec = px.bar(df_spec, x="SPECIALITE", y="NB", title="Consultations par spécialité")
st.plotly_chart(fig_spec, use_container_width=True)

df_evo = load_data("""
SELECT TO_CHAR(date_consultation,'YYYY-MM') mois, COUNT(*) nb
FROM consultation
GROUP BY TO_CHAR(date_consultation,'YYYY-MM')
ORDER BY mois
""")
fig_evo = px.line(df_evo, x="MOIS", y="NB", title="Évolution mensuelle des consultations")
st.plotly_chart(fig_evo, use_container_width=True)

# ======================
# KPI MÉDECINS
# ======================
st.header("👨‍⚕️ Médecins")

df_top_med = load_data("""
SELECT * FROM (
    SELECT m.nom, m.prenom, COUNT(*) nb
    FROM consultation c
    JOIN medecin m ON c.medecin_id = m.medecin_id
    GROUP BY m.nom, m.prenom
    ORDER BY nb DESC
) WHERE ROWNUM <= 5
""")
st.subheader("Top 5 médecins les plus sollicités")
st.dataframe(df_top_med)

# ======================
# KPI TRAITEMENTS
# ======================
st.header("💊 Traitements")

df_medocs = load_data("""
SELECT medicament, COUNT(*) nb
FROM traitement
GROUP BY medicament
ORDER BY nb DESC
""")
fig_medocs = px.bar(df_medocs, x="MEDICAMENT", y="NB", title="Médicaments les plus prescrits")
st.plotly_chart(fig_medocs, use_container_width=True)

df_duree = load_data("""
SELECT ROUND(AVG(date_fin - date_debut),2) duree
FROM traitement
""")
st.metric("Durée moyenne des traitements (jours)", df_duree.iloc[0, 0])

# ======================
# KPI RDV
# ======================
st.header("📅 Rendez-vous")

df_rdv = load_data("""
SELECT COUNT(*) nb
FROM rndv
WHERE date_rndv >= SYSDATE
""")
st.metric("Rendez-vous futurs", int(df_rdv.iloc[0, 0]))

df_rdv_med = load_data("""
SELECT m.nom, m.prenom, COUNT(*) nb
FROM rndv r
JOIN medecin m ON r.medecin_id = m.medecin_id
GROUP BY m.nom, m.prenom
ORDER BY nb DESC
""")
st.dataframe(df_rdv_med)

# ======================
# KPI DOSSIERS
# ======================
st.header("📁 Dossiers médicaux")

df_dossiers = load_data("""
SELECT type_dossier, COUNT(*) nb
FROM dossier
GROUP BY type_dossier
""")
fig_dossiers = px.pie(df_dossiers, names="TYPE_DOSSIER", values="NB", title="Types de dossiers")
st.plotly_chart(fig_dossiers, use_container_width=True)
