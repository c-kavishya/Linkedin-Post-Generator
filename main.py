import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post

length_options = ["Short", "Medium", "Long"]
language_options = ["English", "Sinhala"]
tone_options = ["Professional", "Casual", "Educational", "Storytelling", "Controversial"]

def main():
    st.title("Linkedin Post Generator")
    col1, col2, col3, col4 = st.columns(4)
    fs = FewShotPosts()
    with col1:
        selected_tag = st.selectbox("Topic", options = fs.get_tags())

    with col2:
        selected_length = st.selectbox("Length", options = length_options)

    with col3:
        selected_language = st.selectbox("Language", options = language_options )

    with col4:
        selected_tone = st.selectbox("Type", options = tone_options)

    if st.button("Generate Posts"):
        post = generate_post(selected_length, selected_language, selected_tag, selected_tone)
        st.write(post)


if __name__ == '__main__':
    main()
