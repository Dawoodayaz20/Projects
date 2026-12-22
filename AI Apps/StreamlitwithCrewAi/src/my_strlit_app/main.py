from litellm import completion
from crewai.flow.flow import Flow, start, listen
import asyncio
import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key from environment variables
GOOGLE_API_KEY = os.getenv('GEMINI_API_KEY')
MODEL = "gemini/gemini-2.0-flash"
if not GOOGLE_API_KEY:
    raise ValueError("Please set GEMINI_API_KEY in your .env file")

class Streamflow(Flow):

    @start()
    def generate_topic(self):
        response = completion(
            model=MODEL,
            messages=[{
                "role": "user",
                "content": "Generate a creative blog topic for 2025."
            }],
        )
        topic = response["choices"][0]["message"]["content"].strip()
        return topic

    @listen(generate_topic)
    def generate_outline(self, topic):
        response = completion(
            model=MODEL,
            messages=[{
                "role": "user",
                "content": f"Based on the topic '{topic}', create a detailed outline for a blog post."
            }],
        )
        return response["choices"][0]["message"]["content"].strip()

async def generate_content():
    flow = Streamflow()
    final_outline = await flow.kickoff_async()
    return final_outline

def main():
    st.set_page_config(page_title="Blog Topic Generator", page_icon="✍️")
    
    st.title("✨ Blog Topic and Outline Generator with CrewAI Flows")
    st.write("Generate creative blog topics and detailed outlines using AI.")

    if 'topic' not in st.session_state:
        st.session_state.topic = None
    if 'outline' not in st.session_state:
        st.session_state.outline = None

    col1, col2 = st.columns([1, 1])

    with col1:
        if st.button("Generate New Topic & Outline", type="primary"):
            with st.spinner("Generating content..."):
                try:
                    final_result = asyncio.run(generate_content())
                    st.session_state.topic = final_result.split('\n')[0]
                    st.session_state.outline = '\n'.join(final_result.split('\n')[1:])
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")

    if st.session_state.topic:
        st.subheader("Generated Topic:")
        st.info(st.session_state.topic)

    if st.session_state.outline:
        st.subheader("Blog Outline:")
        st.markdown(st.session_state.outline)

    # Footer
    st.markdown("---")
    st.markdown("Built with ❤️ using Gemini")

if __name__ == "__main__":
    main()