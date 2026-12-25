import random
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Fun Fact about museum",
    layout="centered"
)
NAME = "Museum Name"
TYPE = "Museum Type"
CITY = "City (Administrative Location)"
STATE = "State (Administrative Location)"
REVENUE = "Revenue"
df= pd.read_csv("Dataset/museums.csv")

def museum_fact(df):
    m=df.sample(1).iloc[0]
    return (f"{m[NAME]} is located in {m[CITY]}, {m[STATE]}. "
            f"Its category is: {m[TYPE]}.")

def state_count_fact(df):
    state = random.choice(df[STATE].unique())
    count = (df[STATE] == state).sum()
    return f"{state} has {count:,} museums and related sites in this dataset."

def state_top_type_fact(df):
    state = random.choice(df[STATE].unique())
    top = df.loc[df[STATE] == state, TYPE].value_counts()
    return (f"The most common category in {state} is {top.index[0]}, "
            f"with {top.iloc[0]:,} entries.")


def type_share_fact(df):
    museum_type = random.choice(df[TYPE].unique())
    share = (df[TYPE] == museum_type).mean() * 100
    return f"{share:.1f}% of the entries are in this category: {museum_type}."


def city_fact(df):
    top = df.groupby([CITY, STATE]).size().nlargest(20)
    city, state = random.choice(list(top.index))
    return (f"{city}, {state} is one of the museum hotspots, "
            f"with {top[(city, state)]:,} entries.")


def revenue_fact(df):
    rich = df[df[REVENUE] > 0]
    m = rich.sample(1).iloc[0]
    return f"{m[NAME]} has a reported revenue of ${m[REVENUE]:,.0f}."


FACTS = [museum_fact, state_count_fact, state_top_type_fact,
         type_share_fact, city_fact, revenue_fact]


def main():
    
    print(f"Loaded {len(df):,} records.")

    
    if st.button("Click to generate a new fun fact",key="generate_fact"):
        st.write("💡Did you know?", random.choice(FACTS)(df))

        


if __name__ == "__main__":
    main()