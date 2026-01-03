from PIL import Image
from pathlib import Path
import streamlit as st 
st.set_page_config(page_title="Adetola Coker TV", page_icon= "computer", layout= "wide", )


st.image("https://media.licdn.com/dms/image/v2/D4D22AQFXJH5ZHZ4dZw/feedshare-shrink_2048_1536/B4DZTNkJm.HYAo-/0/1738615594988?e=1751500800&v=beta&t=eGZTJJbffCTmI6ml6N3Sa7QX287dh4rnBX6WNSEOtq0", caption="Adetola Coker AMIMPS and the Vice President of Nigeria, Professor Yemi Osinbajo.")

def local_css(file_name: str):
    p = Path(file_name)
    if p.is_file():
        with p.open() as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    else:
        st.warning(f"CSS file not found: {file_name}")


def safe_open_image(file_name: str):
    p = Path(file_name)
    try:
        if p.is_file():
            return Image.open(p)
    except Exception as e:
        st.warning(f"Failed to open image {file_name}: {e}")
    return None


local_css("style/style.css")


ac_house_project = safe_open_image("images/ac_house_project.jpg")
img_mimps_cert = safe_open_image("images/ab_mimps_cert.png")
sm_house_ace = safe_open_image("images/sm_house_ace.jpg")



st.subheader("Hi, I am Adetola Coker AMIMPS. :cake:")
st.title("An Information Technology expert, an AI engineer, software engineer, full stack developer, an entrepreneur, a blogger, real estate manager, an athlete and a lover, from Lagos, South West, Nigeria.")
st.write("In my own little way, I seek to make a positive change in my community by enlightenment and empowerment using soft and technical skills, IT skills, sports, etc. A cyber security personnel, oil and gas dealer, real estate manager, boxer, footballer, auto dealer, web developer, computer programmer, data analyst, sofware engineer, back-end and front-end developer(full stack development), computer creative.")
st.write("[Learn more >](https://wa.me+2349045655090)")



     

with st.container():
    st.write("---")
    st.header("Housing")
    st.write("##")
    text_column,image_column = st.columns ((2,2))

    with text_column:
        st.header(":house: OUR REAL ESTATE MANAGEMENT PLATFORM (ACE COMFORT SPACES :house:) ")
        st.write("What we do:")
        st.write(
            """
            Local company but a global drive. Given to comfort, beauty, safety, excellence and integrity, here, offering world class facilities and spaces in rural and urban areas, including acreage, small town and country homes, recreational cabins, reitrement property, waterfront properties etc, we connect investors, landlords and tenants across Sub-Saharan Africa to enable stressfree, cost efficient, quick, effective and efficient real estate transactions which includes:
            - Rents
            - Lease
            - Purchase
            - Investment

            Interested in one or more of those? Feel free to register with just 10%. No middleman or agent, communicate directly and seal the offer.
            """
        )
        st.write("[WhatsApp page >](https://wa.me+2349045655090)")


    with image_column:
        if ac_house_project:
            st.image(ac_house_project, width=350)
        else:
            st.info("Project image not available")

    

with st.container():
    st.write("---")
    image_column,text_column = st.columns ((1,2))


    with image_column:
        if img_mimps_cert:
            st.image(img_mimps_cert, width=450)
        else:
            st.info("Certificate image not available")
    with text_column:
        st.header("ADETOLA COKER TV :smile:")
        st.write("ALL FUN AND ENTERTAINMENT!!!")
        st.write(
            """
            At Adetola Coker TV, your depression and sorrow ends, we give you rolling on the floor laughing contents, back to back entertainment
            and latest updates, news cut across the continents of the world. At Adetola Coker TV we:
            - Have fun
            - Play
            - Get timely updates
            - Engaging and quality contents
            - Celebrate and jubilate.


            Don't miss out of the fun, what are you waiting for??? Click the button below to join us now!!!.
            """
        )






        st.write("[WhatsApp page >](https://wa.me+2349045655090)")

    



with st.container():
    st.write("---")
    image_column, text_column = st.columns((1,2))
    with image_column:
        if sm_house_ace:
            st.image(sm_house_ace, width=700)
        else:
            st.info("House image not available")

    with text_column:
        st.header("GARDEN OF EDEN :heart:")
        st.write("CONNECT AND CREATE LIFETIME MEMORIES")
        st.write(
            """
            Garden of Eden is a matchmaking site where eligible men meet with ready women for a long term relationship. It is designed to see to pleasure and fruitful lifestyle. Meet partners from various corners of the world and have a great experience ahead. GOE is the only online dating app that matches you on what really matters to you. Here you will find someone who is really right for you. AT GOE WE:
            - Communicate
            - Build healthy relationships
            - Create lifetime lovely memories
            - Get married to your  spec
            - Create bonds and have the best of time together.


            Your partner awaits you at GOE!.
            """
        )
        st.write("[WhatsApp page >](https://wa.me+2349045655090)")



