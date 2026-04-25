import streamlit as st

# Setup the page
st.set_page_config(page_title="Happy 25th Joshua!", page_icon="🎂")

# The Main Title
st.title("🎂 Happy 25th Birthday, Joshua!")
st.balloons()

# Create the "Swipable" Sections (Tabs)
tab1, tab2, tab3 = st.tabs(["The Card", "The Message", "Photo Gallery"])

with tab1:
    st.header("A Special Wish...")
    # This looks for the photo you named cover_photo.jpg
    st.image("cover_photo.jpg", caption="To the Birthday Boy!")
    st.write("Tap the tabs above to see your surprise!")

with tab2:
    st.header("My Message to You")
    st.info("""
    Happy 25th Birthday, Joshua! 
    
    You've reached a quarter-century! May this year be filled with 
    adventure, success, and all the joy you bring to others.
    """)

with tab3:
    st.header("25 Years of Memories")
    # This displays your photos in two columns
    col1, col2 = st.columns(2)
    with col1:
        st.image("photo1.jpg")
        st.image("photo3.jpg")
    with col2:
        st.image("photo2.jpg")
        st.image("photo4.jpg")