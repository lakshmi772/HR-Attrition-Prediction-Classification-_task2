import pickle
import streamlit as st
import pandas as pd

# Load model
model = pickle.load(open('gb.pkl','rb'))

st.title('HR Attrition Prediction (Classification)')

# ---------------- NUMERICAL INPUTS ----------------
Age = st.number_input('Age', 18, 60, 30)
DailyRate = st.number_input('DailyRate', 102, 1499, 800)
DistanceFromHome = st.number_input('DistanceFromHome', 1, 29, 5)
Education = st.selectbox('Education', [1,2,3,4,5])
EnvironmentSatisfaction = st.selectbox('EnvironmentSatisfaction', [1,2,3,4])
HourlyRate = st.number_input('HourlyRate', 30, 100, 60)
JobInvolvement = st.selectbox('JobInvolvement', [1,2,3,4])
JobLevel = st.selectbox('JobLevel', [1,2,3,4,5])
JobSatisfaction = st.selectbox('JobSatisfaction', [1,2,3,4])
MonthlyIncome = st.number_input('MonthlyIncome', 1000, 20000, 5000)
MonthlyRate = st.number_input('MonthlyRate', 2000, 27000, 14000)
NumCompaniesWorked = st.number_input('NumCompaniesWorked', 0, 9, 2)
PercentSalaryHike = st.number_input('PercentSalaryHike', 11, 25, 15)
PerformanceRating = st.selectbox('PerformanceRating', [3,4])
RelationshipSatisfaction = st.selectbox('RelationshipSatisfaction', [1,2,3,4])
StockOptionLevel = st.selectbox('StockOptionLevel', [0,1,2,3])
TotalWorkingYears = st.number_input('TotalWorkingYears', 0, 40, 10)
TrainingTimesLastYear = st.number_input('TrainingTimesLastYear', 0, 6, 3)
WorkLifeBalance = st.selectbox('WorkLifeBalance', [1,2,3,4])
YearsAtCompany = st.number_input('YearsAtCompany', 0, 40, 5)
YearsInCurrentRole = st.number_input('YearsInCurrentRole', 0, 18, 3)
YearsSinceLastPromotion = st.number_input('YearsSinceLastPromotion', 0, 15, 1)
YearsWithCurrManager = st.number_input('YearsWithCurrManager', 0, 17, 3)

# ---------------- CATEGORICAL INPUTS ----------------
OverTime = st.selectbox('OverTime', ['Yes','No'])
Gender = st.selectbox('Gender', ['Male','Female'])
BusinessTravel = st.selectbox('BusinessTravel',
    ['Non-Travel','Travel_Rarely','Travel_Frequently'])

Department = st.selectbox('Department',
    ['Human Resources','Research & Development','Sales'])

EducationField = st.selectbox('EducationField',
    ['Human Resources','Life Sciences','Marketing','Medical','Other','Technical Degree'])

JobRole = st.selectbox('JobRole',
    ['Healthcare Representative','Human Resources','Laboratory Technician',
     'Manager','Manufacturing Director','Research Director',
     'Research Scientist','Sales Executive','Sales Representative'])

MaritalStatus = st.selectbox('MaritalStatus',
    ['Divorced','Married','Single'])

# ---------------- ENCODING ----------------
OverTime = 1 if OverTime == 'Yes' else 0
Gender_Male = 1 if Gender == 'Male' else 0

# BusinessTravel (drop Non-Travel)
BusinessTravel_Travel_Frequently = 1 if BusinessTravel=='Travel_Frequently' else 0
BusinessTravel_Travel_Rarely = 1 if BusinessTravel=='Travel_Rarely' else 0

# Department (drop Human Resources)
Department_Research = 1 if Department=='Research & Development' else 0
Department_Sales = 1 if Department=='Sales' else 0

# EducationField (drop Human Resources)
EducationField_LifeSciences = 1 if EducationField=='Life Sciences' else 0
EducationField_Marketing = 1 if EducationField=='Marketing' else 0
EducationField_Medical = 1 if EducationField=='Medical' else 0
EducationField_Other = 1 if EducationField=='Other' else 0
EducationField_Technical = 1 if EducationField=='Technical Degree' else 0

# JobRole (drop Healthcare Representative)
JobRole_HR = 1 if JobRole=='Human Resources' else 0
JobRole_LabTech = 1 if JobRole=='Laboratory Technician' else 0
JobRole_Manager = 1 if JobRole=='Manager' else 0
JobRole_MfgDirector = 1 if JobRole=='Manufacturing Director' else 0
JobRole_ResearchDirector = 1 if JobRole=='Research Director' else 0
JobRole_ResearchScientist = 1 if JobRole=='Research Scientist' else 0
JobRole_SalesExec = 1 if JobRole=='Sales Executive' else 0
JobRole_SalesRep = 1 if JobRole=='Sales Representative' else 0

# MaritalStatus (drop Divorced)
Marital_Married = 1 if MaritalStatus=='Married' else 0
Marital_Single = 1 if MaritalStatus=='Single' else 0

# ---------------- FINAL INPUT DATA ----------------
input_features = pd.DataFrame([[
Age, DailyRate, DistanceFromHome, Education,
EnvironmentSatisfaction, HourlyRate, JobInvolvement,
JobLevel, JobSatisfaction, MonthlyIncome, MonthlyRate,
NumCompaniesWorked, OverTime, PercentSalaryHike,
PerformanceRating, RelationshipSatisfaction,
StockOptionLevel, TotalWorkingYears,
TrainingTimesLastYear, WorkLifeBalance,
YearsAtCompany, YearsInCurrentRole,
YearsSinceLastPromotion, YearsWithCurrManager,

Gender_Male,

BusinessTravel_Travel_Frequently,
BusinessTravel_Travel_Rarely,

Department_Research,
Department_Sales,

EducationField_LifeSciences,
EducationField_Marketing,
EducationField_Medical,
EducationField_Other,
EducationField_Technical,

JobRole_HR,
JobRole_LabTech,
JobRole_Manager,
JobRole_MfgDirector,
JobRole_ResearchDirector,
JobRole_ResearchScientist,
JobRole_SalesExec,
JobRole_SalesRep,

Marital_Married,
Marital_Single
]])

# ---------------- PREDICTION ----------------
if st.button('Predict'):

    # ALIGN WITH TRAINING FEATURES
    input_features = input_features.reindex(columns=model.feature_names_in_, fill_value=0)

    prediction = model.predict(input_features)

    if prediction[0] == 1:
        st.error("⚡ Employee will leave")
    else:
        st.success("🎯 Employee will stay")