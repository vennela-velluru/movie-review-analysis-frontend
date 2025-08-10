import streamlit as st
import requests
st.title("Classifier Of Movie Review")
user_review=st.text_input("enter a movie review here...")
button=st.button("Submit")

if button:
    data={"movie_review":user_review}
    print(data)
    response=requests.post('http://localhost:5000/predict',json=data)
    result=response.json()

    
    st.title(result["review"])
    st.title(result["score"])

column1,column2=st.columns(2)

with column1:
    click1=st.button("Highest")
    if click1:
        response=requests.get('http://localhost:5000/positive')
        data=response.json()
        result=data["data"]
        for i in result:
            st.text(i)

        
       
with column2:
   click2= st.button("Lowest")
   if click2:
       response=requests.get('http://localhost:5000/negative')
       data=response.json()
       result=data["data"]
       for i in result:
           st.text(i)


  