from datetime import datetime
import numpy as np
import pandas as pd
from scipy import io
import io
import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px
import streamlit as st 

# Format de ma page 
st.markdown("""
<style>
    .block-container {
        max-width: 90% !important;
        padding-top: 2rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }
</style>
""", unsafe_allow_html=True)

#st.title("Welcome to my plateform")
#if st.button("Ça va ?"):
#    if st.button("Oui"):
#        st.write("Fuck u")

#st.sidebar.write("Voici la date du jour", datetime.today())

#st.sidebar.title("Bienvenue sur la sidebar")
#st.sidebar.video("https://youtu.be/aJInii-njIg?list=RDaJInii-njIg&t=5")
#st.sidebar.image("https://i.pinimg.com/236x/3f/d8/44/3fd844e103bf54a8d0049f859f820890.jpg")

#data = pd.DataFrame({
#    "lat": [6.181933],
#    'lon': [1.176114]
#})
#st.map(data)

#df = pd.read_csv("/home/odin/Documents/Projet/AMLSim-master/AMLSim-master/outputs/dataset_final_maitre_togo.csv")
#st.write('Aperçu du dataset', df.head())
#st.code("Ce n'est qu'une phase de test")

#a = st.selectbox("Choisir une colonne", df.columns)
#fonction = st.selectbox("Choisir une fonction", ["Histogramme", "Boxplot", "Nuage de points"])
#for i in df.columns:
#    if i == a:
#        if fonction == "Histogramme":
#            sns.histplot(df[i], kde=True)
#            st.pyplot(plt)
#        elif fonction == "Boxplot":
#            sns.boxplot(df[i])
#            st.pyplot(plt)
#        elif fonction == "Nuage de points":
#            sns.scatterplot(df[i])
#            st.pyplot(plt)
#nom = st.text_input("Entrer votre nom")
#if nom:
#    st.write("Bonjour", nom)

#age = st.slider("Quel est votre âge ?", 0, 100, 25)
#st.write("Vous avez", age, "ans")

#st.file_uploader("Uploader un fichier CSV", type=["csv"])

st.image('data:image/jpeg;base64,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', width = 100)
st.title("**EDA - AMLSim**")

st.caption("Cette application vous permet de faire une analyse exploratoire de vos données(EDA). \nPour commencer, veuillez uploader votre fichier CSV dans la sidebar ci-dessous.")
fichier = st.file_uploader("Pour uploader un fichier CSV, cliquez ici", type=["csv"], key="file_uploader")

if fichier is not None:
    st.success("Fichier CSV uploadé avec succès !")
else :
    st.write("Veuillez uploader un fichier CSV pour continuer.")

@st.cache_data
def load_data(fichier):
    data = pd.read_csv(fichier)
    return data

df = load_data(fichier)


# Le sidebar
st.sidebar.write("Date : ", datetime.now().strftime("%d/%m/%Y %H:%M:%S"))
st.sidebar.image('https://www.japanfm.fr/wp-content/uploads/2023/08/luffy-gear-5-scaled.jpg')
st.sidebar.title("**Sidebar - AMLSim**")
st.sidebar.caption("Cette sidebar vous permet de naviguer dans l'application et d'accéder aux différentes fonctionnalités.")

if fichier is None:
    st.sidebar.caption("**Fichier** : `Aucun fichier uploadé`")
    st.stop()

st.sidebar.caption("**Fichier** : `"+fichier.name+"`")

st.sidebar.header("Type de transaction")
transaction_type = st.sidebar.selectbox("Sélectionnez le type de transaction", ["Toutes les transactions", "Dépôt", "Retrait", "Transfert", "Paiement", "Autre"])

#Définition des onglets
tab_overview, tab_dist, tab_fraud, tab_behavior, tab_network, tab_geo, tab_corr, tab_explore = st.tabs(
    [
        " Aperçu du dataset",
        " Distributions",
        " Fraude & AML",
        " Comportement client",
        " Réseau",
        " Géographie",
        " Corrélations",
        " Exploration libre",
    ]
)

df = load_data(fichier)

#Première section : Aperçu du dataset


with tab_overview:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(
            label="Nombre de lignes",
            value=df.shape[0],
            delta=None,
        )

    c2.metric(
            label="Nombre de colonnes",
            value=df.shape[1],
            delta=None,
        )

    fraud_rate = 100 * df["is_fraud"].mean()
    c3.metric("Taux de fraude", f"{fraud_rate:.2f} %")

    sar_rate = 100 * df["is_sar"].mean()
    c4.metric("Taux SAR", f"{sar_rate:.2f} %")
    
    st.header("Aperçu du dataset")
    st.write("Cette section vous permet d'avoir un aperçu de votre dataset.")
    

    st.write("Voici les 5 premières lignes de votre dataset :")
    st.dataframe(df.head())
    st.write("Voici les 5 dernières lignes de votre dataset :")
    st.dataframe(df.tail())

    st.write("Voici les informations générales de votre dataset :")
    st.dataframe(df.describe())

    st.write(" Recherche de valeurs manquantes :")
    st.dataframe(df.isnull().sum())

    st.write(" Recherche de doublons :")
    st.write(df.duplicated().sum())
        
with tab_dist:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Répartition des types de transaction")
        vc = df["tx_type"].value_counts().reset_index()
        vc.columns = ["tx_type", "count"]
        fig = px.bar(vc, x="tx_type", y="count", color="tx_type", text="count")
        st.plotly_chart(fig, use_container_width=True)
        
    with col2:
        st.subheader("Répartition par région (émetteur)")
        vc2 = df["orig_state"].value_counts().reset_index()
        vc2.columns = ["region", "count"]
        fig = px.pie(vc2, names="region", values="count", hole=0.4)
        st.plotly_chart(fig, use_container_width=True)

    st.header("Distributions")
    st.write("Cette section vous permet d'analyser les distributions de vos données.")
    st.caption("Vous pouvez sélectionner une colonne pour visualiser sa distribution.")
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    col3, col4 = st.columns(2)
    with col3:
        st.subheader("Histogramme")
        column = st.selectbox("Sélectionnez une colonne", df.columns, key="histogram_column")
        fig = px.histogram(df, x=column, nbins=50, title=f"Distribution de la colonne {column}")
        st.plotly_chart(fig, use_container_width=True)

    with col4:
        st.subheader("Boxplot")
        column = st.selectbox("Sélectionnez une colonne", df.columns, key="boxplot_column")
        fig = px.box(df, y=column, title=f"Boxplot de la colonne {column}")
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Répartition des profils (émetteur vs bénéficiaire)")
    col5, col6 = st.columns(2)
    with col5:
        vc_orig = df["orig_profile"].value_counts().reset_index(name="count")
        fig = px.bar(vc_orig, x="orig_profile", y="count", title="Profil émetteur")
        st.plotly_chart(fig, use_container_width=True)
    with col6:
        vc_bene = df["bene_profile"].value_counts().reset_index(name="count")
        fig = px.bar(vc_bene, x="bene_profile", y="count", title="Profil bénéficiaire")
        st.plotly_chart(fig, use_container_width=True)