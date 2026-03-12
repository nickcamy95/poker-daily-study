import streamlit as st
import random
from datetime import date
import requests

st.set_page_config(page_title="Daily Poker Study", page_icon="♠")

# Poker study topics
topics = [
"3bet pots out of position",
"BTN vs BB c-bet strategy",
"check raising turns",
"donk betting flops",
"delayed c-bet strategy",
"river bluff frequency",
"overbet strategy",
"ICM pressure spots",
"defending big blind vs button",
"thin value betting rivers",
"double barreling scare cards",
"range advantage boards",
"paired board strategy",
"wet vs dry flop adjustments",
"turn probe betting",
"check calling ranges",
"blocker based bluffing",
"triple barrel bluff spots",
"bet sizing theory",
"exploitative adjustments vs loose players"
]

quotes = [
"Poker is a skill game pretending to be a luck game.",
"Discipline is the edge most players don't have.",
"The best players study more than they play.",
"Short term luck, long term skill.",
"Great players think in ranges, not hands.",
"Poker rewards patience and punishes ego.",
"Your biggest edge is studying more than your opponents.",
"Master the boring fundamentals."
]

today = date.today().toordinal()

random.seed(today)

topic = random.choice(topics)
quote = random.choice(quotes)

st.title("♠ Daily Poker Study")

st.subheader("Today's Study Focus")
st.success(topic)

st.write("Spend 10–15 minutes reviewing hands or solver outputs related to this concept.")

st.divider()

st.subheader("Latest Poker Discussion (last 24h)")

try:
    url = "https://www.reddit.com/r/poker/top.json?t=day&limit=5"
    headers = {"User-Agent": "poker-study-app"}
    response = requests.get(url, headers=headers).json()

    for post in response["data"]["children"]:
        title = post["data"]["title"]
        link = "https://reddit.com" + post["data"]["permalink"]
        st.write(f"• [{title}]({link})")

except:
    st.write("Could not fetch today's poker discussions.")

st.divider()

st.subheader("Motivational Quote")

st.info(quote)

st.divider()

st.write("Return tomorrow for a new study topic and updated discussions.")