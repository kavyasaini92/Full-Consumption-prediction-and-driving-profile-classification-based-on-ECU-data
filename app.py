from flask import Flask,render_template,redirect,request,url_for, send_file
import mysql.connector
from flask import Flask, request, render_template
from sklearn.model_selection import train_test_split
import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor
from xgboost import XGBRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
from sklearn.linear_model import Ridge
from sklearn.ensemble import AdaBoostRegressor
from xgboost import XGBRFRegressor
from sklearn.svm import SVR
import joblib

app = Flask(__name__)

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    port="3306",
    database='fuel'
)

mycursor = mydb.cursor()

def executionquery(query,values):
    mycursor.execute(query,values)
    mydb.commit()
    return

def retrivequery1(query,values):
    mycursor.execute(query,values)
    data = mycursor.fetchall()
    return data

def retrivequery2(query):
    mycursor.execute(query)
    data = mycursor.fetchall()
    return data


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/register', methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form['email']
        password = request.form['password']
        c_password = request.form['c_password']
        if password == c_password:
            query = "SELECT UPPER(email) FROM users"
            email_data = retrivequery2(query)
            email_data_list = []
            for i in email_data:
                email_data_list.append(i[0])
            if email.upper() not in email_data_list:
                query = "INSERT INTO users (email, password) VALUES (%s, %s)"
                values = (email, password)
                executionquery(query, values)
                return render_template('login.html', message="Successfully Registered!")
            return render_template('register.html', message="This email ID is already exists!")
        return render_template('register.html', message="Conform password is not match!")
    return render_template('register.html')


@app.route('/login', methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form['email']
        password = request.form['password']
        
        query = "SELECT UPPER(email) FROM users"
        email_data = retrivequery2(query)
        email_data_list = []
        for i in email_data:
            email_data_list.append(i[0])

        if email.upper() in email_data_list:
            query = "SELECT UPPER(password) FROM users WHERE email = %s"
            values = (email,)
            password__data = retrivequery1(query, values)
            if password.upper() == password__data[0][0]:
                global user_email
                user_email = email

                return render_template('home.html')
            return render_template('login.html', message= "Invalid Password!!")
        return render_template('login.html', message= "This email ID does not exist!")
    return render_template('login.html')


@app.route('/home')
def home():
    return render_template('home.html')



df = pd.read_csv('measurements.csv')
# converting the object datatype to integer
df['distance'] = df['distance'].str.replace(',', '.').astype(float)
df['consume'] = df['consume'].str.replace(',', '.').astype(float)
df['temp_inside'] = pd.to_numeric(df['temp_inside'].str.replace(',', '.'), errors='coerce')  # Using coerce for NaNs in case of missing values
# removing the columns which have more null values.
df.drop(['specials','refill liters','refill gas'], axis=1, inplace=True)
# label encode the gas_type column
le = LabelEncoder()
df['gas_type'] = le.fit_transform(df['gas_type'])

# normalize the data
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
numeric_features = ['distance', 'consume', 'speed', 'temp_inside', 'temp_outside']
df[numeric_features] = scaler.fit_transform(df[numeric_features])

# Clustering
from sklearn.cluster import KMeans

# Selecting features for clustering
cluster_features = ['distance', 'consume', 'speed']
kmeans = KMeans(n_clusters=4, random_state=42)
df['cluster'] = kmeans.fit_predict(df[cluster_features])

# Mapping clusters to labels
cluster_labels = {0: 'Calm', 1: 'Normal', 2: 'Eco', 3: 'Aggressive'}
df['driver_profile'] = df['cluster'].map(cluster_labels)

from sklearn.impute import SimpleImputer

# Define the columns with missing values
numerical_cols = ['speed', 'temp_outside', 'AC', 'rain', 'sun']

# Initialize the imputer for the specified columns
imputer = SimpleImputer(strategy='mean')

# Apply imputer to the specified columns
df[numerical_cols] = imputer.fit_transform(df[numerical_cols])

# Check if there are any remaining NaN values in the specified columns
print(df[numerical_cols].isna().sum())

# Define the imputer for 'temp_inside' column
imputer_temp_inside = SimpleImputer(strategy='mean')

# Apply imputer to 'temp_inside'
df[['temp_inside']] = imputer_temp_inside.fit_transform(df[['temp_inside']])

# Check if there are any remaining NaN values
print(df[['temp_inside']].isna().sum())

# Define features and target
X = df[['distance', 'AC', 'speed', 'rain','temp_inside', 'temp_outside','sun','gas_type']]
y = df['consume']  

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

@app.route('/algorithm', methods=['GET', 'POST'])
def algorithm():
    if request.method == "POST":
        algorithm_type = request.form['algorithm']
        accuracy = None
        if algorithm_type == 'RandomForestRegressor':
            rf = RandomForestRegressor()
            rf.fit(X_train, y_train)
            y_pred = rf.predict(X_test)
        elif algorithm_type == 'RidgeRegression':
            rr = Ridge()
            rr.fit(X_train, y_train)
            y_pred = rr.predict(X_test)
        elif algorithm_type == 'AdaBoostRegressor':
            ad = AdaBoostRegressor()
            ad.fit(X_train, y_train)
            y_pred = ad.predict(X_test)

        elif algorithm_type == 'XGBRegressor':
            xg = XGBRegressor()
            xg.fit(X_train, y_train)
            y_pred = xg.predict(X_test)

        elif algorithm_type == 'SVR':
            svr = SVR()
            svr.fit(X_train, y_train)
            y_pred = svr.predict(X_test)
        
        mse = mean_squared_error(y_test, y_pred)
        mae = mean_absolute_error(y_test, y_pred)
        
        
        accuracy = {
            'Mean Squared Error': round(mse, 2),
            'Mean Absolute Error': round(mae, 2),
        }
        
        return render_template('algorithm.html', algorithm=algorithm_type, accuracy=accuracy)
          
    return render_template('algorithm.html')


# Load and preprocess the data
df = pd.read_csv('measurements.csv')

# Convert object data types to float
df['distance'] = df['distance'].str.replace(',', '.').astype(float)
df['consume'] = df['consume'].str.replace(',', '.').astype(float)
df['temp_inside'] = pd.to_numeric(df['temp_inside'].str.replace(',', '.'), errors='coerce')

# Drop columns with more null values
df.drop(['specials','refill liters','refill gas'], axis=1, inplace=True)

# Label encode 'gas_type'
le = LabelEncoder()
df['gas_type'] = le.fit_transform(df['gas_type'])

# Handle missing values
numerical_cols = ['speed', 'temp_outside', 'AC', 'rain', 'sun']
imputer = SimpleImputer(strategy='mean')
df[numerical_cols] = imputer.fit_transform(df[numerical_cols])
df[['temp_inside']] = imputer.fit_transform(df[['temp_inside']])

# Normalize the relevant data
scaler = StandardScaler()
all_features = ['distance', 'AC', 'speed', 'rain', 'temp_inside', 'temp_outside', 'sun', 'gas_type']
df[all_features] = scaler.fit_transform(df[all_features])

# Define features and target
X = df[all_features]
y = df['consume']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)


