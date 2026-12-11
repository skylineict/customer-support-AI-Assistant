import os 
import streamlit as st
from dotenv import load_dotenv
from product import phones,get_ai_response, get_products
from groq import Groq

load_dotenv(override=True)
api_key = os.getenv("GROQ_API_KEY")

# print(api_key)

client = Groq(api_key=api_key)

st.set_page_config(
    page_title="Smart Phone Store",
    page_icon="📱",
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role":"assistant",
            "content": "Hello! 👋 Welcome to Smart Phone Store. What phone are you looking for today?"
        }
    ]


st.html("""
<div class="hero">
    <h1>📱 Smart Phone Store</h1>
    <p>
        Discover smartphones at affordable prices.
        Chat with our AI shopping assistant.
    </p>
    <strong>🔥 Up to 50% discount on selected used phones</strong>
</div>
""")

def naira(amount):
    return f"₦{amount:,.0f}"

col1, col2, col3 = st.columns(3)


with col1:
    st.markdown(f"""
    <div class="stat">
        <h2>{len(phones)}</h2>
        <p>📱 Phone Models</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="stat">
        <h2>50%</h2>
        <p>🏷️ Used Phone Discount</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="stat">
        <h2>₦</h2>
        <p>Prices in Nigeria</p>
    </div>
    """, unsafe_allow_html=True)


# FILTERS
# -----------------------------

st.subheader("📱 Available Smartphones")
filtered_phones = phones



for i, phone in enumerate(filtered_phones[:8]):

    if i % 4 == 0:
        cols = st.columns(4)

    with cols[i % 4]:

        with st.container(border=True):

            if phone["condition"] == "Used":
                st.markdown("**50% OFF**")

            if os.path.exists(phone["image"]):
                st.image(phone["image"], use_container_width=True)

        
                st.html(
                   f'<div class="product-title"> {phone["brand"]} {phone["model"]} </div>')

                st.markdown(
                    f'<div class="price">{naira(phone["price"])}</div>',
                    unsafe_allow_html=True
                )
                st.caption(
                    f'💾 {phone["storage"]} | '
                    f'⚙️ {phone["ram"]} RAM'
                )

                

             
                if st.button(
                    "🛒 Ask about this phone",
                    key=f"phone_{phone['id']}",
                    	width="content"
                ):
                    st.session_state.messages.append({
                        "role": "user",
                        "content": (
                            f"Tell me about the {phone['model']}. "
                            "What are its specifications and price?"
                        )
                    })
                    with st.spinner("AI assistant is typing..."):

                        answer = get_ai_response(client, st.session_state.messages)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                    st.rerun()




st.html("""
<div class="chat-title">
    🤖 AI Shopping Assistant

    <span class="online-status">
        ● Online
    </span>
</div>
""")

st.caption(
    "Ask questions, compare phones or get recommendations."
)

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input(
    "Ask about phones, prices or discounts..."
)
if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("AI assistant is typing..."):

            answer = get_ai_response(client, st.session_state.messages)

        st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()
