import streamlit as st
import ollama
import json

# --- The Local AI Logic ---
def process_query_locally(user_text):
    """
    Uses your local Llama 3.2 model to analyze the text.
    No internet required.
    """
    system_prompt = """
    You are an expert at tranlating between languages.
    i want you to translate the following query and translate it to english.
    Analyze the incoming query.
    Return ONLY a JSON object (no markdown, no conversational text) with these keys:
    1. "detected_language": Language name (e.g. Spanish).
    2. "english_translation": The query translated to English.
    3. "category": One of [Billing, Technical, Logistics, General].
    4. "suggested_response": A short, polite response in English.
    """

    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_text},
        ], format='json')

        return json.loads(response['message']['content'])
        
    except Exception as e:
        return {"error": str(e)}

# --- The Interface ---
st.set_page_config(page_title="Real-Time Multilingual Query Handler", page_icon="🏠")

st.title("🏠 Real-Time Multilingual Query Handler")
st.caption("Running locally using Ollama (Llama 3.2)")

# Input
user_input = st.text_area("Enter any Language to trnalate to english:", height=100)

if st.button("Process Locally", type="primary"):
    if user_input:
        with st.spinner("Thinking locally (this depends on your PC speed)..."):
            data = process_query_locally(user_input)

        if "error" in data:
            st.error(f"Error: {data['error']}")
        else:
            col1, col2 = st.columns(2)
            col1.info(f"**Language:** {data.get('detected_language', 'Unknown')}")
            col2.warning(f"**Category:** {data.get('category', 'General')}")
            
            st.markdown("### 🇬🇧 Translation")
            st.success(data.get('english_translation', 'N/A'))
            
            st.markdown("### 🤖 AI Response")
            st.write(data.get('suggested_response', 'N/A'))
    else:
        st.warning("Please enter text.")