with st.container():
    st.write("---")
    left_column,right_column = st.columns(2)
    with left_column:
        st.header("ACE AUTOS :car:")
        st.write("RIDE WITH STEEZE")
        st.write(
            """
            AT ACE autos, arts meet luxury. Want quality for your money ranging from bikes to cars to jeeps etc etc, want to transport your goods and products, ranging from furniture, oil and gas, we got you covered at Ace autos where we get your target ride for your specific needs, events and occasions while you get ease for money, we are not the first but the best. We offer:
            - Rent
            - Lease 
            - Sales
            - Purchases
            - Investments.


            Just what you desire!
            """
        )
        st.write("[WhatsApp page >](https://wa.me+2349045655090)")

with st.container():
    st.write("---")
    text_column,image_column = st.columns(2)
    with text_column:
        st.header("ACEBAY")
        st.write("Our E-commerce platform where sellers meet buyers. :dollar: :handshake:")
        st.write(
            """
            At ACEBAY, our online marketplace, purchase and sales ranging from household items, clothings, furniture, jewelleries,
              antique materials, furniture, gadgets, etc etc. Your go to for seamless transactions whether you are a buyer or seller and everyone is happy! At ACEBAY, WE:
            - BUY
            - SELL
            - RENDER SERVICES
            - CONSULTANCY
            - INVESTMENTS.


            DON'T GO TOO FAR, JUST THE PLACE FOR YOU!
            """
        )
        st.write("[WhatsApp page >](https://wa.me+2349045655090)")

    with image_column:
        st.image(ac_house_project, width= 450)



with st.container():
    st.write("---")
    left_column,right_column = st.columns(2)
    with left_column:
        st.header("ACEIT :book: :computer: :phone:")
        st.write("Our E-learning platform where knowledge is shared.")
        st.write(
            """
            At ACEIT, our online learning platform we focus on Science, Technology, Engineering, and Mathematics(STEM), Arts and Literature, Accounting and Commercial related studies etc, carried out and aided using the digital space. From writing your first code to website development and building an AI agent, to consultancy services, international education, meet teachers and learners, sales of phones, laptops, digital electronics etc etc, we cover a really wide range. At ACEIT, WE:
            - TEACH
            - LEARN
            - RENDER PRODUCTS AND SERVICES
            - CONSULTANCY
            - INVESTMENTS.


            A journey of a thousand miles begin with a step! Take the first step by clicking the button below:
            """
        )
        st.write("[WhatsApp page >](https://wa.me+2349045655090)")


with st.container():
    st.write("---")
    left_column,right_column = st.columns(2)
    with left_column:
        st.header("AOG OIL & GAS :fuelpump:")
        st.write("Seamless natural resources marketing and transactions.")
        st.write(
            """
            Creating value, leveraging technology, organized oil and gas marketing and transporting with the end goal of clean air, encourage competition to lower prices for the benefit of our stakeholders as public derives no benefit from temporary lowering of prices because prices are made abnormally high when competition is destroyed. At AOG OIL & GAS, WE:
            - MARKET,
            - TRANSPORT,
            - RENDER PRODUCTS AND SERVICES,
            - CONSULTANCY AND
            - INVESTMENTS.

            LET'S DO BUSINESS TOGETHER AS PARTNERS.
            """
        )
        st.write("[WhatsApp page >](https://wa.me+2349045655090)")
   

with st.container():
    st.write("___")
    text_column, image_column = st.columns(2)
    with text_column:
        st.header("AdetolaCokerAI:computer:")
        st.write("The Artificial Intelligence built for your perfect results")
        st.write(
            """
            - From answering general questions to carrying out task, schedule tasks
            - To generating real and artificial images.
            - Generate videos and audiovisuals
            - Make project research and documentations etc etc
            """
        )
    with image_column:
          st.image(ac_house_project, width= 350,)
    

with st.container():
    st.write("___")
    text_column, image_column = st.columns(2)
    with text_column:
        st.header("AceTasty:chicken:")
        st.write("The online eatery just for you, tasty and nutritious meals and drinks")
        st.write(
            """
            - Varieties ranging from desserts
            - To fruits
            - Snacks
            - African and intercontinental dishes etc
            """
        )
    

    

with st.container():
    st.write("---")
    st.header("You want the JUICE? Then - Join Us In Creating Excitement!")
    st.write("##")



    contact_form ="""
    <form action="https://formsubmit.co/adetola.coke@gmail.com" method="POST">
        <input type="hidden" name="_captcha" value="false">
        <input type="text" name="name" placeholder="Your name" required>
        <input type="email" name="email" placeholder="Your email" required>
        <textarea name="message" placeholder="Your message here" required></textarea>
     <button type="submit">Send</button>
</form>
"""

left_column, right_column = st.columns(2)
with left_column:
    st.markdown(contact_form, unsafe_allow_html=True)
with right_column:
    st.empty()
