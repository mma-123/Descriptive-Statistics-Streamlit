#!/usr/bin/env python
# coding: utf-8

# In[3]:


import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


# In[5]:


income_df = pd.read_csv(r"C:\Users\smak_\Desktop\NareshITechnologies\Statistics-Sep11th\mywork\Sep12th\Inc_Exp_Data.csv")


# In[7]:


income_df.head()


# In[10]:


income_df.info()


# In[13]:


income_df.shape


# In[15]:


income_df.describe().T


# In[16]:


income_df.isna().any()


# # What is the Mean Expense of a Household

# In[19]:


income_df["Mthly_HH_Expense"].mean()


# # What is the Median Household Expense

# In[18]:


income_df["Mthly_HH_Expense"].median()


# # What is the Monthly Expense for most of the Household

# In[20]:


mth_exp_tmp = pd.crosstab(index=income_df["Mthly_HH_Expense"], columns = "count")
mth_exp_tmp.reset_index(inplace=True)
mth_exp_tmp[mth_exp_tmp['count'] == income_df.Mthly_HH_Expense.value_counts().max()]


# # Plot the histogram to count the Highest qualified member

# In[22]:


income_df["Highest_Qualified_Member"].value_counts().plot(kind="bar")


# # Calculate IQR (difference between 74% and 25% quartile)

# In[25]:


income_df.plot(x = "Mthly_HH_Income", y = "Mthly_HH_Expense")
IQR = income_df["Mthly_HH_Expense"].quantile(0.75)- income_df["Mthly_HH_Expense"].quantile(0.25)
IQR


# # Calculate Standard Deviation for firt 4 columns

# In[26]:


pd.DataFrame(income_df.iloc[:,0:5].std().to_frame()).T


# # Calculate Variance for first 3 columns

# In[27]:


pd.DataFrame(income_df.iloc[:,0:4].var().to_frame()).T


# # Calculate the count of Highest qualified member 

# In[29]:


income_df["Highest_Qualified_Member"].value_counts().to_frame().T


# # Plot the histogram to count the No_of_Earning_Members

# In[31]:


income_df["No_of_Earning_Members"].value_counts().plot(kind="bar")


# In[39]:


import streamlit as st

st.title("Descriptive Statistics")

file = st.file_uploader("Upload Inc_Exp_Data.csv", type=["csv"])
if not file:
    st.stop()

df = pd.read_csv(file)

# ---- choose which graphs to show (no dropdowns) ----
c1 = st.checkbox("Bar: Highest_Qualified_Member (counts)")
c2 = st.checkbox("Bar: No_of_Earning_Members (counts)")
c3 = st.checkbox("Income vs Expense (choose line/scatter below)")
style = st.radio("Plot style for Income vs Expense", ["Line", "Scatter"], horizontal=True)
c4 = st.checkbox("Histogram: Mthly_HH_Expense")
c5 = st.checkbox("Histogram: Mthly_HH_Income")

# ---- 1) Bar: Highest_Qualified_Member ----
if c1:
    if "Highest_Qualified_Member" in df.columns:
        fig, ax = plt.subplots()
        df["Highest_Qualified_Member"].value_counts().plot(kind="bar", ax=ax)
        ax.set_title("Highest_Qualified_Member (counts)"); ax.set_xlabel("")
        st.pyplot(fig)
    else:
        st.warning("Column 'Highest_Qualified_Member' not found.")

# ---- 2) Bar: No_of_Earning_Members ----
if c2:
    if "No_of_Earning_Members" in df.columns:
        fig, ax = plt.subplots()
        df["No_of_Earning_Members"].value_counts().plot(kind="bar", ax=ax)
        ax.set_title("No_of_Earning_Members (counts)"); ax.set_xlabel("")
        st.pyplot(fig)
    else:
        st.warning("Column 'No_of_Earning_Members' not found.")

# ---- 3) Income vs Expense (line or scatter) ----
if c3:
    needed = {"Mthly_HH_Income", "Mthly_HH_Expense"}
    if needed.issubset(df.columns):
        fig, ax = plt.subplots()
        if style == "Line":
            df.plot(x="Mthly_HH_Income", y="Mthly_HH_Expense", ax=ax)  # line
        else:
            df.plot(kind="scatter", x="Mthly_HH_Income", y="Mthly_HH_Expense", ax=ax)
        ax.set_title(f"Income vs Expense ({style.lower()})")
        st.pyplot(fig)
    else:
        st.warning("Columns 'Mthly_HH_Income' and/or 'Mthly_HH_Expense' not found.")

# ---- 4) Histograms ----
if c4 and "Mthly_HH_Expense" in df.columns:
    fig, ax = plt.subplots()
    df["Mthly_HH_Expense"].plot(kind="hist", bins=10, ax=ax)
    ax.set_title("Histogram: Mthly_HH_Expense"); st.pyplot(fig)

if c5 and "Mthly_HH_Income" in df.columns:
    fig, ax = plt.subplots()
    df["Mthly_HH_Income"].plot(kind="hist", bins=10, ax=ax)
    ax.set_title("Histogram: Mthly_HH_Income"); st.pyplot(fig)


# In[ ]:




