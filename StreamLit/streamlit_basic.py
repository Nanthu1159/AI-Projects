import streamlit as st

#Build a BMI Calculator
st.title("BMI Calculator")

#Get user input for weight and height
weight = st.number_input("Enter your weight in kg:", min_value=1.0, max_value=300.0, step=0.1)
height = st.number_input("Enter your height in meters:", min_value=0.5, max_value=2.5, step=0.01)

#Calculate BMI
if st.button("Calculate BMI"):
    if height > 0:
        bmi = weight / (height ** 2)
        st.write(f"Your BMI is: {bmi:.2f}")

        #Determine BMI category
        if bmi < 18.5:
            st.warning("You are underweight.")
            #st.write("You are underweight.")
        elif 18.5 <= bmi < 25:
            st.success("You have a normal weight")
            #st.write("You have a normal weight.")
        elif 25 <= bmi < 29.9:            
            st.error("You are overweight.")
        else:
            st.exception("You are obese.")
    else:
        st.error("Height must be greater than zero.")
