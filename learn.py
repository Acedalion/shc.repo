from PIL import Image
import streamlit as st 
import pandas as pd
from io import StringIO
st.set_page_config(page_title="Coker Adetola Emmanuel", page_icon= "computer", layout= "wide", )

shc_ace_py = Image.open("Images/shc_ace_py.jpeg")
shc_ace2_py = Image.open("Images/shc_ace2_py.jpg")

with st.container():
    st.subheader("Meet me, Adetola Coker AMIMPS. :computer:")
    image_column_column,image_column = st.columns ((2,2))
    with image_column_column:
        st.image(shc_ace_py, width= 550, caption="Adetola Coker AMIMPS and the Vice President of Nigeria, Professor Yemi Osinbajo.:handshake:")
    with image_column:
        st.image(shc_ace2_py, width= 550, caption="Adetola Coker AMIMPS after a business meeting at Ikoyi,Lagos.")

def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

local_css("style/style.css")

shc_code_py = Image.open("images/shc_code_py.png")
shc_code2_py = Image.open("images/shc_code2_py.png")
shc_code3_py = Image.open("images/shc_code3_py.png")
shc_code7_py = Image.open("Images/shc_code7_py.png")
shc_code6_py = Image.open("Images/shc_code6_py.png")
shc_code5_py = Image.open("Images/shc_code5_py.png")






st.title("An Information Technology expert, a python programmer,  an entrepreneur, a blogger, real estate manager, an athlete and a lover of God, from Lagos, South West, Nigeria.")
st.write("I seek to make a positive change in my community by enlightenment and empowerment using soft and technical skills, IT skills, sports, etc. I am currently a contract staff data analyst with the Lagos State Government under the Office of LASURA and an ICT administrator/instructor at Study Habit College, Ago-Palace, Lagos.  A cyber security personnel, real estate manager, boxer, footballer, auto dealer, web developer, computer programmer, data analyst, sofware engineer, back-end and front-end developer(full stack development), computer creative.")
st.write("[Learn more >](https://wa.me+2349045655090)")



     

with st.container():
    st.write("---")
    st.header("PYTHON PROGRAMMING LANGUAGE")
    st.write("##")
    text_column,image_column = st.columns ((2,1))

    with text_column:
        st.header("INTRODUCTION TO PYTHON PROGRAMMING LANGUAGE ")
        st.write("What is Python?:")
        st.write(
            """
            Python is a high-level, easy-to-learn programming language that is widely used in various fields,
            including web development, data analysis, artificial intelligence, cyber security, and many more.
            Python is known for its simplicity, readability, and versatility, making it an excellent language for beginners.
            Why learn python?
            - Easy to learn: Python has a simple syntax and its relatively easy to learn, making it a great language.
            - Versatile: Python can be used for a wide range of applications, from web development to data analysis and machine learning.
            - Large Community: Python has a large and active community, which means there are many resources available for learning and troubleshooting.
            - Cross-Platform: Python can run on multiple operating systems, including Windows, macOS, and Linux.

            Python was created by Guido van Rossum in 1992. Python became popular because it is an open source language that is easy to use, 
            easy to read and understand , anyone can use python to code.
            """
        )
        st.write("[WhatsApp page >](https://wa.me+2349045655090)")


    with image_column:
        st.image(shc_code7_py, width= 450)

    

with st.container():
    st.write("---")
    image_column,text_column = st.columns (2)


    with image_column:


        st.image(shc_code2_py)
    with text_column:
        st.header("BASIC PYTHON CONCEPTS")
        st.write("THEY MAKE IT EASY TO CODE")
        st.write(
            """
            They include variables, data types, control structures, functions etc
            - Variables: Variables are used to store values in Python. You can assign a value to a variable using the assignment operator (=).
            - Data Types: Python has several built-in data types, including integers, floats, strings, lists, and dictionaries.
            - Control Structures: Control structures, such as if-else statements and loops are used to control the flow of your program.
            - Functions: Functions are reusable blocks of code that can be called multiple times in your program
            


            Don't miss out of the fun of python programming, what are you waiting for??? Click the button below to join us now!!!.
            """
        )






        st.write("[WhatsApp page >](https://wa.me+2349045655090)")

    



with st.container():
    st.write("---")
    image_column, text_column = st.columns(2)
    with image_column:
        st.image(shc_code_py)

    with text_column:
        st.header("PYTHON SYNTAX")
        st.write("Exclusive to Python")
        st.write(
            """
            - Indentation: Python uses indentation to define block-level structure. You will need to indent your code using spaces or tabs.
            - Print Function: The print function is used to output text or values to the screen.
            - Basic Operators: Python has various operators for performing arithmetics, comparison, and logical operations.
           


            Follow us for more.
            """
        )
        st.write("[WhatsApp page >](https://wa.me+2349045655090)")



with st.container():
    st.write("---")
    text_column,image_column = st.columns((2,1))
    with text_column:
        st.header("Getting Started with Python:")
        st.write("Step by step guide")
        st.write(
            """
            - Install Python: You will need to install Python on your computer. You can download the latest version from the official python website
            - Choose a Text Editor or IDE: You will need a text editor or IDE(Integrated Development Environment) to write 
            and run your Python code. Some popular choices include PyCharm, Visual Studio Code, and Sublime Text.
            - Start Coding: Once you have Python installed and a text editor or IDE chosen(in our case Visual Studio Code), 
            you can start writing and running your Python code.
            


            Are you a parent/guardian? Give your child/ward the best at Study Habit Schools, Ago-Palace, Lagos. Click the button below to join!
            """
        )
        st.write("[WhatsApp page >](https://wa.me+2348069750876)")

    with image_column:
        st.image(shc_code6_py, width= 350)

with st.container():
    st.write("---")
    text_column,image_column = st.columns(2)
    with text_column:
        st.header("RESOURCES")
        st.write(":handshake:")
        st.write(
            """
            - Official Python Documentation: The official Python documentation is an exhaustive resource for learning Python.
            - Join Our Class: At Study Habit Schools, we diligently and excellently teach python programming language for beginners, from writing basic codes to becoming professionals building apps, websites, Artificial intelligence, cyber security etc.
        
            


            DON'T GO TOO FAR, JUST THE PLACE FOR YOU!
            """
        )
        st.write("[WhatsApp page >](https://wa.me+2348069750876)")

    with image_column:
        st.image(shc_code5_py)



with st.container():
    st.write("---")
    left_column,right_column = st.columns(2)
    with left_column:
        st.header("TIPS FOR LEARNING PYTHON :book: :computer: :phone:")
        st.write("Various platforms")
        st.write(
            """
            - Practice Regularly: Practice writing Python code regularly to improve your skills.
            - Start with Simple Programs: Start with simple programs and gradually move on to more complex projects
            - Use Online Resources: Take advantage of online communities and can also get tutors.
            - Join a Community: Where you can ask questions and share ideas, a perfect community exist here at SHC
            


            A journey of a thousand miles begin with a step! Take the first step by clicking the button below:
            """
        )
        st.write("[WhatsApp page >](https://wa.me+2348069750876)")

    with right_column:
        st.header("STUDYHABIT SCHOOLS, LAGOS :school:")
        st.write("A foremost citadel of learning")
        st.write(
            """
            Python is a general-purpose interpreted, interactive, object-oriented, and high-level
            programming language. It was created by Guido van Rossum during 1985- 1990. Like Perl,
            Python source code is also available under the GNU General Public License (GPL).
            Join us today!!!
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
    