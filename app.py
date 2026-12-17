
import streamlit as st
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

st.title("Customer Segmentation")

file = st.file_uploader("Upload Mall Customers CSV", type=["csv"])

if file is not None:
    df = pd.read_csv(file)

    st.subheader("Dataset")
    st.dataframe(df)

    if st.button("Perform Segmentation"):

        X = df[["Annual Income (k$)", "Spending Score (1-100)"]]

        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)

        model = KMeans(n_clusters=5, random_state=42, n_init=10)

        df["Cluster"] = model.fit_predict(X_scaled)

        st.subheader("Customer Segments")
        st.dataframe(df)

        st.subheader("Segmentation Plot")

        st.scatter_chart(
            df,
            x="Annual Income (k$)",
            y="Spending Score (1-100)",
            color="Cluster"
        )
