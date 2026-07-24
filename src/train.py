import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report
from sklearn.tree import DecisionTreeClassifier
import joblib
df=pd.read_csv("data/customer_data.csv")
print(df.head())
print(df.shape)
print(df.columns)
print(df.isnull().sum())
print(df.describe())

X=df[["Age","Salary"]]
Y=df["Purchased"]
model=DecisionTreeClassifier()
model.fit(X,Y)
new_customer=pd.DataFrame({
     "Age":[32],
     "Salary":[50000]
})
prediction=model.predict(new_customer)
print("prediction:",prediction)
if prediction[0]==1:
    print("customer will purchase the product")
else:
     print("customer will not purchase the product")
X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.2,random_state=42)
model.fit(X_train,Y_train)
predictions=model.predict(X_test)
print(predictions)
Accuracy=accuracy_score(Y_test,predictions)
print(Accuracy)

cm=confusion_matrix(Y_test,predictions)
print(cm)

cr=classification_report(Y_test,predictions)
print(cr)

model=DecisionTreeClassifier()
model.fit(X_train,Y_train)

joblib.dump(model,"models/decision_tree_model.pkl")
print("model is saved successfully")