# Train the RandomForestRegressor
rf = RandomForestRegressor()
rf.fit(X_train, y_train)

# KMeans Clustering on specific features
cluster_features = ['distance', 'consume', 'speed']
kmeans = KMeans(n_clusters=4, random_state=42)
kmeans.fit(df[cluster_features])

# Define cluster labels and suggestions
cluster_labels = {0: 'Calm', 1: 'Normal', 2: 'Eco', 3: 'Aggressive'}
suggestions = {
    'Calm': 'You are driving very calmly. Keep it up!',
    'Normal': 'Good, normal driving!',
    'Eco': 'You are driving economically. Great job!',
    'Aggressive': 'Consider slowing down a bit for safety.'
}

@app.route('/prediction', methods=['GET', 'POST'])
def prediction():
    if request.method == 'POST':
        # Retrieve input values from the form
        a = float(request.form['a'])
        b = int(request.form['b'])
        c = int(request.form['c'])
        d = int(request.form['d'])
        e = int(request.form['e'])
        f = int(request.form['f'])
        g = int(request.form['g'])
        h = int(request.form['h'])

        # Prepare input data for prediction
        input_data = np.array([[a, b, c, d, e, f, g, h]])

        # Normalize the input data
        input_data = scaler.transform(input_data)

        # Predict fuel consumption
        prediction = rf.predict(input_data)
        fuel_consumed = abs(prediction[0])  # Ensure fuel consumed is positive
        fuel_consumed_formatted = f"{fuel_consumed:.2f} Ltr"  # Format to 2 decimal places

        # Classify driver profile based on the original 3 clustering features
        cluster_input = np.array([[input_data[0][0], fuel_consumed, input_data[0][2]]])
        cluster = kmeans.predict(cluster_input)
        driver_profile = cluster_labels[cluster[0]]
        suggestion = suggestions[driver_profile]

        # Render prediction.html template with formatted prediction value, driver profile, and suggestion
        return render_template('prediction.html', prediction=fuel_consumed_formatted, driver_profile=driver_profile, suggestion=suggestion)

    return render_template('prediction.html')



@app.route('/graph')
def graph():
    return render_template('graph.html')


if __name__ == '__main__':
    app.run(debug = True)

